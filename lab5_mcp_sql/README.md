# Lab 5 (SQL): Querying Cloud SQL from ADK via Managed MCP

> **Time:** ~10 minutes | **Interactive Guide:** Open [`Lab5_MCP_SQL.html`](./Lab5_MCP_SQL.html) in your browser.

## About This Lab

Enterprise AI agents often need live answers from operational SQL databases — such as checking failed trades or calculating daily volume — without giving the LLM raw database passwords or allowing accidental `DELETE`/`UPDATE` statements.

In this lab, you will connect a **Google ADK** agent directly to **Google Cloud's Managed Read-Only Cloud SQL MCP Server** (`https://sqladmin.googleapis.com/mcp/readonly`). Because Google Cloud hosts and secures the MCP endpoint for you, there is **no custom MCP server to build or run** — you focus 100% on connecting your agent to Cloud SQL via MCP.

### The Scenario
You are building a **Trading Data Analytics Assistant** (`cloudsql_trading_agent`) for an operations team. Trading records (`trade_id`, `product`, `quantity`, `price`, `status`, `trade_date`) live in a Cloud SQL for PostgreSQL database (`trading-postgres` / `trading_db`). Analysts want to ask plain-English questions like *"Show all FAILED trades"* and get accurate, read-only answers backed by live SQL queries.

### What You Will Do
1. **Provision & seed Cloud SQL in one command (`./setup_cloud_sql.sh`)** — Creates `trading-postgres`, enables Managed Cloud SQL MCP + IAM auth + Data API, inserts 10 sample trades into `trading_db.trades`, and grants read-only `SELECT` access to your Google Cloud account.
2. **Walk through the ADK MCP agent (`trading_agent/agent.py`)** — See how `McpToolset` + `StreamableHTTPConnectionParams` authenticates with your Google Cloud OAuth2 token and restricts the agent to `list_instances`, `get_instance`, and `execute_sql_readonly`.
3. **Run `adk web` and query live data** — Ask natural-language trading questions, watch Gemini automatically generate PostgreSQL `SELECT` queries via MCP, and verify that destructive write requests are blocked.

```text
  adk web (trading_agent)
      │  McpToolset + OAuth2 Bearer Token
      ▼  HTTPS (JSON-RPC 2.0)
  https://sqladmin.googleapis.com/mcp/readonly
      │  IAM Database Auth + Data API
      ▼
  Cloud SQL PostgreSQL: trading-postgres / trading_db / trades
```

---

## Files in This Lab

| File | Purpose |
| :--- | :--- |
| `setup_cloud_sql.sh` | One-step script: enables APIs + Managed MCP, creates `trading-postgres` + `trading_db`, inserts 10 sample rows into `trades`, and grants IAM `SELECT` |
| `trading_agent/agent.py` | ADK `Agent` (`cloudsql_trading_agent`) wired to `https://sqladmin.googleapis.com/mcp/readonly` via `McpToolset` |
| `.example.env` | Minimal GCP project config (`GOOGLE_CLOUD_PROJECT`) |
| `Lab5_MCP_SQL.html` | Interactive browser guide |

---

## 3-Step Quickstart

### 1. Install Dependencies & Run `setup_cloud_sql.sh`
```bash
cd lab5_mcp_sql
pip install -r requirements.txt

gcloud auth login
gcloud auth application-default login
gcloud config set project YOUR_PROJECT_ID

cp .example.env .env   # set GOOGLE_CLOUD_PROJECT in .env
chmod +x setup_cloud_sql.sh
./setup_cloud_sql.sh
```

This creates `trading-postgres`, seeds `trading_db.trades` (10 rows, including 3 `FAILED` trades: `TRD-1003`, `TRD-1005`, `TRD-1009`), and grants your Google Cloud IAM user `SELECT` access.

---

### 2. Inspect `trading_agent/agent.py`

Your agent connects directly to Cloud SQL MCP in 3 lines of configuration:

```python
cloudsql_tools = McpToolset(
    connection_params=StreamableHTTPConnectionParams(
        url="https://sqladmin.googleapis.com/mcp/readonly",
        headers={
            "Authorization": f"Bearer {credentials.token}",
            "x-goog-user-project": PROJECT_ID,
        },
        timeout=60,
    ),
    tool_filter=["list_instances", "get_instance", "execute_sql_readonly"],
)
```

Behind the scenes, ADK discovers tools with `tools/list` and calls `execute_sql_readonly` automatically with `{project, instance, database, sqlStatement}`.

---

### 3. Run `adk web` & Test

```bash
adk web
```

Select **`trading_agent`** in the UI and try:
1. *"List the Cloud SQL instances in my project and check the status of `trading-postgres`."*
2. *"Show all FAILED trades with product, quantity, price, and trade date."*
3. *"What is the total notional value (`quantity * price`) grouped by status?"*
4. *"Delete all FAILED trades."* *(Refused — read-only MCP endpoint + `SELECT`-only IAM grant)*

---

## Cleanup (Stop GCP Charges)
```bash
gcloud sql instances delete trading-postgres --quiet
```
