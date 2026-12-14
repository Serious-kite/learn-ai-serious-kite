import requests
import csv
import re, html


def clean_text(s):
    if not s:
        return ""
    s = re.sub(r'[\r\n\t]+', ' ', s)
    s = html.unescape(s)          
    s = re.sub(r'&[a-zA-Z]+;', '', s)
    s = re.sub(r'[()（）\[\]【】<>《》]', '', s)
    s = re.sub(r'\s+', ' ', s)
    return s.strip()

def abstract(s):
    text = ""
    for i in s:
        if i is None:
            continue
        text = text + i["title"]
    return text

with open("summer.csv","w",newline="",encoding="utf-8-sig")as f:
    writer = csv.writer(f)
    writer.writerow(["项目编码","项目名","项目难度","项目热度","技术领域标签","项目简述","项目产出要求"])

    header = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Content-Type": "application/json",
        "Referer": "https://summer.ospp.ac.cn/org/projectlist"
    }
    url = "https://summer.ospp.ac.cn/api/getProList"

    for num in range(1,4):
        payload = {
            "pageNum": num,
            "pageSize": 50
        }

        r = requests.post(url, headers=header, json=payload)

        data = r.json()


        for pro in data["rows"]:
            
            param = pro["programCode"]
            detal_url = "https://summer.ospp.ac.cn/api/getProDetail"
            payload = {
            "programId": f"{param}",
            "type": "org"
            }
            detal_page = requests.post(detal_url,headers=header,json=payload)
            detail_data = detal_page.json()
            #======具体数据=======
            proid = param
            proname = pro["programName"]
            rate = pro["difficulty"]
            label = pro["techTag"]
            print(label)
            heat = detail_data["programHeat"]
            raw = detail_data["programDesc"]
            intro = clean_text(raw)
            lis = detail_data["outputRequirement"]
            output = abstract(lis)
            
            writer.writerow([proid,proname,rate,heat,label,intro,output])

