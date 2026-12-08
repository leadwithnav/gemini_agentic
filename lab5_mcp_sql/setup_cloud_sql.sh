#!/usr/bin/env bash
set -euo pipefail

# ============================================================
# One-Step Cloud SQL Setup & Seeding for Lab 5 (Managed MCP)
#
# Creates:
#   - Cloud SQL PostgreSQL 16 instance: trading-postgres (IAM auth + Data API)
#   - Database: trading_db
#   - Table & sample rows: trades (10 rows, including 3 FAILED trades)
#   - Cloud IAM DB user + SELECT grant on trades
# ============================================================

PROJECT_ID="${GOOGLE_CLOUD_PROJECT:-$(gcloud config get-value project 2>/dev/null)}"
REGION="${CLOUD_SQL_REGION:-us-central1}"
INSTANCE_NAME="trading-postgres"
DB_NAME="trading_db"
DB_ADMIN_PASSWORD="${DB_ADMIN_PASSWORD:-ChangeMeStrongPass123!}"
IAM_USER="${IAM_DB_USER:-$(gcloud config get-value account 2>/dev/null)}"
TIER="${CLOUD_SQL_TIER:-db-f1-micro}"

if [ -z "$PROJECT_ID" ]; then
  echo "ERROR: Set GOOGLE_CLOUD_PROJECT or run 'gcloud config set project <PROJECT_ID>'."
  exit 1
fi

echo "============================================================"
echo "Setting up Cloud SQL for Managed MCP"
echo "  Project  : $PROJECT_ID"
echo "  Region   : $REGION"
echo "  Instance : $INSTANCE_NAME ($TIER)"
echo "  Database : $DB_NAME"
echo "  IAM User : $IAM_USER"
echo "============================================================"

echo "[1/6] Enabling Cloud SQL Admin API & Managed Cloud SQL MCP..."
gcloud services enable sqladmin.googleapis.com --project="$PROJECT_ID"
gcloud beta services mcp enable sqladmin.googleapis.com --project="$PROJECT_ID" || \
  echo "NOTE: Run 'gcloud components update' or enable Cloud SQL MCP in Cloud Console if prompted."

echo "[2/6] Creating Cloud SQL instance '$INSTANCE_NAME' (IAM auth enabled)..."
if gcloud sql instances describe "$INSTANCE_NAME" --project="$PROJECT_ID" >/dev/null 2>&1; then
  echo "Instance '$INSTANCE_NAME' already exists. Ensuring IAM auth flag is on..."
  gcloud sql instances patch "$INSTANCE_NAME" \
    --project="$PROJECT_ID" \
    --database-flags=cloudsql.iam_authentication=on \
    --quiet
else
  gcloud sql instances create "$INSTANCE_NAME" \
    --project="$PROJECT_ID" \
    --database-version=POSTGRES_16 \
    --edition=ENTERPRISE \
    --tier="$TIER" \
    --region="$REGION" \
    --storage-size=10GB \
    --storage-type=SSD \
    --root-password="$DB_ADMIN_PASSWORD" \
    --database-flags=cloudsql.iam_authentication=on \
    --no-deletion-protection
fi

echo "[3/6] Enabling Data API access (required for execute_sql_readonly)..."
gcloud beta sql instances patch "$INSTANCE_NAME" \
  --project="$PROJECT_ID" \
  --data-api-access=ALLOW_DATA_API \
  --quiet || \
  echo "NOTE: Enable Data API access in Cloud Console if unsupported by your gcloud version."

echo "[4/6] Creating database '$DB_NAME'..."
if gcloud sql databases describe "$DB_NAME" --instance="$INSTANCE_NAME" --project="$PROJECT_ID" >/dev/null 2>&1; then
  echo "Database '$DB_NAME' already exists."
else
  gcloud sql databases create "$DB_NAME" \
    --instance="$INSTANCE_NAME" \
    --project="$PROJECT_ID"
fi

echo "[6/6] Creating 'trades' table, inserting sample rows & granting SELECT..."
CONNECTION_NAME="$(gcloud sql instances describe "$INSTANCE_NAME" --project="$PROJECT_ID" --format="value(connectionName)")"

SEED_SQL=$(cat <<EOF
CREATE TABLE IF NOT EXISTS trades (
    trade_id   VARCHAR(32) PRIMARY KEY,
    product    VARCHAR(64) NOT NULL,
    quantity   INTEGER NOT NULL,
    price      DOUBLE PRECISION NOT NULL,
    status     VARCHAR(24) NOT NULL,
    trade_date DATE NOT NULL
);

INSERT INTO trades (trade_id, product, quantity, price, status, trade_date) VALUES
    ('TRD-1001', 'E-mini Nasdaq-100 (NQ)', 12, 21450.25, 'EXECUTED',  '2026-12-01'),
    ('TRD-1002', 'E-mini S&P 500 (ES)',    25,  6082.50, 'EXECUTED',  '2026-12-01'),
    ('TRD-1003', 'WTI Crude Oil (CL)',     40,    69.85, 'FAILED',    '2026-12-02'),
    ('TRD-1004', 'Gold Futures (GC)',      10,  2655.40, 'SETTLED',   '2026-12-03'),
    ('TRD-1005', 'E-mini Nasdaq-100 (NQ)',  5, 21495.00, 'FAILED',    '2026-12-04'),
    ('TRD-1006', '10-Year T-Note (ZN)',    30,   110.75, 'EXECUTED',  '2026-12-04'),
    ('TRD-1007', 'E-mini S&P 500 (ES)',    18,  6090.00, 'PENDING',   '2026-12-05'),
    ('TRD-1008', 'WTI Crude Oil (CL)',     15,    70.10, 'SETTLED',   '2026-12-06'),
    ('TRD-1009', 'E-mini Nasdaq-100 (NQ)', 20, 21510.50, 'FAILED',    '2026-12-07'),
    ('TRD-1010', 'Gold Futures (GC)',       8,  2668.20, 'CANCELLED', '2026-12-08')
ON CONFLICT (trade_id) DO UPDATE SET
    product    = EXCLUDED.product,
    quantity   = EXCLUDED.quantity,
    price      = EXCLUDED.price,
    status     = EXCLUDED.status,
    trade_date = EXCLUDED.trade_date;
EOF
)

if [ -n "$IAM_USER" ]; then
  SEED_SQL="${SEED_SQL}
GRANT USAGE ON SCHEMA public TO \"${IAM_USER}\";
GRANT SELECT ON TABLE trades TO \"${IAM_USER}\";"
fi

if command -v cloud-sql-proxy >/dev/null 2>&1 && command -v psql >/dev/null 2>&1; then
  PROXY_PORT=5433
  cloud-sql-proxy "$CONNECTION_NAME" --port="$PROXY_PORT" >/tmp/cloud_sql_proxy.log 2>&1 &
  PROXY_PID=$!
  trap 'kill "$PROXY_PID" >/dev/null 2>&1 || true' EXIT
  sleep 3

  PGPASSWORD="$DB_ADMIN_PASSWORD" psql \
    -h 127.0.0.1 -p "$PROXY_PORT" -U postgres -d "$DB_NAME" \
    -v ON_ERROR_STOP=1 <<< "$SEED_SQL"

  kill "$PROXY_PID" >/dev/null 2>&1 || true
  trap - EXIT
else
  # Fallback when running outside Cloud Shell without cloud-sql-proxy/psql
  PYTHON_BIN="$(command -v python3 || command -v python)"
  CONNECTION_NAME="$CONNECTION_NAME" DB_NAME="$DB_NAME" DB_ADMIN_PASSWORD="$DB_ADMIN_PASSWORD" SEED_SQL="$SEED_SQL" \
    "$PYTHON_BIN" - <<'PY'
import os
from google.cloud.sql.connector import Connector, IPTypes

with Connector(ip_type=IPTypes.PUBLIC) as connector:
    conn = connector.connect(
        os.environ["CONNECTION_NAME"],
        "pg8000",
        user="postgres",
        password=os.environ["DB_ADMIN_PASSWORD"],
        db=os.environ["DB_NAME"],
    )
    conn.autocommit = True
    cur = conn.cursor()
    for stmt in [s.strip() for s in os.environ["SEED_SQL"].split(";") if s.strip()]:
        cur.execute(stmt)
    cur.execute("SELECT COUNT(*), COUNT(*) FILTER (WHERE status = 'FAILED') FROM trades")
    total, failed = cur.fetchone()
    print(f"Seeded trades table: total={total}, FAILED={failed}")
    cur.close()
    conn.close()
PY
fi

echo ""
echo "Setup complete! Cloud SQL ($INSTANCE_NAME / $DB_NAME) is ready."
echo "Next step: run 'adk web' and select 'trading_agent'."
