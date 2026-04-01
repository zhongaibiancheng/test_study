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

cursor.execute("ALTER TABLE users RENAME TO employee;")
conn.commit()

print("表名已从 'users' 修改为 'employee'")

cursor.close()
conn.close()
