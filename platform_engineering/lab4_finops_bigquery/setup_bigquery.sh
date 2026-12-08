#!/usr/bin/env bash
set -euo pipefail

PROJECT_ID="${GOOGLE_CLOUD_PROJECT:-$(gcloud config get-value project 2>/dev/null)}"
DATASET_ID="platform_ops"
LOCATION="US"

if [ -z "$PROJECT_ID" ]; then
  echo "ERROR: Set GOOGLE_CLOUD_PROJECT or run 'gcloud config set project <PROJECT_ID>'."
  exit 1
fi

echo "Using Project: $PROJECT_ID | Dataset: $DATASET_ID"

bq --project_id="$PROJECT_ID" --location="$LOCATION" mk -d --if_not_exists "$DATASET_ID"

bq --project_id="$PROJECT_ID" query --use_legacy_sql=false "
CREATE TABLE IF NOT EXISTS \`${PROJECT_ID}.${DATASET_ID}.cloud_billing\` (
  project_name STRING,
  service_name STRING,
  team STRING,
  monthly_cost_usd FLOAT64,
  monthly_budget_usd FLOAT64,
  cost_driver STRING
);

MERGE \`${PROJECT_ID}.${DATASET_ID}.cloud_billing\` T
USING (
  SELECT 'prod-payments' AS project_name, 'GKE' AS service_name, 'Payments Platform' AS team, 48200.0 AS monthly_cost_usd, 35000.0 AS monthly_budget_usd, 'Over-provisioned highmem nodes & unattached PDs' AS cost_driver UNION ALL
  SELECT 'prod-checkout', 'Cloud Run', 'Checkout Core', 19400.0, 22000.0, 'Nominal autoscale traffic' UNION ALL
  SELECT 'prod-data', 'BigQuery', 'Data Platform', 31500.0, 25000.0, 'Unpartitioned full-table analytical scans' UNION ALL
  SELECT 'dev-sandbox', 'Compute Engine', 'Platform Dev', 6800.0, 4000.0, 'Idle GPU VMs left running overnight'
) S
ON T.project_name = S.project_name AND T.service_name = S.service_name
WHEN MATCHED THEN UPDATE SET
  team = S.team,
  monthly_cost_usd = S.monthly_cost_usd,
  monthly_budget_usd = S.monthly_budget_usd,
  cost_driver = S.cost_driver
WHEN NOT MATCHED THEN INSERT ROW;
"

bq --project_id="$PROJECT_ID" query --use_legacy_sql=false "
CREATE TABLE IF NOT EXISTS \`${PROJECT_ID}.${DATASET_ID}.audit_logs\` (
  event_id STRING,
  project_name STRING,
  actor STRING,
  action STRING,
  severity STRING,
  event_time TIMESTAMP
);

MERGE \`${PROJECT_ID}.${DATASET_ID}.audit_logs\` T
USING (
  SELECT 'AUD-901' AS event_id, 'dev-sandbox' AS project_name, 'contractor@external.io' AS actor, 'SetIamPolicy(roles/owner)' AS action, 'HIGH' AS severity, TIMESTAMP('2026-12-07 16:20:00 UTC') AS event_time UNION ALL
  SELECT 'AUD-902', 'prod-payments', 'ci-cd-bot@prod.iam.gserviceaccount.com', 'UpdateDeployment(payments-api:v4.12.0)', 'INFO', TIMESTAMP('2026-12-07 18:10:00 UTC') UNION ALL
  SELECT 'AUD-903', 'dev-sandbox', 'dev-user@company.com', 'InsertFirewallRule(allow-ssh-0.0.0.0/0)', 'CRITICAL', TIMESTAMP('2026-12-07 17:05:00 UTC') UNION ALL
  SELECT 'AUD-904', 'prod-checkout', 'sre-lead@company.com', 'RotateKmsKey(checkout-cmek)', 'INFO', TIMESTAMP('2026-12-07 12:00:00 UTC')
) S
ON T.event_id = S.event_id
WHEN MATCHED THEN UPDATE SET
  project_name = S.project_name,
  actor = S.actor,
  action = S.action,
  severity = S.severity,
  event_time = S.event_time
WHEN NOT MATCHED THEN INSERT ROW;
"

echo "Done! Seeded ${PROJECT_ID}.${DATASET_ID}.cloud_billing and ${PROJECT_ID}.${DATASET_ID}.audit_logs"
