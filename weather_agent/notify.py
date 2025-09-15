# !/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    ：2025/9/8 14:50
# @Author  : _Gy
# @File    : notify.py
# @Software: PyCharm
import smtplib
from email.utils import formataddr
import smtplib
from email.mime.text import MIMEText
from email.header import Header

def send_email(content, to_email="519534494@qq.com"):
    host = "smtp.qq.com"  # QQ邮箱为例
    port = 587
    from_email = "519534494@qq.com"
    password = "mhdgvjtvnipybjij"  # 注意：不是登录密码，是开启SMTP后生成的授权码！

    msg = MIMEText(content, 'plain', 'utf-8')
    msg['From'] = formataddr(("天气小助手", from_email), charset='utf-8')
    msg['To'] = formataddr(("收件人", to_email), charset='utf-8')
    msg['Subject'] = Header("🌤 今日天气预报")

    server = smtplib.SMTP(host, port)
    server.starttls()
    server.login(from_email, password)
    server.sendmail(from_email, [to_email], msg.as_string())
    server.quit()
    print("✅ 天气预报已发送！")