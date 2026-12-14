class Character:
    def __init__(self, name, personality, affection=0):
        self.name = name
        self.personality = personality
        self.affection = affection
    
    def talk(self, line):
        print(f"{self.name}：{line}")
    
    def increase_affection(self, amount=1):
        self.affection += amount
        print(f"❤ 好感度 +{amount}，当前：{self.affection}")


def main():
    # 创建角色
    heroine = Character("雪乃", "傲娇")
    
    # 用字典存储剧情
    story = {
        "start": [
            "（清晨，你走在校园的小路上。）",
            "雪乃：早上好……别误会，我只是刚好路过。",
        ],
        "choice_1": {
            "A": "夸她今天很可爱",
            "B": "默默点头打招呼",
        },
        "reaction_A": [
            "雪乃：！？……笨、笨蛋！谁要你夸了！",
            "（她脸红了，但嘴角微微上扬。）",
        ],
        "reaction_B": [
            "雪乃：……嗯。",
            "（她看起来有点失落？）",
        ],
    }
    
    # 播放开场
    for line in story["start"]:
        print(line)
        input("按回车继续...")
    
    # 显示选项
    print("\n你的选择：")
    for key, text in story["choice_1"].items():
        print(f"{key}. {text}")
    
    choice = input("请输入A或B：").upper()
    
    # 根据选择触发不同反应
    if choice == "A":
        for line in story["reaction_A"]:
            print(line)
            input("按回车继续...")
        heroine.increase_affection(10)
    else:
        for line in story["reaction_B"]:
            print(line)
            input("按回车继续...")
        heroine.increase_affection(2)
    
    print(f"\n游戏结束。当前与{heroine.name}的好感度：{heroine.affection}")


if __name__ == "__main__":
    main()

