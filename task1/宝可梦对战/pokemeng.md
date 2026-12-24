# 宝可梦对战  
## 宝可梦对象的所有属性
name atk hp defense type_name dodge moves  
分别对应名字 攻击 生命 防御 属性 闪避 技能 
这里是每个宝可梦独特的属性，需要由子类传进来，适合做参数  
当然还有其他四个没做参数，这四个所有宝可梦一开始都一样，所以就不需要另外作为参数引进了

> 本程序用到的容器  
> - list：moves（技能列表）、player_team / enemy_team（队伍）
> - dict：TYPE_CHART（元组做 key）、MOVE_TABLE（技能名做 key）、factory（编号做 key）

## 基类，所有宝可梦共有的属性和流程
包括的函数方法
- 初始化__init__
- 是否存活is_alive
- 伤害作用take_damage  
>这里有个先闪避后护盾的判定顺序
- **主要对战逻辑attack_target**
> 流程  
> 技能效果->属性/技能倍率->防御减伤->调用伤害take_damage进行扣血 
- 状态buff的判定check_status 
## 属性类继承基类,具体宝可梦继承属性类
使用super()继承父类，并根据被动加入特殊的战斗逻辑  
这里有个写法当时新接触  
`def __init__(self, *args)`把传进来的多个位置参数打包成元组  
`super().__init__(*args)`把元组里的元素拆开传出去  
之后具体传入宝可梦的参数  
---
# 主要的战斗逻辑Game
- 初始化__init__，这里有个地方，factory的value已经全是对象了 
- 选择宝可梦
- 主要战斗逻辑
enumerate() 是 Python 内置函数，作用是遍历一个序列，同时得到“编号 + 元素”。这个我没学过，是ai大人写的，在此注释
p_poke.attack_target(e_poke, move_name)这里只写了两个实参。原因是：通过实例调用方法时，Python 会自动把实例本身作为第一个参数传给