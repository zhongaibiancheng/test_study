import psycopg2
from datetime import date, timedelta

conn_params = {
    "host": "localhost",
    "port": 5432,
    "database": "default_db",
    "user": "admin",
    "password": "adminpass"
}

conn = psycopg2.connect(**conn_params)
cursor = conn.cursor()

# 先清空考勤表
cursor.execute("TRUNCATE attendance_records RESTART IDENTITY;")
conn.commit()

# 获取所有员工ID
cursor.execute("SELECT id, username FROM employee;")
employees = cursor.fetchall()

# 2026年3月的所有工作日 (周一到周五)
work_days = []
d = date(2026, 3, 1)
while d <= date(2026, 3, 31):
    if d.weekday() < 5:  # 0-4 是周一到周五
        work_days.append(d)
    d += timedelta(days=1)

# 预设的打卡时间模式（随机分配）
# 标准上班时间 09:00，下班时间 18:00
import random
random.seed(42)  # 固定种子保证可重复

records = []
for emp_id, emp_name in employees:
    for day in work_days:
        rand = random.random()

        # 迟到概率 15%，早退概率 10%，同时迟到早退概率 5%
        is_late = False
        left_early = False
        overtime = False

        if rand < 0.05:
            # 即迟到又早退
            is_late = True
            left_early = True
            clock_in = "09:25"
            clock_out = "17:30"
        elif rand < 0.15:
            # 迟到
            is_late = True
            clock_in = "09:15"
            clock_out = "18:10"
        elif rand < 0.25:
            # 早退
            left_early = True
            clock_in = "08:55"
            clock_out = "17:30"
        elif rand > 0.90:
            # 加班
            overtime = True
            clock_in = "08:50"
            clock_out = "20:00"
        else:
            # 正常
            clock_in = "08:58"
            clock_out = "18:05"

        records.append((
            day,
            emp_id,
            clock_in,
            clock_out,
            is_late,
            left_early,
            overtime
        ))

# 批量插入
cursor.executemany("""
    INSERT INTO attendance_records (date, employee_id, clock_in, clock_out, is_late, left_early, overtime)
    VALUES (%s, %s, %s, %s, %s, %s, %s);
""", records)

conn.commit()

# 统计
cursor.execute("""
    SELECT
        e.username,
        COUNT(*) as total_days,
        SUM(CASE WHEN a.is_late THEN 1 ELSE 0 END) as late_days,
        SUM(CASE WHEN a.left_early THEN 1 ELSE 0 END) as early_days,
        SUM(CASE WHEN a.overtime THEN 1 ELSE 0 END) as overtime_days
    FROM attendance_records a
    JOIN employee e ON a.employee_id = e.id
    GROUP BY e.username
    ORDER BY MIN(e.id);
""")

stats = cursor.fetchall()

print(f"OK! 成功生成 {len(records)} 条考勤记录（2026年3月）")
print(f"   工作日天数: {len(work_days)} 天\n")
print("员工考勤统计：")
print(f"{'员工':<15} {'总天数':>6} {'迟到':>6} {'早退':>6} {'加班':>6}")
print("-" * 45)
for username, total, late, early, ot in stats:
    print(f"{username:<15} {total:>6} {late:>6} {early:>6} {ot:>6}")

cursor.close()
conn.close()
