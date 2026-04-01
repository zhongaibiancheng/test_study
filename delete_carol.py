import psycopg2

conn_params = {
    "host": "localhost",
    "port": 5432,
    "database": "default_db",
    "user": "admin",
    "password": "adminpass"
}

conn = psycopg2.connect(**conn_params)
cursor = conn.cursor()

cursor.execute("DELETE FROM users WHERE username = 'carol_li';")
conn.commit()

print(f"已删除记录数: {cursor.rowcount}")

cursor.close()
conn.close()
