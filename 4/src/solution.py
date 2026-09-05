import psycopg
from psycopg.rows import dict_row


conn = psycopg.connect(
    host="127.0.0.1",
    port=5432,
    user="python_sql_user",
    password="python_sql_password",
    dbname="python_sql_db",
    row_factory=dict_row,
)


# BEGIN (write your solution here)

# END
