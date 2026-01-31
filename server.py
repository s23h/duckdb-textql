from fastmcp import FastMCP
import duckdb

mcp = FastMCP("textql")

# Initialize DuckDB with TPC-H data on startup
conn = duckdb.connect()
conn.execute("INSTALL tpch; LOAD tpch; CALL dbgen(sf=0.1);")


@mcp.tool()
def execute_sql(query: str) -> dict:
    """Execute a SQL query against the database. Returns results as list of dicts."""
    result = conn.execute(query).fetchdf()
    return {"columns": list(result.columns), "rows": result.to_dict("records")}


@mcp.tool()
def list_tables() -> list[str]:
    """List all available tables in the database."""
    tables = conn.execute("SHOW TABLES").fetchall()
    return [t[0] for t in tables]


@mcp.tool()
def describe_table(table_name: str) -> list[dict]:
    """Get schema for a specific table."""
    # Sanitize table name to prevent SQL injection
    if not table_name.isidentifier():
        return [{"error": "Invalid table name"}]
    result = conn.execute(f"DESCRIBE {table_name}").fetchdf()
    return result.to_dict("records")


# FastAPI app
app = mcp.http_app()
