#!/usr/bin/env bash
set -euo pipefail

PROJECT_ID="${GOOGLE_CLOUD_PROJECT:-$(gcloud config get-value project 2>/dev/null)}"
DATASET_ID="platform_ops"
LOCATION="US"

if [ -z "$PROJECT_ID" ]; then
  echo "ERROR: Set GOOGLE_CLOUD_PROJECT or run 'gcloud config set project <PROJECT_ID>'."
  exit 1
fi

bq --project_id="$PROJECT_ID" --location="$LOCATION" mk -d --if_not_exists "$DATASET_ID"

bq --project_id="$PROJECT_ID" query --use_legacy_sql=false "
CREATE TABLE IF NOT EXISTS \`${PROJECT_ID}.${DATASET_ID}.gke_clusters\` (
  cluster_name STRING,
  region STRING,
  k8s_version STRING,
  node_count INT64,
  upgrade_channel STRING
);

MERGE \`${PROJECT_ID}.${DATASET_ID}.gke_clusters\` T
USING (
  SELECT 'gke-prod-us' AS cluster_name, 'us-central1' AS region, '1.30.4-gke.100' AS k8s_version, 12 AS node_count, 'STABLE' AS upgrade_channel UNION ALL
  SELECT 'gke-prod-eu', 'europe-west1', '1.30.4-gke.100', 8, 'STABLE' UNION ALL
  SELECT 'gke-staging-us', 'us-central1', '1.31.1-gke.200', 4, 'REGULAR'
) S
ON T.cluster_name = S.cluster_name
WHEN MATCHED THEN UPDATE SET
  region = S.region, k8s_version = S.k8s_version, node_count = S.node_count, upgrade_channel = S.upgrade_channel
WHEN NOT MATCHED THEN INSERT ROW;
"

bq --project_id="$PROJECT_ID" query --use_legacy_sql=false "
CREATE TABLE IF NOT EXISTS \`${PROJECT_ID}.${DATASET_ID}.slo_budgets\` (
  service_name STRING,
  slo_target_pct FLOAT64,
  error_budget_remaining_pct FLOAT64,
  burn_rate_status STRING
);

MERGE \`${PROJECT_ID}.${DATASET_ID}.slo_budgets\` T
USING (
  SELECT 'payments-api' AS service_name, 99.95 AS slo_target_pct, 12.5 AS error_budget_remaining_pct, 'CRITICAL_BURN' AS burn_rate_status UNION ALL
  SELECT 'checkout-svc', 99.9, 84.0, 'HEALTHY' UNION ALL
  SELECT 'auth-gateway', 99.99, 92.3, 'HEALTHY'
) S
ON T.service_name = S.service_name
WHEN MATCHED THEN UPDATE SET
  slo_target_pct = S.slo_target_pct,
  error_budget_remaining_pct = S.error_budget_remaining_pct,
  burn_rate_status = S.burn_rate_status
WHEN NOT MATCHED THEN INSERT ROW;
"

echo "Done! Seeded ${PROJECT_ID}.${DATASET_ID}.gke_clusters and ${PROJECT_ID}.${DATASET_ID}.slo_budgets"
