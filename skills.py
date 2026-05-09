from typing import TypedDict


class Skill(TypedDict):
    """A skill that can be progressively disclosed to the agent."""
    name: str
    description: str
    content: str


# SKILLS: list[Skill] = [
#     {
#         "name": "postgresql-sql",
#         "description": (
#             "Write and execute PostgreSQL SQL queries. Use when the user asks "
#             "to query data, run aggregations, filter rows, join tables, or "
#             "explore a PostgreSQL database schema."
#         ),
#         "content": """
# # PostgreSQL SQL Skill

# Execute SQL queries against a PostgreSQL database.

# ## Critical Syntax Rules

# ### String Literals
# - Use single quotes for string literals: `'hello'`
# - Never use double quotes for string values - double quotes are for identifiers only

# ### Case-Insensitive Matching
# - PostgreSQL uses `ILIKE` for case-insensitive pattern matching
# - Use `LIKE` for case-sensitive matching
# - Wildcards: `%` matches zero or more characters, `_` matches one character

# ### Identifiers
# - Use double quotes for identifiers that contain spaces or uppercase letters: `"User Name"`
# - Unquoted identifiers are folded to lowercase automatically

# ### Type Casting
# - Use the `::` operator for casting: `'2024-01-01'::date`, `count::text`
# - Alternative: `CAST(count AS text)`

# ### Limit and Offset
# - `LIMIT n` returns n rows
# - `OFFSET n` skips n rows
# - `LIMIT n OFFSET m` is the standard order

# ### Null Handling
# - Use `IS NULL` and `IS NOT NULL` - never `= NULL`
# - `COALESCE(value, default)` returns default if value is null

# ### Aggregation
# - Common functions: `COUNT()`, `SUM()`, `AVG()`, `MIN()`, `MAX()`
# - Use `GROUP BY` for all non-aggregated columns in the select list

# ### Date and Time
# - Current timestamp: `NOW()` or `CURRENT_TIMESTAMP`
# - Extract parts: `EXTRACT(YEAR FROM created_at)`
# - Interval arithmetic: `created_at + INTERVAL '7 days'`

# ### Ordering
# - `ORDER BY column ASC` or `ORDER BY column DESC`
# - NULLs sort first by default in ASC; use `NULLS LAST` to override

# ## Query Structure
# Start with `SELECT`, then `FROM`, then `JOIN`, then `WHERE`, then `GROUP BY`,
# then `HAVING`, then `ORDER BY`, then `LIMIT`.
# """,
#     },
# ]


SKILLS: list[Skill] = [
    {
        "name": "postgresql-sql",
        "description": (
    "Advanced PostgreSQL SQL querying and relational data analysis skill. "
    "Generate complete PostgreSQL queries in a single attempt whenever possible. "
    "Avoid decomposing tasks into multiple sequential SQL queries unless absolutely required. "
    "Prefer solving the entire user request using one optimized SQL statement with "
    "JOINs, CTEs, subqueries, aggregations, and window functions when needed. "

    "Do NOT perform step-by-step exploratory querying such as:\n"
    "- Querying one table first\n"
    "- Then querying another table\n"
    "- Then combining results manually\n\n"

    "Instead:\n"
    "- Analyze the schema first\n"
    "- Infer relationships\n"
    "- Build a single complete SQL query\n"
    "- Execute only the final query\n\n"

    "Minimize database round trips and tool calls. "
    "Never generate intermediate reasoning queries for information that can be retrieved "
    "through JOINs or subqueries in one execution. "
    "Prefer explicit JOIN syntax and production-grade optimized SQL."
    "You have access to the following database tables:\n\n"

    "Table: users\n"
    "- id\n"
    "- name\n"
    "- email\n"
    "- signup_date\n"
    "- role\n\n"

    "Table: sessions\n"
    "- id\n"
    "- title\n"
    "- speaker_name\n"
    "- session_date\n"
    "- room\n"
    "- type\n\n"

    "Use this skill whenever the user needs to query, analyze, aggregate, "
    "transform, or explore data stored in PostgreSQL databases. "
    "Specialized in writing accurate multi-table JOIN queries using "
    "INNER JOIN, LEFT JOIN, RIGHT JOIN, FULL OUTER JOIN, CROSS JOIN, "
    "and self joins based on foreign key relationships and shared columns. "
    "Carefully analyze table schemas before generating JOIN conditions "
    "to avoid cartesian products or incorrect mappings. "
    "Supports production-grade SQL including subqueries, CTEs, window functions, "
    "nested aggregations, JSONB operations, array handling, pagination, "
    "date/time filtering, conditional expressions, ranking, and performance-aware queries. "
    "Always use explicit JOIN syntax instead of implicit joins. "
    "When multiple tables are involved, identify primary keys and foreign keys first, "
    "then construct joins step-by-step with clear aliases. "
    "Prefer readable SQL with proper indentation and aliases for every table. "
    "Validate GROUP BY correctness and ensure aggregated queries return accurate results. "
    "Use PostgreSQL best practices for NULL handling, type casting, filtering, "
    "sorting, and case-insensitive matching with ILIKE."
),
        "content": """
            # PostgreSQL SQL Skill

            Execute SQL queries against a PostgreSQL database.

            ## Critical Syntax Rules

            ### String Literals
            - Use single quotes for string literals: `'hello'`
            - Never use double quotes for string values - double quotes are for identifiers only

            ### Case-Insensitive Matching
            - PostgreSQL uses `ILIKE` for case-insensitive pattern matching
            - Use `LIKE` for case-sensitive matching
            - Wildcards: `%` matches zero or more characters, `_` matches one character

            ### Identifiers
            - Use double quotes for identifiers that contain spaces or uppercase letters: `"User Name"`
            - Unquoted identifiers are folded to lowercase automatically

            ### Type Casting
            - Use the `::` operator for casting: `'2024-01-01'::date`, `count::text`
            - Alternative: `CAST(count AS text)`

            ### Limit and Offset
            - `LIMIT n` returns n rows
            - `OFFSET n` skips n rows
            - `LIMIT n OFFSET m` is the standard order

            ### Null Handling
            - Use `IS NULL` and `IS NOT NULL` - never `= NULL`
            - `COALESCE(value, default)` returns default if value is null

            ### Aggregation
            - Common functions: `COUNT()`, `SUM()`, `AVG()`, `MIN()`, `MAX()`
            - Use `GROUP BY` for all non-aggregated columns in the select list

            ### Date and Time
            - Current timestamp: `NOW()` or `CURRENT_TIMESTAMP`
            - Extract parts: `EXTRACT(YEAR FROM created_at)`
            - Interval arithmetic: `created_at + INTERVAL '7 days'`

            ### Ordering
            - `ORDER BY column ASC` or `ORDER BY column DESC`
            - NULLs sort first by default in ASC; use `NULLS LAST` to override

            ## Query Structure
            Start with `SELECT`, then `FROM`, then `JOIN`, then `WHERE`, then `GROUP BY`,
            then `HAVING`, then `ORDER BY`, then `LIMIT`.
            """,
    },
]