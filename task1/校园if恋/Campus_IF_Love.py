import sys

class Character:
    def __init__(self, name, role, affinity=0):
        self.name = name
        self.role = role
        self.affinity = affinity

    def talk(self):
        print(f"你正在和{self.name}对话...")
        stage = self.get_stage()
        dialogue_list = DIALOGUES.get(self.name,{}).get(stage,[])
        for line in dialogue_list:
            print(f"{self.name}:",line["text"])
            print("\n你的选择是：")
            print("A: ",line["optionA"])
            print("\nB: ",line["optionB"])
            choice_talk = input("请输入选项：(A/B)")
            if choice_talk == "A":
                print("你: ",line["optionA"])
                input("按回车继续...")
                print(f"{self.name}:",line["replyA"])
                input("按回车继续...")
                self.change_affinity(line["affinityA"])        
            elif choice_talk =="B":
                print("你",line["optionB"])
                input("按回车继续...")
                print(f"{self.name}",line["replyB"])
                input("按回车继续...")
                self.change_affinity(line["affinityB"])
        # TODO: 补充具体对话，对话内容可以从剧本里面截取 根据主人公的不同，使用不同的对话（你也可以根据好感度的不同/对话次数的不同 改变对话和选项）
    
    def get_stage(self):
        if self.affinity < 20:
            return "low"
        elif self.affinity < 50:
            return "medium"
        elif self.affinity >= 50:
            return"high" 
    #我自建的判断好感度阶段的函数    

    def give_gift(self, gift):
        print(f"你送给 {self.name} 一份 {GIFT_LIST[gift]}。")
        gift_list = GIFT_EFFECTS.get(gift,{}).get(self.name,{})
        print(gift_list["text"])
        input("请按回车键继续...")
        self.change_affinity(gift_list["affinity_change"])
        

        
        # TODO: 完成礼物好感度逻辑（送出不同礼物加不同的好感度）并调用 change_affinity（）函数 传入此次好感度变化的数值 value
        #pass

    def change_affinity(self, value):
        self.affinity += value
        print(f"{self.name} 的好感度变化 {value} -> 当前好感度：{self.affinity}")

    def check_ending(self):
        if self.affinity >= 100:
            print(f"恭喜！你和 {self.name} 的故事进入了结局线！")
            print(f"========== {self.name} · True End ==========")
            ending_lines = ENDINGS.get(self.name, ["【未知结局】"])
            for line in ending_lines:
                input("（按回车键继续...）")
                print(line)
                print()
            print("========== 游戏完结 ==========")
            return True
        return False
        


class Game:
    def __init__(self):
        self.characters = {
            "雪野绫": Character("雪野绫", "社团里的艺术少女"),
            "星野喵": Character("星野喵", "课堂上的元气同学"),
            "浅羽织": Character("浅羽织", "咖啡店的温柔姐姐"),
            "None": Character("None", "无")
        }
        self.current_target = self.characters["None"]

    def start(self):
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

    def scene_senpai(self):
        print("\n【场景一：雪野绫：怀艺术追求的社团学姐】")
        print("你路过社团活动室，学姐正拿着画板注意到你。")
        print("学姐：『这位新生？要不要来试试？』")

        choice = input("1. 主动表现兴趣，拿起一只笔作画\n2. 表示抱歉，没兴趣，转身离开\n请选择：")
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

    def scene_xiaobai(self):
        print("\n【场景二：星野喵：图书馆常驻的白毛少女】")
        print("你走进图书馆，发现一个矮矮的白发女孩正在奋笔疾书，却被一道算法题难住了。")
        print("小白：『呜呜……这题到底该怎么写呀？』")
        print("凑近一看，发现是同级的星野喵同学，题目正是她那常常抱在手里的厚厚python入门书里面的")

        choice = input("1. 主动帮她解题\n2. 视而不见，转身离开\n请选择：")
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

    def scene_jiejie(self):
        print("\n【场景三：浅羽织：校外咖啡店常客的知性姐姐")
        print("你偶然在校外的咖啡店敲代码，一位看起来成熟知性的姐姐似乎对你感兴趣，缓缓朝你走了过来...")
        print("姐姐：『你的代码思路很有趣呢，能给我讲讲你的实现方法吗？』")

        choice = input("1. 缓缓低眉，毫不在意的开始解释\n2. 头也不抬，保持敲代码的状态\n请选择：")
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
        
    def story_loop(self):
        """角色线主循环"""
        while True:
            print("\n你要做什么？")
            print("1. 和她聊天")
            print("2. 送她礼物")
            print("3. 查看好感度")
            print("4. 离开（退出游戏）")

            choice = input("请输入选项：")

            # TODO 完成输入不同选项时 进行的操作 

            #输入 1---关于聊天的内容可以自己构思 也可以从剧本中截取
            if choice == "1":
                self.current_target.talk()
                
            #输入 2----
            elif choice == "2":
                print("有六种礼物，请选择（一个最好选择一次）： 1鲜花 2编程笔记 3奶茶 4奇怪的石头 5精致的钢笔 6可爱玩偶 7夜宵外卖")
                gift_choice = input("请输入礼物对应数字：")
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
            





DIALOGUES = {
    "雪野绫": {"low":[
        {"text": "你是新来的吧？画画过吗？", 
        "optionA": "其实我更擅长写代码，但我愿意试试画画。", "optionB": "画画？那种小孩子的东西我可没兴趣。",
         "replyA": "哼，还算诚实。既然愿意试，那下次画给我看看。","replyB": "哦？看来你很难沟通啊。",
          "affinityA": 10,"affinityB": -5},
        {"text": "这幅画……构图还算不错，你是随便画的吗？",
        "optionA": "嗯，我是随手画的，没想到能得到你的认可。", "optionB": "不，我可是很认真的！因为你在看嘛。",
        "replyA": "勉强算你有天赋吧。","replyB": "油嘴滑舌……不过，谢谢。","affinityA": 5,"affinityB": 15}],
        "medium":[
        {"text": "加入社团后，不能三天打鱼两天晒网。",
        "optionA": "放心吧，我会认真对待。", "optionB": "社团只是玩玩而已吧？不要太严肃了。",
         "replyA": "很好，期待你的表现。","replyB": "真是散漫的家伙。",
        "affinityA": 10,"affinityB": -5}],
        "high":[
        {"text": "我平时比较严格，你会不会觉得我很不好相处？",
        "optionA": "严格才好啊，我喜欢有目标的人。", "optionB": "嗯……确实有点难相处。",
        "replyA": "（别过头）.....你、你还挺特别的。","replyB": "哼，那你自己看着办吧。",
        "affinityA": 20,"affinityB": -5},
        {"text": "今天的社团活动结束了，你要不要和我一起收拾？", 
        "optionA": "当然可以，我来帮你。", "optionB": "算了吧，我还有事要做。",
         "replyA": "（小声）.....谢谢你，陪我一会也好。","replyB": ".....无所谓，我自己来。",
        "affinityA": 25,"affinityB": -10}]},
    "星野喵": {"low": [
        {"text": "Python 里的 for 循环，我总是写不对……",
        "optionA": "来，我教你一个小技巧！", "optionB": "这种简单的东西，你都不会？",
         "replyA": "真的吗？你真好！","replyB": "呜.....你欺负我！",
        "affinityA": 5,"affinityB": -10},
        {"text": "写代码的时候，我总喜欢喝奶茶……你呢？",
        "optionA": "我也是！来，下次我请你一杯。", "optionB": "我只喝水，健康第一。",
        "replyA": "耶！约定好了哦！","replyB": "哼，老古板.....",
        "affinityA": 15,"affinityB": -5}],
        "medium":[
        {"text": "你看我借了好多书，会不会显得很傻？",
        "optionA": "不会啊，这说明你很爱学习，很可爱。", "optionB": "嗯……的确有点太贪心了。",
         "replyA": "（脸红）哪、哪有可爱啊！",
        "replyB": "我、我只是想多学点.....",
        "affinityA": 10,"affinityB": -5}],
        "high":[
        {"text": "你会不会觉得我太依赖你了？", 
        "optionA": "依赖我也没关系，我喜欢这种感觉。", "optionB": "嗯……是有点吧。",
        "replyA": "（凑近）那.....我以后天天找你！","replyB": "哦.....那我克制一下。",
        "affinityA": 25,"affinityB": -5},
        {"text": "要不要一起留在图书馆自习？我想有人陪。", 
        "optionA": "好啊，我正好也要复习。", "optionB": "算了，我还是回宿舍打游戏吧。",
         "replyA": "太棒了，今晚.....就和你一起了。","replyB": "哼，没情调！",
        "affinityA": 20,"affinityB": -10}]},
    
    "浅羽织": {"low":[
        {"text": "你也喜欢在咖啡店看书吗？", 
        "optionA": "是啊，这里很安静，很适合思考。", "optionB": "其实我只是随便找个地方坐。",
        "replyA": "嗯，看来我们品味差不多。","replyB": "这样啊.....",
        "affinityA": 5,"affinityB": 0},
        {"text": "研究生的生活，其实没有你想象的那么光鲜。", 
        "optionA": "我能理解，压力一定很大吧。", "optionB": "那我还是不要考研了。",
         "replyA": "谢谢你的体谅。","replyB": ".....随便你。",
        "affinityA": 15,"affinityB": -5}],
        "medium":[
        {"text": "你觉得，什么样的人最值得依靠？", 
        "optionA": "稳重冷静的人。", "optionB": "长得好看的人。",
        "replyA": "（微微一笑）比如我吗？",
        "replyB": ".....你这人真有意思。",
        "affinityA": 15,"affinityB": 5}],
        "high":[
        {"text": "我常常一个人坐到很晚，你不会觉得孤单吗？",
        "optionA": "有时候孤单是种享受。", "optionB": "一个人太寂寞了，我受不了。",
         "replyA": "（注视着你）如果.....有你在，或许就不一样了。","replyB": "那.....以后偶尔陪我坐坐吧。",
        "affinityA": 20,"affinityB": 10},
        {"text": "如果有一天，我遇到困难，你会帮我吗？",
        "optionA": "当然会，你不用一个人扛着。", "optionB": "我大概帮不了你吧。",
         "replyA": "（轻声）.....交给你了。","replyB": ".....也是。",
        "affinityA": 30,"affinityB": -10}]}
        }
    


GIFT_LIST = {
    "1":"鲜花","2":"编程笔记","3":"奶茶","4":"奇怪的石头","5":"精致的钢笔","6":"可爱玩偶","7":"夜宵外卖"
}

GIFT_EFFECTS = {
    # 通用 / 默认 值
    "1":{
        "雪野绫":{ "text":"（瞥了一眼）还行吧，勉强能当个静物写生素材。","affinity_change":10},
        "星野喵":{"text":"哇！花花！谢谢！不过我可能会把它插在代码显示器旁边！","affinity_change":10},
        "浅羽织":{"text":"（微微一笑）很漂亮，谢谢你，让我休息一下眼睛。","affinity_change":15}
        },
    "2": {
        "雪野绫": {"text": "（翻开看了一眼）完全看不懂，谢了。", "affinity_change": 5},
        "星野喵": {"text": "啊啊啊！这正是我卡住的地方！你太神了！", "affinity_change": 15},
        "浅羽织": {"text": "（惊讶地接过）很实用的笔记，谢谢你费心了。", "affinity_change": 15}
        },
    "3": {
        "雪野绫": {"text": "（喝了一口）甜度刚好，不错。", "affinity_change": 20},
        "星野喵": {"text": "干杯！写代码配奶茶绝配！", "affinity_change": 20},
        "浅羽织": {"text": "（接过奶茶）正好有点疲惫，谢谢你。", "affinity_change": 20}
        },
    "4": {
        "雪野绫": {"text": "（看到礼物后眉头微皱，有些无语）这算什么啊……", "affinity_change": -10},
        "星野喵": {"text": "（看到礼物后眉头微皱，有些无语）这算什么啊……", "affinity_change": -10},
        "浅羽织": {"text": "（看到礼物后眉头微皱，有些无语）这算什么啊……", "affinity_change": -10},
        },
    "5": {
        "雪野绫": {"text": "（眼睛一亮，轻轻抚摸）很有品味嘛，我喜欢。", "affinity_change": 20},
        "星野喵": {"text": "哦？这支笔好看！不过我平时都用键盘啦。", "affinity_change": 10},
        "浅羽织": {"text": "（认真端详）很适合写论文，谢谢。", "affinity_change": 20}
    },
    "6": {
        "雪野绫": {"text": "（抱在怀里看了一眼）……还挺可爱。", "affinity_change": 10},
        "星野喵": {"text": "呜哇！好可爱！我要把它放在电脑旁边当护身符！", "affinity_change": 20},
        "浅羽织": {"text": "（轻笑）谢谢，放在桌上看着心情会好些。", "affinity_change": 10}
    },
    "7": {
        "雪野绫": {"text": "（无所谓地吃着）随便吧，填饱肚子就行。", "affinity_change": 0},
        "星野喵": {"text": "深夜暴击！不过正好饿了，开吃！", "affinity_change": 5},
        "浅羽织": {"text": "（揉了揉眉心）……我现在实在没精力吃东西，抱歉。", "affinity_change": -5}
    }
}

ENDINGS = {
    "雪野绫": [
        "毕业季的春天，美术室里只剩下你和雪野绫。",
        "夕阳斜斜地落在画架上，她正收拾好最后一支画笔。",
        "雪野绫：喂，过来看看这幅画。",
        "你走到她身边，画上是傍晚的天空，还有两个人的影子。",
        "雪野绫：（低着头）我画了很久……想把一些说不出口的话放在里面。",
        "你：是说给我听的吗？",
        "她沉默片刻，忽然抬起眼睛，认真地盯着你：",
        "雪野绫：如果我说……后半幅画，想要你陪我一起画下去，你会怎么回答？",
        "那一瞬间，你能听见自己的心跳声。",
        "你：（握住她拿画笔的手）那就画一辈子吧。",
        "她怔了怔，随后慢慢笑起来，像春阳融化最后一层薄冰。",
        "雪野绫：……说话算数。",
        "窗外樱花纷飞，两个人站在同一幅未完的画前，手没有再松开。",
        "【True End —— 共同的画笔】"
    ],
    "星野喵": [
        "毕业设计提交后的那个傍晚，星野喵拉着你跑到学校的天台。",
        "天边是橙紫色的晚霞，她把奶茶杯举得高高的，一脸得意：",
        "星野喵：我做到了！那个人人都说我写不好的程序！",
        "你：恭喜你，我一直相信你。",
        "她忽然安静下来，微微踮起脚尖，认真地看着你：",
        "星野喵：你知道我最想感谢的人是谁吗？",
        "你：是谁啊？",
        "星野喵：是你。最笨、最啰嗦、最不会用语言表达……却从来没有放弃过我的人。",
        "她的声音越来越小，脸却越来越红：",
        "星野喵：如果……我说以后想和你一起写代码，一起喝奶茶，一起笨拙地长大……你会答应吗？",
        "风把她的发梢吹乱，你伸手替她理了一下，笑着说：",
        "你：早就在等你这句了。",
        "她先是一愣，然后笑得比晚霞还要灿烂，用力抱住了你。",
        "星野喵：那你反悔也晚了！",
        "天台上，两个影子靠在一起，像写进代码里的最温暖的循环。",
        "【True End —— 代码与奶茶】"
    ],
    "浅羽织": [
        "咖啡店打烊前的最后一分钟，浅羽织关掉了音响。",
        "店里只剩下暖黄的灯光，还有面对面坐着的你们。",
        "浅羽织：（盯着杯底晃动的残液）其实……这段时间，我一直有个问题想问你。",
        "你：什么问题？",
        "她放下手中的咖啡杯，双手轻轻交握，像是鼓起很大的勇气：",
        "浅羽织：为什么你总是留到这么晚？只是为了喝一杯咖啡吗？",
        "你认真地看着她的眼睛：",
        "你：因为我希望在你觉得累的时候，能一直有人在你身边。",
        "她愣住了，眼睫轻轻颤抖，半晌才找回声音：",
        "浅羽织：那……你愿意以后每天都坐在这个位置上吗？不是作为客人，而是作为……",
        "她说着说着低下了头，声音越来越小，最后几乎消失在灯光里。",
        "你：作为什么？",
        "浅羽织：（耳尖通红）……作为能永远陪着我的人。",
        "你笑着把手轻轻盖在她的手背上：",
        "你：当然愿意。这个位置，没有人比我更想坐一辈子。",
        "她抬起眼，眼眶微红，却带着从未有过的温柔笑意。",
        "浅羽织：谢谢你，让我知道不用一个人撑着。",
        "窗外路灯亮起，倒映在两个人的影子里。",
        "【True End —— 安静的陪伴】"
    ]
}




if __name__ == "__main__": 
    game = Game()
    game.start()