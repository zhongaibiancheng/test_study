import psycopg2

conn_params = {
    "host": "localhost",
    "port": 5432,
    "database": "default_db",
    "user": "admin",
    "password": "adminpass"
}

conn = psycopg2.connect(**conn_params)
conn.autocommit = True
cursor = conn.cursor()

cursor.execute("""
    SELECT column_name, data_type, is_nullable, column_default
    FROM information_schema.columns
    WHERE table_name = 'users' AND table_schema = 'public'
    ORDER BY ordinal_position;
""")

columns = cursor.fetchall()

print("users 表结构:\n")
for col_name, data_type, nullable, default in columns:
    null_str = "NULL" if nullable == 'YES' else "NOT NULL"
    print(f"  {col_name} ({data_type}) {null_str}")

cursor.close()
conn.close()
