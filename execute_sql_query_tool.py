import os
import psycopg2
from psycopg2.extras import RealDictCursor
from langchain.tools import tool


# Connection config - matches docker-compose.yml
DB_CONFIG = {
    "host": os.getenv("POSTGRES_HOST", "localhost"),
    "port": os.getenv("POSTGRES_PORT", "5432"),
    "dbname": os.getenv("POSTGRES_DB", "conference"),
    "user": os.getenv("POSTGRES_USER", "agent"),
    "password": os.getenv("POSTGRES_PASSWORD", "agentpass"),
}


def get_connection():
    """Create a new PostgreSQL connection."""
    return psycopg2.connect(**DB_CONFIG)


@tool
def execute_sql_query(sql_query: str) -> str:
    """
    Execute a read-only SQL query against the PostgreSQL database.
    
    Use this to retrieve data from tables such as 'users' or 'sessions'.
    Always use the postgresql-sql skill to generate the query before calling this tool.
    
    Args:
        sql_query: A valid PostgreSQL SELECT statement.
    
    Returns:
        Query results formatted as a markdown table, or an error message.
    """
    # Safety guard: reject anything that is not a SELECT
    cleaned = sql_query.strip().upper()
    if not cleaned.startswith("SELECT"):
        return "Error: Only SELECT queries are allowed for safety."
    
    try:
        conn = get_connection()
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(sql_query)
            rows = cur.fetchall()
            
            if not rows:
                return "Query executed successfully but returned no rows."
            
            # Format as markdown table
            headers = "| " + " | ".join(rows[0].keys()) + " |"
            separators = "|" + "|".join(["---"] * len(rows[0])) + "|"
            lines = [headers, separators]
            
            for row in rows:
                values = "| " + " | ".join(str(v) for v in row.values()) + " |"
                lines.append(values)
            
            return "\n".join(lines)
            
    except psycopg2.Error as e:
        return f"PostgreSQL Error: {e.pgerror or str(e)}"
    except Exception as e:
        return f"Unexpected error: {str(e)}"
    finally:
        if conn:
            conn.close()


# --- Quick manual test ---
# if __name__ == "__main__":
#     result = execute_sql_query.invoke({
#         "sql_query": 'SELECT name, email FROM users WHERE email ILIKE \'%gmail%\' ORDER BY signup_date DESC'
#     })
#     print(result)