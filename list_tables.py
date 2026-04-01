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
    SELECT table_name
    FROM information_schema.tables
    WHERE table_schema = 'public'
    ORDER BY table_name;
""")

tables = cursor.fetchall()

print(f"数据库中的表 ({len(tables)} 个):\n")
for i, (table_name,) in enumerate(tables, 1):
    print(f"  {i}. {table_name}")

cursor.close()
conn.close()
