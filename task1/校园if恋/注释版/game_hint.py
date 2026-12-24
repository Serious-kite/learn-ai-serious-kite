import sys
from manage_hint import Character

class Game:
    def __init__(self) -> None:
        self.characters: dict[str, Character] = {
            "雪野绫": Character("雪野绫", "社团里的艺术少女"),
            "星野喵": Character("星野喵", "课堂上的元气同学"),
            "浅羽织": Character("浅羽织", "咖啡店的温柔姐姐"),
            "None": Character("None", "无")
        }
        self.current_target: Character = self.characters["None"]

    def start(self) -> None:
        print("========== 游戏开始：校园 if·恋 ==========")
        print("你是一名刚刚踏入大学校园的新生。")
        print("在开学典礼上，拿下压倒性成绩第一的你被选为新生代表发言。")
        print("在全场上千人的注视下，你气质非凡，发言流畅，很快成为焦点人物。")
        print("消息迅速传开，关于‘神秘新生代表’的讨论充斥着整个校园。")
        print("于是，在这个新的舞台上，你与三位不同的女生产生了交集……")

        # 依次进入三个场景 如果三个都不选....
        if not self.scene_senpai():  # 学姐场景
            if not self.scene_xiaobai():  # 小白场景
                if not self.scene_jiejie():  # 姐姐场景
                    print("\n啥，眼前三妹子都不要？？死现充别玩 galgame")

    def scene_senpai(self) -> bool:
        print("\n【场景一：雪野绫：怀艺术追求的社团学姐】")
        print("你路过社团活动室，学姐正拿着画板注意到你。")
        print("学姐：『这位新生？要不要来试试？』")

        choice: str = input("1. 主动表现兴趣，拿起一只笔作画\n2. 表示抱歉，没兴趣，转身离开\n请选择：")
        if choice == "1":
            print("\n你随手挑起一只笔，在纸上几笔勾勒出惊艳的图案，引得周围阵阵惊呼。")
            input("请按回车键继续...")
            print("学姐目光一震，眼神变得格外认真。")
            print("她走过来，介绍她叫雪野绫，可以称呼她为绫学姐，并邀请你加入社团，你答应了，你进入【雪野绫线】!")
            self.current_target = self.characters["雪野绫"]
            self.story_loop()
            return True
        else:
            input("请按回车键继续...")
            print("在纵目睽睽下，你扬长而去。")
            return False

    def scene_xiaobai(self) -> bool:
        print("\n【场景二：星野喵：图书馆常驻的白毛少女】")
        print("你走进图书馆，发现一个矮矮的白发女孩正在奋笔疾书，却被一道算法题难住了。")
        print("小白：『呜呜……这题到底该怎么写呀？』")
        print("凑近一看，发现是同级的星野喵同学，题目正是她那常常抱在手里的厚厚python入门书里面的")

        choice: str = input("1. 主动帮她解题\n2. 视而不见，转身离开\n请选择：")
        if choice ==  "1":
            input("请按回车键继续...")
            print("女孩眼睛发亮，如同小猫一般炯炯有神，赞叹你的编程技巧")
            print("她发现你正是那位新生代表，非常高兴，想要你教她编程知识，你勉为其难地答应了，你进入【星野喵线】！")
            self.current_target = self.characters["星野喵"]
            self.story_loop()
            return True
        else:
            input("请按回车键继续...")
            print("你转身离去的同时，她也发现了你，不过只是挠了挠头，接着低头继续写着她的编程题目")
            return False
        # TODO 两种选择 如果选择了 1 则进入该位角色的故事线 并返回 True 如果选择了 2 则进入下一位角色的选择 并且返回 False
        #注意 除了判断外 你可以同时输出角色的反应 
        #比如在上一位角色的判断中 选择了 1 时 输出了 print("\n你随手挑起一只笔，在纸上几笔勾勒出惊艳的图案，引得周围阵阵惊呼。")
        #写法可以借鉴学姐线

    def scene_jiejie(self) -> bool:
        print("\n【场景三：浅羽织：校外咖啡店常客的知性姐姐")
        print("你偶然在校外的咖啡店敲代码，一位看起来成熟知性的姐姐似乎对你感兴趣，缓缓朝你走了过来...")
        print("姐姐：『你的代码思路很有趣呢，能给我讲讲你的实现方法吗？』")

        choice: str = input("1. 缓缓低眉，毫不在意的开始解释\n2. 头也不抬，保持敲代码的状态\n请选择：")
        if choice == "1":
            input("请按回车键继续...")
            print("尽管你的样子轻松写意，但是回答的过程中条理清晰，她的眼神中闪过一丝欣赏")
            print("姐姐轻笑：“没想到你小小年纪竟然在代码的海洋中有这么深的阅历。要不下次一起来喝咖啡吧！")
            print("你欣然接受了她的邀请，你进入【浅羽织线】！")
            self.current_target = self.characters["浅羽织"]
            self.story_loop()
            return True 
        else:
            input("请按回车键继续...")
            print("你沉浸在自己的世界里，她微微点头，优雅地退回了角落的位置。")
            return False
        # TODO 两种选择 如果选择了 1 则进入该位角色的故事线 并返回 True 如果选择了 2 则进入下一位角色的选择 并且返回 False
        #要求同上
        
    def story_loop(self) -> None:
        """角色线主循环"""
        while True:
            print("\n你要做什么？")
            print("1. 和她聊天")
            print("2. 送她礼物")
            print("3. 查看好感度")
            print("4. 离开（退出游戏）")

            choice: str = input("请输入选项：")

            # TODO 完成输入不同选项时 进行的操作 

            #输入 1---关于聊天的内容可以自己构思 也可以从剧本中截取
            if choice == "1":
                self.current_target.talk()
                
            #输入 2----
            elif choice == "2":
                print("有六种礼物，请选择（一个最好选择一次）： 1鲜花 2编程笔记 3奶茶 4奇怪的石头 5精致的钢笔 6可爱玩偶 7夜宵外卖")
                gift_choice: str = input("请输入礼物对应数字：")
                if gift_choice not in ["1","2","3","4","5","6","7"]:
                    print("请按要求输入")
                else:
                    self.current_target.give_gift(gift_choice)


            #输入 3----
            elif choice == "3":
                print(f"{self.current_target.name}当前的好感度是：{self.current_target.affinity}")




            elif choice == "4":
                print("你选择离开，游戏结束。")
                sys.exit(0)

            else:
                print("无效输入，请重新选择。")

            if self.current_target == self.characters["None"] or self.current_target.check_ending():
                break

if __name__ == "__main__": 
    game: Game = Game()
    game.start()
