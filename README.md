# DuckDB TextQL MCP Server

A FastMCP server that provides SQL query capabilities against a DuckDB database with TPC-H sample data.

## Tools

- `execute_sql(query)` - Execute SQL queries and return results
- `list_tables()` - List all available tables
- `describe_table(table_name)` - Get schema for a table

## TPC-H Tables

| Table | Description | Rows (sf=0.1) |
|-------|-------------|---------------|
| customer | Customer info | ~15,000 |
| orders | Order headers | ~150,000 |
| lineitem | Order line items | ~600,000 |
| part | Products | ~20,000 |
| supplier | Suppliers | ~1,000 |
| partsupp | Part-supplier | ~80,000 |
| nation | Countries | 25 |
| region | Regions | 5 |

## Local Development

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn server:app --reload
```

## Deploy to Cloud Run

```bash
# Build and push
gcloud builds submit --tag gcr.io/YOUR_PROJECT/duckdb-textql

# Deploy
gcloud run deploy duckdb-textql \
  --image gcr.io/YOUR_PROJECT/duckdb-textql \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

## Configure in Suna

Add as custom MCP in agent config:

```json
{
  "name": "TextQL",
  "customType": "http",
  "config": {
    "url": "https://duckdb-textql-XXXXX.us-central1.run.app/mcp"
  },
  "enabledTools": ["execute_sql", "list_tables", "describe_table"]
}
```

## Example Queries

- "What tables are in the database?"
- "Show me the top 10 customers by total order value"
- "What's the revenue breakdown by region?"
- "Which suppliers have the most parts?"
