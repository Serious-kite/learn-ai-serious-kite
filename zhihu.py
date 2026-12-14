from DrissionPage import ChromiumPage, ChromiumOptions
import json
import time
import csv
import random


class Spider(object):
    def __init__(self):
        self.page = ChromiumPage(9222)
        self.answer_page = ChromiumPage(9222)

        #全局变量
        self.data = []#这里要列表里面塞字典了
        self.questions = []
        self.detail_urls = []
        self.question_item = {}

    def open_zhihu(self):
        # 直接进物理学话题
        self.page.get("https://www.zhihu.com/topic/19556950/hot")
        print("标题:", self.page.title)
        print("浏览器已打开，手动登录")
        print("登录成功后，回终端按回车")
        input()

        cookies = self.page.cookies()
        with open("zhihu_cookies.json","w",encoding="utf-8")as f:
            json.dump(cookies,f,ensure_ascii=False,indent = 2)
        print(f"存好了，共{len(cookies)}条")

    def open_login(self):
        with open("zhihu_cookies.json","r",encoding="utf-8")as f:
            cookies = json.load(f)
            
        #复用cookie
        self.page.get("https://www.zhihu.com")
        self.page.set.cookies(cookies)
        self.page.get("https://www.zhihu.com/topic/19556950/hot")
        
        print("标题：",self.page.title)

    def get_question(self):
        
        scroll_count = 0
        while len(self.questions) < 20 and scroll_count < 10:
            items = self.page.eles("css:h2.ContentItem-title a")
            for item in items:
                if len(self.questions) >= 20:
                    break
                title = item.text.strip()
                href = item.attr("href")
                if title not in self.questions and href not in self.detail_urls:
                    self.questions.append(title)
                    self.detail_urls.append(href)
                self.question_item = {
                                    "questions":title,
                                    "url":href,
                                    "answer":[]
                                }
                self.data.append(self.question_item)
            self.page.scroll(1200)
            self.page.wait(1.5)
            scroll_count += 1
            print(f"第{scroll_count + 1}次滚动，当前{len(self.questions)}条")
        print(f"共抓到 {len(self.questions)} 条")
        time.sleep(2)
        

    def get_answers(self):
        # 字符串切片parts = ['https:', '', 'www.zhihu.com', 'question', '64477778', 'answer', '678946999'
        count = 0
        for detail_url in self.detail_urls:
            self.answer_page.get(detail_url)
            time.sleep(random.uniform(3, 6))
            input("点击好按钮后请按回车键继续")
            time.sleep(random.uniform(1.5, 3))
            max_scroll = 10
            scroll_count = 0
            no_new_count = 0

            while len(self.data[count]["answer"]) < 10 and scroll_count < max_scroll:
                # 1. 每次重新取元素（DOM刷新后必须重新eles）
                ans_elems = self.answer_page.eles(
                    'css:div.CommentContent.css-va72p6')
                new_this_round = 0  # 本轮新增数
                
                for ans in ans_elems:
                    if len(self.data[count]["answer"]) >= 10:
                        break
                    try:
                        txt = ans.text.strip()[:50]
                    except Exception:
                        continue  # 失效元素跳过
                                            
                    if txt and txt not in self.data[count]["answer"]:
                        self.data[count]["answer"].append(txt)
                        new_this_round += 1
                        
                
                print(f"第 {scroll_count+1} 次滚动，本轮新增 {new_this_round} 条")
                
                # 2. 够10条就停
                if len(self.data[count]["answer"]) >= 10:
                    break
                
                # 3. 本轮完全没新增，再多滚2次就放弃（避免无效死滚）
                if new_this_round == 0:
                    no_new_count += 1
                    if no_new_count >= 2:
                        print("连续两次无新增，停止滚动")
                        break
                else:
                    no_new_count = 0

            
                self.answer_page.scroll(2000)  # 滚多一点
                self.answer_page.wait(2)
                scroll_count += 1
            print(f"累计 {len(self.data[count]["answer"])} 条")
            print(f"第{count+1}话题已爬取")
            count += 1
            time.sleep(random.uniform(8, 15))
        with open("知乎话题.csv", "w", newline="", encoding="utf-8-sig") as f:
                        writer = csv.writer(f)
                        writer.writerow(["问题","链接","对应十个回答"])
                        for i in range(0,20):
                            writer.writerow([
                                self.data[i]["questions"],
                                self.data[i]["url"],
                                self.data[i]["answer"]
                            ])
        self.answer_page.quit()

if __name__ == '__main__':
    s = Spider()
    s.open_login()
    s.get_question()
    s.get_answers()
