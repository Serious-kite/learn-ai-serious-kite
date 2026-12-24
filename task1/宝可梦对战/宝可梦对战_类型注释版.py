import random
from typing import Any

# ================= 属性克制表 =================
# 格式：(攻击方属性, 防守方属性): 伤害倍数
TYPE_CHART: dict[tuple[str, str], float] = {
    ("草", "水"): 2.0, ("水", "火"): 2.0, ("火", "草"): 2.0,
    ("电", "水"): 2.0, ("水", "电"): 0.5, ("草", "电"): 0.5,
    ("火", "水"): 0.5, ("水", "草"): 0.5, ("草", "火"): 0.5,
    ("地", "火"): 2.0, ("地", "电"): 2.0, # 暴骨龙克制
    ("水", "地"): 2.0, ("草", "地"): 2.0,  # 暴骨龙被克制
    ("电","幽灵"):2.0#幽灵被电克制，无克制对象
}

# ================= 1. 宝可梦基类 =================
class Pokemon:
    def __init__(self, name: str, hp: int, atk: int, defense: int, type_name: str, dodge: float, moves: list[str]) -> None:
        self.name: str = name
        self.max_hp: int = hp
        self.hp: int = hp
        self.atk: int = atk
        self.defense: int = defense
        self.type: str = type_name
        self.dodge: float = dodge
        self.moves: list[str] = moves
        self.cursed_used: bool = False  # 新增：诅咒是否用过了
        self.status: str | None = None
        self.shield: bool = False  # 新增：护盾状态
        self.status_turns: int = 0  # 状态持续回合数

    def is_alive(self) -> bool:
        return self.hp > 0

    def take_damage(self, damage: int) -> None:
        # 闪避判定
        if random.random() < self.dodge:
            print(f"{self.name} 成功闪避了攻击！")
            return

        #护盾判定
        if self.shield:
            damage = int(damage * 0.5)
            self.shield = False
            print(f"{self.name} 的护盾抵挡了一半伤害！")
        
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0
        print(f"{self.name} 受到了 {damage} 点伤害！剩余 HP：{self.hp}")

    def attack_target(self, opponent: "Pokemon", move_name: str) -> None:
        print(f"{self.name} 使用了 {move_name}！")
        base_damage = self.atk
        
        # ================= 技能特殊效果 =================
        if move_name == "十万伏特":
            base_damage = int(self.atk * 1.4)
            if random.random() < 0.1: 
                opponent.status = "麻痹"
                opponent.status_turns = 2  # 麻痹持续2回合
        elif move_name == "电光一闪":
            if random.random() < 0.2:
                base_damage = int(self.atk * 2.0)
            else:
                base_damage = int(self.atk * 1.0) 
        elif move_name == "火花":
            base_damage = int(self.atk * 1.0)
            if random.random() < 0.1: 
                opponent.status = "烧伤"
                opponent.status_turns = 3  # 烧伤持续3回合
        elif move_name == "蓄能爆炎":
            base_damage = int(self.atk * 3.0)
            opponent.dodge += 0.2 # 敌方闪避增加
        elif move_name == "种子炸弹":
            base_damage = int(self.atk * 1.0)
            if random.random() < 0.15: 
                opponent.status = "中毒"
                opponent.status_turns = 3  # 中毒持续3回合
        elif move_name == "寄生种子":
            opponent.status = "寄生"
            print(f"{opponent.name} 被寄生种子缠住了！每回合损失生命值！")
            opponent.status_turns = 3  # 持续3回合
        elif move_name == "水枪":
            base_damage = int(self.atk * 1.4)
        elif move_name == "护盾":
            self.shield = True
            print(f"{self.name} 撑起了护盾，下次受到的伤害减半！")
            return
        elif move_name == "骨刺":
            base_damage = int(self.atk * 1.5)
            opponent.defense = max(0, opponent.defense - 5) # 破防
        elif move_name == "地震":
            base_damage = int(self.atk * 2.0)
        elif move_name == "诅咒":
            if self.cursed_used:
                print("诅咒已经用过了，什么也没发生！")
                return
            self.cursed_used = True
            dmg = int(opponent.max_hp * 0.3)
            opponent.hp -= dmg
            print(f"幽灵诅咒生效！{opponent.name} 直接损失了 {dmg} 点生命值！剩余 HP：{opponent.hp}")
        elif move_name == "暗影球":
            base_damage = int(self.atk * 1.3)

        # 属性克制计算
        multiplier = TYPE_CHART.get((self.type, opponent.type), 1.0)
        if multiplier == 2.0: print("效果拔群！")
        elif multiplier == 0.5: print("效果不太好...")
        
        final_damage = max(1, int(base_damage * multiplier - opponent.defense))
        opponent.take_damage(final_damage)

    def check_status(self) -> None:
    # 没有状态，或者回合数用完了，就直接返回
        if self.status is None or self.status_turns <= 0:
            return

        if self.status == "烧伤":
            dmg = 10
            self.hp = max(0, self.hp - dmg)
            print(f"{self.name} 因烧伤损失 {dmg} 点 HP！剩余 HP：{self.hp}")

        elif self.status == "中毒":
            dmg = max(1, int(self.hp * 0.1))  # 中毒每回合损失10%生命值，至少1点
            self.hp = max(0, self.hp - dmg)
            print(f"{self.name} 因中毒损失 {dmg} 点 HP！剩余 HP：{self.hp}")

        elif self.status == "麻痹":
            print(f"{self.name} 处于麻痹状态，身体僵住了！")

        elif self.status == "寄生":
            dmg = max(1, int(self.hp * 0.1))
            self.hp = max(0, self.hp - dmg)
            print(f"{self.name} 因寄生损失 {dmg} 点 HP！剩余 HP：{self.hp}")

    # 回合数减 1
        self.status_turns -= 1

    # 减到 0 就解除状态
        if self.status_turns <= 0:
            print(f"{self.name} 的{self.status}状态解除了！")
            self.status = None

# ================= 2. 属性类（继承基类，添加被动） =================
class ElectricPokemon(Pokemon):
    def attack_target(self, opponent: "Pokemon", move_name: str) -> None:
        super().attack_target(opponent, move_name)#使用super继承父类的属性和方法
        # 电系被动：闪避后反击（简化版直接触发）
        if opponent.dodge > 0 and random.random() < 0.2:
            print("电系被动触发！立即反击！")
            super().attack_target(opponent, random.choice(self.moves))

class FirePokemon(Pokemon):
    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self.fire_buff: int = 0
        
    def attack_target(self, opponent: "Pokemon", move_name: str) -> None:
        # 火系被动：每次攻击叠10%攻，最多4层
        if self.fire_buff < 4:
            self.atk += int(self.atk * 0.1)
            self.fire_buff += 1
            print("火系被动触发！攻击力提升！")
        super().attack_target(opponent, move_name)

class WaterPokemon(Pokemon):
    def take_damage(self, damage: int) -> None:
        # 水系被动：受伤害50%概率减伤30%
        if random.random() < 0.5:
            damage = int(damage * 0.7)
            print("水系被动触发！伤害减免30%！")
        super().take_damage(damage)

class GrassPokemon(Pokemon):
    def attack_target(self, opponent: "Pokemon", move_name: str) -> None:
        # 草系被动：每回合回血（简化：攻击时回血）
        heal = int(self.max_hp * 0.1)
        self.hp = min(self.max_hp, self.hp + heal)
        print(f"草系被动触发！恢复了 {heal} 点HP！")
        super().attack_target(opponent, move_name)

class GroundPokemon(Pokemon):
    pass # 地属性无特殊被动

class GhostPokemon(Pokemon):
    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self.dodge += 0.2 # 幽灵系初始闪避极高（阴间）

# ================= 3. 具体宝可梦类 =================
class Pikachu(ElectricPokemon):
    def __init__(self) -> None:
        super().__init__("皮卡丘", 80, 35, 5, "电", 0.3, ["十万伏特", "电光一闪"])

class Bulbasaur(GrassPokemon):
    def __init__(self) -> None:
        super().__init__("妙蛙种子", 100, 35, 10, "草", 0.1, ["种子炸弹", "寄生种子"])

class Squirtle(WaterPokemon):
    def __init__(self) -> None:
        super().__init__("杰尼龟", 80, 25, 20, "水", 0.2, ["水枪", "护盾"])

class Charmander(FirePokemon):
    def __init__(self) -> None:
        super().__init__("小火龙", 80, 35, 15, "火", 0.1, ["火花", "蓄能爆炎"])

class BoneDragon(GroundPokemon):
    def __init__(self) -> None:
        # 暴骨龙：高血高攻坦克
        super().__init__("暴骨龙", 120, 40, 15, "地", 0.05, ["骨刺", "地震"])

class Ghast(GhostPokemon):
    def __init__(self) -> None:
        # 鬼斯：阴间高速闪避，带百分比扣血
        super().__init__("鬼斯", 60, 25, 5, "幽灵", 0.3, ["诅咒", "暗影球"])

# ================= 4. 游戏主循环 =================
class Game:
    def __init__(self) -> None:
        self.player_team: list[Pokemon] = []
        self.enemy_team: list[Pokemon] = []
        self.p_idx: int = 0
        self.e_idx: int = 0

        self.factory: dict[str, type[Pokemon]] = {
            "1": Pikachu,
            "2": Bulbasaur,
            "3": Squirtle,
            "4": Charmander,
            "5": BoneDragon,
            "6": Ghast
        }

    def select_pokemon(self) -> None:
        print("请选择 3 只宝可梦：")
        print("1.皮卡丘  2.妙蛙种子  3.杰尼龟")
        print("4.小火龙  5.暴骨龙  6.鬼斯")

        # 玩家输入，例如输入：1 3 5
        choices: list[str] = input("请输入3个编号（用空格隔开）：").split()

        for c in choices:
            # 从字典里取出对应的类，然后加 () 创建这只宝可梦
            self.player_team.append(self.factory[c]())

        # 电脑随机选3只
        import random
        enemy_choices: list[str] = random.sample(list(self.factory.keys()), 3)

        for c in enemy_choices:
            self.enemy_team.append(self.factory[c]())

        print("你的队伍：", [p.name for p in self.player_team])
        print("敌方队伍：", [p.name for p in self.enemy_team])  

    def battle_loop(self) -> None:
        turn: int = 0

        # 只要两边都还有宝可梦，就继续打
        while self.p_idx < 3 and self.e_idx < 3:
            turn += 1
            print(f"\n===== 第 {turn} 回合 =====")

            # 当前出场的宝可梦
            p_poke: Pokemon = self.player_team[self.p_idx]
            e_poke: Pokemon = self.enemy_team[self.e_idx]

            # 回合开始：先结算双方的持续状态
            p_poke.check_status()
            e_poke.check_status()

            # 如果被状态伤害打死了，要处理换人
            if not p_poke.is_alive():
                print(f"{p_poke.name} 被状态伤害击倒了！")
                self.p_idx += 1
                continue

            if not e_poke.is_alive():
                print(f"{e_poke.name} 被状态伤害击倒了！")
                self.e_idx += 1
                continue

            print(f"你的宝可梦：{p_poke.name}  HP {p_poke.hp}/{p_poke.max_hp}")
            print(f"敌方宝可梦：{e_poke.name}  HP {e_poke.hp}/{e_poke.max_hp}")

            # 玩家回合 
            print("你的技能：")
            for i, move in enumerate(p_poke.moves):
                print(f"{i + 1}. {move}")

            # 选择技能，如果选到已经用过的“诅咒”，就重新选
            while True:
                move_idx: int = int(input("请选择技能编号：")) - 1
                move_name: str = p_poke.moves[move_idx]

                if move_name == "诅咒" and p_poke.cursed_used:
                    print("诅咒已经使用过了，请换一个技能！")
                    continue

                break

            p_poke.attack_target(e_poke, move_name)

            # 如果对面死了，换下一只敌方宝可梦
            if not e_poke.is_alive():
                print(f"{e_poke.name} 倒下了！")
                self.e_idx += 1
                continue

            # 敌方回合 
            # 电脑自动选择技能：优先用第一个技能
            # 如果第一个是诅咒且已经用过，就用第二个技能
            e_move: str = random.choice(e_poke.moves)
            if e_move == "诅咒" and e_poke.cursed_used:
                e_move = e_poke.moves[1]

            e_poke.attack_target(p_poke, e_move)

            # 如果自己死了，换下一只玩家宝可梦
            if not p_poke.is_alive():
                print(f"{p_poke.name} 倒下了！")
                self.p_idx += 1

        # 对战结束
        if self.p_idx >= 3:
            print("你输了……")
        else:
            print("你赢了！")



game: Game = Game()
game.select_pokemon()
game.battle_loop()