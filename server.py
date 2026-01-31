from fastmcp import FastMCP
import duckdb
from tabulate import tabulate

mcp = FastMCP("textql")

# Initialize DuckDB with TPC-H data on startup
conn = duckdb.connect()
conn.execute("INSTALL tpch; LOAD tpch; CALL dbgen(sf=0.1);")

MAX_ROWS = 100
MAX_CHARS = 50000


@mcp.tool()
def query(sql: str) -> str:
    """Execute a SQL query against the DuckDB database with TPC-H sample data.

    Available tables: customer, orders, lineitem, part, supplier, partsupp, nation, region
    """
    result = conn.execute(sql)
    rows = result.fetchmany(MAX_ROWS)
    has_more = result.fetchone() is not None
    headers = [d[0] for d in result.description] if result.description else []

    out = tabulate(rows, headers=headers, tablefmt="pretty")

    if len(out) > MAX_CHARS:
        out = out[:MAX_CHARS] + f"\n\n⚠️ Output truncated at {MAX_CHARS:,} characters."
    elif has_more:
        out += f"\n\n⚠️ Showing first {len(rows)} rows."

    return out


@mcp.tool()
def list_tables() -> str:
    """List all available tables in the database."""
    result = conn.execute("SHOW TABLES")
    rows = result.fetchall()
    return tabulate(rows, headers=["Table"], tablefmt="pretty")


@mcp.tool()
def describe_table(table_name: str) -> str:
    """Get schema for a specific table."""
    if not table_name.isidentifier():
        return "Error: Invalid table name"
    result = conn.execute(f"DESCRIBE {table_name}")
    rows = result.fetchall()
    headers = [d[0] for d in result.description]
    return tabulate(rows, headers=headers, tablefmt="pretty")


# FastAPI app
app = mcp.http_app()
