import requests
from bs4 import BeautifulSoup
total = 0
import re

def clean_text(s):
    if not s:
        return ""
    # 换行/制表 → 空格
    s = re.sub(r'[\r\n\t]+', ' ', s)
    # HTML实体
    s = re.sub(r'&[a-zA-Z]+;', '', s)
    # 去括号“符号”，保留括号内文字
    s = re.sub(r'[（）()\[\]【】<>《》]', '', s)
    # 压缩空格
    s = re.sub(r'\s+', ' ', s)
    return s.strip()

import csv
with open("福大教务通知.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["日期", "通知人", "标题", "详情链接", "正文"])
    
    #================首页=================

    url = "https://jwch.fzu.edu.cn/jxtz.htm"
    header = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36 Edg/157.0.0.0"}
    r = requests.get(url = url,headers = header)
    r.encoding = "utf-8"
    html = r.text
    soup = BeautifulSoup(html,"html.parser")
    lis = soup.select("ul.list-gl li")#select 用的是 CSS 选择器语法，ul.list-gl li 意思是"class 为 list-gl 的 ul 下面所有 li"
    for li in lis:
        span = li.find("span",class_="doclist_time")
        a = li.find("a")
        if span:  # 先判断有没有找到，防止报错
            date = span.get_text(strip=True)
        print(date)

        strings = list(li.stripped_strings)
        # strings 大概长这样：['2026-10-21', '【教学运行】', '关于做好转专业工作的通知']
        print(strings[1])  # 第二个就是通知人
        person = clean_text(strings[1]).strip("【】")#去掉无用符号
        
        if a:
            title = a.get_text(strip=True)
            href = a.get("href")
            # href 是属性，不是文本,属性被解析后相当于字典，直接进行字典方式的取值
            print(title)
            print(href)
        detail_url = "https://jwch.fzu.edu.cn/" +href
        detail_r = requests.get(url = detail_url,headers = header)
        detail_r.encoding = "utf-8"
        detail_html = detail_r.text
        detail_soup = BeautifulSoup(detail_html,"html.parser")
        content = detail_soup.select_one("div.v_news_content")
        if content:
            raw = content.get_text(strip=True)   
            content_text = clean_text(raw)
            print(content_text[:100])#只看前100字
        else:
            print("没找到正文")
        writer.writerow([date, person, title, detail_url, content_text])
        total += 1
        
    #================翻页=================
    for param in range(216,179,-1):
        url = f"https://jwch.fzu.edu.cn/jxtz/{param}.htm"
        header = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36 Edg/157.0.0.0"}
        r = requests.get(url = url,headers = header)
        r.encoding = "utf-8"
        html = r.text
        soup = BeautifulSoup(html,"html.parser")
        lis = soup.select("ul.list-gl li")
        for li in lis:
            span = li.find("span",class_="doclist_time")
            a = li.find("a")
            if span:  
                date = span.get_text(strip=True)
            print(date)
            strings = list(li.stripped_strings)
            print(strings[1])  
            person = clean_text(strings[1]).strip("【】")
            
            if a:
                title = a.get_text(strip=True)
                href = a.get("href")
                print(title)
                print(href)
            detail_url = "https://jwch.fzu.edu.cn/" +href
            detail_r = requests.get(url = detail_url,headers = header)
            detail_r.encoding = "utf-8"
            detail_html = detail_r.text
            detail_soup = BeautifulSoup(detail_html,"html.parser")
            content = detail_soup.select_one("div.v_news_content")
            if content:
                raw = content.get_text(strip=True)
                content_text = clean_text(raw)
                print(content_text[:100])   
            else:
                print("没找到正文")
            writer.writerow([date, person, title, detail_url, content_text])
            total+=1
    print(f"一共找到{total}条通知，爬取结束")




