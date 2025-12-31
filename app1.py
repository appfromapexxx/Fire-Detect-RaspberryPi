#!/usr/bin/python3
# coding: UTF-8

from flask import Flask, render_template
from flask import request, jsonify
import requests
import json
import os
import netifaces as ni
from dotenv import load_dotenv

# 載入環境變數
load_dotenv()

# 從環境變數讀取設定
API_BASE_URL = os.getenv('API_BASE_URL', 'http://localhost:3000')

# 取得本機 IP
ni.ifaddresses('wlan0')
ip = ni.ifaddresses('wlan0')[2][0]['addr']


def get(url):
    """從指定 URL 取得 JSON 資料"""
    try:
        res = requests.get(url)
        return res.json()
    except Exception:
        return False


app = Flask(__name__)


@app.route('/')
def index():
    """酒精感測器狀態頁面"""
    data = get(f'{API_BASE_URL}/alocovalue')

    img1 = './static/redcup.png'
    img2 = './static/greencup.png'
    img3 = './static/yellowcup.png'
    img4 = './static/graycup.png'

    # 根據酒精濃度等級顯示不同顏色
    if data and data.get('level') == "1":
        return render_template('index1.html', img1=img2, img2=img4, img3=img4, level="安全")
    elif data and data.get('level') == "2":
        return render_template('index1.html', img1=img4, img2=img3, img3=img4, level="注意")
    else:
        return render_template('index1.html', img1=img4, img2=img4, img3=img1, level="危險")


if __name__ == "__main__":
    app.run(debug=True, host=ip, port=8002)
