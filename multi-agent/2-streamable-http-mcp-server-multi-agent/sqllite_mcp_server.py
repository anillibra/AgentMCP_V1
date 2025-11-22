import click
import logging
import sys
import sqlite3
import os
from fastmcp import FastMCP


DB_PATH = "db.sqlite"


def init_db():
    """Create database and seed sample data if DB is new."""
    is_new = not os.path.exists(DB_PATH)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Create table if not exists
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS employees (
            eno INTEGER PRIMARY KEY,
            ename TEXT NOT NULL,
            salary REAL,
            deptname TEXT
        );
        """
    )

    if is_new:
        logging.info("Database not found. Creating new DB and inserting seed records...")

        seed_data = [
            (1, "Amit Kumar", 55000, "IT"),
            (2, "Sneha Patel", 48000, "HR"),
            (3, "Rahul Sharma", 62000, "Finance"),
            (4, "Priya Singh", 45000, "Marketing"),
            (5, "Vikram Rao", 72000, "IT"),
            (6, "Neha Agarwal", 53000, "Finance"),
            (7, "Suresh Nair", 60000, "Operations"),
            (8, "Manisha Gupta", 47000, "HR"),
            (9, "Aditya Mehta", 68000, "IT"),
            (10, "Ritu Chaudhary", 49000, "Marketing"),
        ]

        cursor.executemany(
            "INSERT INTO employees (eno, ename, salary, deptname) VALUES (?, ?, ?, ?);",
            seed_data,
        )

        conn.commit()
        logging.info("Seed data inserted.")

    conn.close()


def get_conn():
    """Get database connection."""
    try:
        return sqlite3.connect(DB_PATH)
    except Exception as e:
        logging.error(f"SQLite connection error: {e}")
        sys.exit(1)


@click.command()
@click.option("--port", default=6001, help="Port number to run the server on")
@click.option("--log-level", default="DEBUG", help="Logging level (e.g., DEBUG, INFO)")
def main(port: int, log_level: str) -> None:
    # Setup Logging
    logging.basicConfig(
        level=getattr(logging, log_level.upper()),
        format="%(asctime)s - %(levelname)s - %(message)s",
    )

    # Initialize DB (create + seed if needed)
    init_db()

    # Create MCP server
    mcp = FastMCP(
        "SQLite Employee Server",
        host="localhost",
        port=port,
        stateless_http=True,
    )

    @mcp.tool(description="Run a SELECT query on employees database", title="Run Query")
    def run_query(query: str) -> dict:
        try:
            conn = get_conn()
            cursor = conn.cursor()
            cursor.execute(query)

            columns = [col[0] for col in cursor.description]
            rows = cursor.fetchall()
            conn.close()

            return {"columns": columns, "rows": rows}
        except Exception as e:
            logging.error(f"Query error: {e}")
            return {"error": str(e)}

    @mcp.tool(description="Execute INSERT/UPDATE/DELETE queries", title="Execute SQL")
    def execute(query: str) -> dict:
        try:
            conn = get_conn()
            cursor = conn.cursor()
            cursor.execute(query)
            conn.commit()

            affected = cursor.rowcount
            conn.close()

            return {"status": "ok", "rows_affected": affected}
        except Exception as e:
            logging.error(f"Execution error: {e}")
            return {"error": str(e)}

    logging.info(f"MCP SQLite server ready on http://localhost:{port}/mcp")
    mcp.run(transport="streamable-http")


if __name__ == "__main__":
    main()
