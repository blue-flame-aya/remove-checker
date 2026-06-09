import json
import glob
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
from time import sleep
from pathlib import Path
from bs4 import BeautifulSoup
import re
import requests
import os
import sys
from datetime import datetime, timedelta, date
import csv
import pandas as pd

i = 1

while True:
    try:
        #日付を引数に入れる
        sleep(1)
        today     = str(date.today().strftime('%Y%m%d'))
        yesterday = str((datetime.now() - timedelta(i)).strftime('%Y%m%d'))
        following_t = "following_" + today + ".csv"
        followers_t = "followers_" + today + ".csv"
        following_y = "following_" + yesterday + ".csv"
        followers_y = "followers_" + yesterday + ".csv"

        with open(followers_y, "r", encoding = "utf-8-sig") as f:
            break

    except:
        i += 1

"""
#起動済みのChromeに接続
options = webdriver.ChromeOptions()
options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
d = DesiredCapabilities.CHROME
d['goog:loggingPrefs'] = { 'performance': 'ALL' }
browser = webdriver.Chrome(options=options, desired_capabilities=d)

#twitter_followingに移動
Instagram = "https://twitter.com/kuboshiorioshi/following"
browser.get(Instagram)
sleep(3)

for i in range(40):
    cur_source = browser.page_source
    with open("following.html", "w") as f:
        f.write(cur_source)

    soup = BeautifulSoup(open("following.html"), "html.parser")

    following_list = soup.find_all(class_="css-18t94o4 css-1dbjc4n r-1ny4l3l r-ymttw5 r-1f1sjgu r-o7ynqc r-6416eg")
    for j in range(20):
        following_user_prifile = following_list[j]
        following_user_data    = following_user_prifile.find_all(class_="css-901oao css-16my406 r-1tl8opc r-bcqeeo r-qvutc0")
        following_user_name    = following_user_data[0].text
        following_user_id      = following_user_data[1].text

        print(following_user_name)
        print(following_user_id)
        print("")

        with open(following_t, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([following_user_name, following_user_id])
        
        if following_user_id == "@nogizaka46":
            break

    if following_user_id == "@nogizaka46":
        break

    browser.execute_script("window.scrollBy(0, 1080);")
    sleep(1)

hoge = pd.read_csv(following_t)
# データフレーム型に格納
df = pd.DataFrame(hoge)
#重複を確認
df.duplicated()
#重複を削除
sindf = df.drop_duplicates()
sindf
# CSVで保存
sindf.to_csv(following_t, index=False, encoding='utf-8-sig')


#twitter_followersに移動
Instagram = "https://twitter.com/kuboshiorioshi/followers"
browser.get(Instagram)
sleep(3)

for i in range(80):
    cur_source = browser.page_source
    with open("followers.html", "w") as f:
        f.write(cur_source)

    soup = BeautifulSoup(open("followers.html"), "html.parser")

    followers_list = soup.find_all(class_="css-18t94o4 css-1dbjc4n r-1ny4l3l r-ymttw5 r-1f1sjgu r-o7ynqc r-6416eg")
    for j in range(20):
        followers_user_prifile = followers_list[j]
        followers_user_data    = followers_user_prifile.find_all(class_="css-901oao css-16my406 r-1tl8opc r-bcqeeo r-qvutc0")
        followers_user_name    = followers_user_data[0].text
        followers_user_id      = followers_user_data[1].text

        print(followers_user_name)
        print(followers_user_id)
        print("")

        with open(followers_t, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([followers_user_name, followers_user_id])
        
        if followers_user_id == "@nogizakanakada":
            break

    if followers_user_id == "@nogizakanakada":
        break

    browser.execute_script("window.scrollBy(0, 1080);")
    sleep(1)

hoge = pd.read_csv(followers_t)
# データフレーム型に格納
df = pd.DataFrame(hoge)
#重複を確認
df.duplicated()
#重複を削除
sindf = df.drop_duplicates()
sindf
# CSVで保存
sindf.to_csv(followers_t, index=False, encoding='utf-8-sig')"""

#今日基準で比較
y_list = [following_y, followers_y]
for y_n, csv_name_t in enumerate([following_t, followers_t]):
    csv_name_y = y_list[y_n]
    print("")
    print(csv_name_y)
    with open(csv_name_t, "r", encoding = "utf-8-sig") as f:
        readers_t = csv.reader(f)
        for row_t in readers_t:
            user_name_t = row_t[0]
            user_id_t   = row_t[1]

            exist_n = 0
            with open(csv_name_y, "r", encoding = "utf-8-sig") as g:
                readers_y = csv.reader(g)
                for row_y in readers_y:
                    user_name_y = row_y[0]
                    user_id_y   = row_y[1]
                    
                    if user_name_t == user_name_y:
                        exist_n = 1
                    
                    elif user_id_t == user_id_y:
                        exist_n = 1
            
            if exist_n == 0:
                print(user_name_t, user_id_t)

#前日基準で比較
today_list = [following_t, followers_t]
for today_n, csv_name_y in enumerate([following_y, followers_y]):
    csv_name_t = today_list[today_n]
    print("")
    print(csv_name_t)
    with open(csv_name_y, "r", encoding = "utf-8-sig") as f:
        readers_y = csv.reader(f)
        for row_y in readers_y:
            user_name_y = row_y[0]
            user_id_y   = row_y[1]

            exist_n = 0
            with open(csv_name_t, "r", encoding = "utf-8-sig") as g:
                readers_t = csv.reader(g)
                for row_t in readers_t:
                    user_name_t = row_t[0]
                    user_id_t   = row_t[1]
                    
                    if user_name_y == user_name_t:
                        exist_n = 1
                    
                    elif user_id_y == user_id_t:
                        exist_n = 1
            
            if exist_n == 0:
                print(user_name_y, user_id_y)
