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

# 删除旧的中文表
cursor.execute("DROP TABLE IF EXISTS 考勤状况 CASCADE;")
conn.commit()
print("已删除中文表 '考勤状况'")

# 创建英文表
cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance_records (
    id SERIAL PRIMARY KEY,
    date DATE NOT NULL,
    employee_id INTEGER NOT NULL,
    clock_in TIME,
    clock_out TIME,
    is_late BOOLEAN DEFAULT FALSE,
    left_early BOOLEAN DEFAULT FALSE,
    overtime BOOLEAN DEFAULT FALSE
);
""")
conn.commit()

print("表 'attendance_records' 创建成功")

cursor.close()
conn.close()
