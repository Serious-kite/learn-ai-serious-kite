from typing import Any
from story_hint import DIALOGUES, GIFT_LIST, GIFT_EFFECTS, ENDINGS

class Character:
    def __init__(self, name: str, role: str, affinity: int = 0) -> None:
        self.name: str = name
        self.role: str = role
        self.affinity: int = affinity

    def talk(self) -> None:
        print(f"你正在和{self.name}对话...")
        stage: str = self.get_stage()
        dialogue_list: list[dict[str, Any]] = DIALOGUES.get(self.name,{}).get(stage,[])
        for line in dialogue_list:
            print(f"{self.name}:",line["text"])
            print("\n你的选择是：")
            print("A: ",line["optionA"])
            print("\nB: ",line["optionB"])
            choice_talk: str = input("请输入选项：(A/B)")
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
    
    def get_stage(self) -> str:
        if self.affinity < 20:
            return "low"
        elif self.affinity < 50:
            return "medium"
        elif self.affinity >= 50:
            return"high" 
    #我自建的判断好感度阶段的函数    

    def give_gift(self, gift: str) -> None:
        print(f"你送给 {self.name} 一份 {GIFT_LIST[gift]}。")
        gift_list: dict[str, Any] = GIFT_EFFECTS.get(gift,{}).get(self.name,{})
        print(gift_list["text"])
        input("请按回车键继续...")
        self.change_affinity(gift_list["affinity_change"])
        

        
        # TODO: 完成礼物好感度逻辑（送出不同礼物加不同的好感度）并调用 change_affinity（）函数 传入此次好感度变化的数值 value
        #pass

    def change_affinity(self, value: int) -> None:
        self.affinity += value
        print(f"{self.name} 的好感度变化 {value} -> 当前好感度：{self.affinity}")

    def check_ending(self) -> bool:
        if self.affinity >= 100:
            print(f"恭喜！你和 {self.name} 的故事进入了结局线！")
            print(f"========== {self.name} · True End ==========")
            ending_lines: list[str] = ENDINGS.get(self.name, ["【未知结局】"])
            for line in ending_lines:
                input("（按回车键继续...）")
                print(line)
                print()
            print("========== 游戏完结 ==========")
            return True
        return False
