# !/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    ：2025/9/8 14:49
# @Author  : _Gy
# @File    : main.py
# @Software: PyCharm
import schedule
import time
from datetime import datetime
from weather import get_weather
from notify import send_email

def job():
    print(f"[{datetime.now()}] 开始执行天气预报任务...")
    city = "Shanghai"  # 修改为你想查询的城市
    report = get_weather()
    send_email(report)  # 或 send_email(...)
    print("任务完成！")


# 每天早上 8:00 执行
# schedule.every().day.at("08:00").do(job)

# 测试：先运行一次
job()

# 保持程序运行
while True:
    schedule.run_pending()
    time.sleep(60)  # 每分钟检查一次