#!/usr/bin/python3
# coding: UTF-8

import RPi.GPIO as GPIO  # 為了讀取針腳
import requests  # 為了使用 LINE Notify
import os  # 為了使用系統 terminal
import picamera  # 為了使用相機
import time  # 為了使用時間 delay
import netifaces as ni
from dotenv import load_dotenv

# 載入環境變數
load_dotenv()

# 從環境變數讀取設定
LINE_NOTIFY_TOKEN = os.getenv('LINE_NOTIFY_TOKEN')
if not LINE_NOTIFY_TOKEN:
    raise ValueError("請設定 LINE_NOTIFY_TOKEN 環境變數")

# 取得本機 IP
ni.ifaddresses('wlan0')
ip = ni.ifaddresses('wlan0')[2][0]['addr']

# 取得腳本所在目錄 (用於相對路徑)
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DANGER_IMG_PATH = os.path.join(SCRIPT_DIR, 'danger.jpg')


def iplocation():
    """發送設備 IP 位址到 LINE"""
    payload = {'message': f'🔥 火災偵測系統已啟動\n📍 IP: {ip}'}
    headers = {'Authorization': f'Bearer {LINE_NOTIFY_TOKEN}'}
    requests.post('https://notify-api.line.me/api/notify', data=payload, headers=headers)

os.system("sudo service motion start")
os.system("lxterminal -e python3 ./app.py")
os.system("lxterminal -e python3 ./app1.py")
iplocation()
time.sleep(1)

def takepic():
    """停止串流並拍攝現場照片"""
    os.system("sudo service motion stop")
    time.sleep(1)
    camera = picamera.PiCamera()
    time.sleep(1)  # 相機預熱時間
    camera.capture(DANGER_IMG_PATH)
    camera.close()

def makenoice():
	GPIO.setwarnings(False)
	GPIO.setup(12, GPIO.OUT)
	p = GPIO.PWM(12, 50)
	p.start(50)
	p.ChangeFrequency(650)
	time.sleep(0.4)
	p.ChangeFrequency(750)
	time.sleep(0.6)
	p.ChangeFrequency(650)
	time.sleep(0.4)
	p.ChangeFrequency(750)
	time.sleep(0.6)
	p.ChangeFrequency(650)
	time.sleep(0.4)
	p.ChangeFrequency(750)
	time.sleep(0.6)

def line_notify():
    """發送火災警報到 LINE (含現場照片)"""
    payload = {'message': '🔥🚨 失火警報！請立即確認！'}
    headers = {'Authorization': f'Bearer {LINE_NOTIFY_TOKEN}'}
    with open(DANGER_IMG_PATH, 'rb') as img_file:
        files = {'imageFile': img_file}
        requests.post('https://notify-api.line.me/api/notify', data=payload, headers=headers, files=files)

try:
	while True:
		GPIO.setmode(GPIO.BCM)
		GPIO.setup(14, GPIO.IN)
	
		if GPIO.input(14) == GPIO.LOW:
			takepic()
			line_notify()
			makenoice()
			print("smoke detected")
			time.sleep(1)
			
		else:
			os.system("sudo service motion start")
			print("runninng")
			time.sleep(1)
	
except KeyboardInterrupt:
	print("stopped")
	GPIO.cleanup()
