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

cursor.execute("SELECT COUNT(*) FROM users;")
count = cursor.fetchone()[0]

print(f"users 表当前记录数: {count}")

cursor.close()
conn.close()
