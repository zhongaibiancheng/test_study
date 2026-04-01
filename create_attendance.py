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

cursor.execute("""
CREATE TABLE IF NOT EXISTS 考勤状况 (
    id SERIAL PRIMARY KEY,
    日期 DATE NOT NULL,
    员工id INTEGER NOT NULL,
    几点打卡上班 TIME,
    几点打卡下班 TIME,
    是否迟到 BOOLEAN DEFAULT FALSE,
    是否早退 BOOLEAN DEFAULT FALSE,
    是否加班 BOOLEAN DEFAULT FALSE
);
""")
conn.commit()

print("表 '考勤状况' 创建成功")

cursor.close()
conn.close()
