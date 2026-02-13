from mpython import *

import network

yourwifiname=""
yourwifipass=""
yourkey=""
my_wifi = wifi()

try_connect_wifi(my_wifi, yourwifiname,yourwifipass, 5)

import json

import urequests

import machine

import time

from machine import RTC

def RTCdate(flag):
   rtc = RTC()
   dt = rtc.datetime()
   date_str = "{}年{}月{}日".format(dt[0], dt[1], dt[2])
   time_str = "{}时:{}分:{}秒".format(dt[4], dt[5], dt[6])
   if flag == 0:
       return date_str
   else:
       return time_str

import _thread

from lv_gui import *

gui = GUI()
_thread.stack_size(8192)

def get_seni_weather(_url, _location):
    _url = _url + "&location=" + _location.replace(" ", "%20")
    response = urequests.get(_url)
    json = response.json()
    response.close()
    return json
try:
    w1 = get_seni_weather("https://api.seniverse.com/v3/weather/now.json?key="+yourkey, "ip")
    weather_date = w1["results"][0]["now"]["text"]
    sync_ntp(utc=8, host="ntp.aliyun.com")
    print('正在启动TheEspmiror~Esp32S3魔镜......')
except:
    print('Error:魔镜启动失败')
    machine.reset()
print('======魔镜系统已启动======')
while True:
    if time.time() % 60 == 0:
        weather_date = w1["results"][0]["now"]["text"]
        print('同步天气...')
    if time.time() % 3600 == 0:
        sync_ntp(utc=8, host="ntp.aliyun.com")
        print('同步时间...')
    timedate = ''
    if len(RTCdate(1)[ : int((RTCdate(1).find('时') - 1) + 1)]) == 1:
        timedate = str(timedate) + str('0' + RTCdate(1)[ : int((RTCdate(1).find('时') - 1) + 1)])
    else:
        timedate = str(timedate) + str(RTCdate(1)[ : int((RTCdate(1).find('时') - 1) + 1)])
    timedate = str(timedate) + str(':')
    if len(RTCdate(1)[int(RTCdate(1).find('时') + 2) : int((RTCdate(1).find('分') - 1) + 1)]) == 1:
        timedate = str(timedate) + str('0' + RTCdate(1)[int(RTCdate(1).find('时') + 2) : int((RTCdate(1).find('分') - 1) + 1)])
    else:
        timedate = str(timedate) + str(RTCdate(1)[int(RTCdate(1).find('时') + 2) : int((RTCdate(1).find('分') - 1) + 1)])
    gui.fill(type=0)
    gui.set_bg_color(0x000000)
    gui.draw_dot_digit(35, 10, timedate, 0xffffff, pixel_size=3, pixel_spacing=0)
    gui.draw_label(text=str('                        ' + weather_date), row=5, color=0x66ffff, wrap=False)
    gui.update()
