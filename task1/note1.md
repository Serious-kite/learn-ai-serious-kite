## 基础容器
- list列表
列表型容器我觉得是所有容器里面最为灵活和具有泛用性的，它很适合与字典结合做嵌套式数据结构，在galgame和宝可梦里面都有体现如下，甚至在后面的爬虫尤其是开源之夏和openmeto里面，我发现在复杂的对象存放的json中，列表的格式可以说非常明显且广泛
```python
TYPE_CHART = {
    ("草", "水"): 2.0, ("水", "火"): 2.0, ("火", "草"): 2.0,
    ("电", "水"): 2.0, ("水", "电"): 0.5, ("草", "电"): 0.5,
    ("火", "水"): 0.5, ("水", "草"): 0.5, ("草", "火"): 0.5,
    ("地", "火"): 2.0, ("地", "电"): 2.0, # 暴骨龙克制
    ("水", "地"): 2.0, ("草", "地"): 2.0,  # 暴骨龙被克制
    ("电","幽灵"):2.0#幽灵被电克制，无克制对象
}
```  
- 字典
目前我的应用中我觉得字典最重要的地方就是他以键值对存储数据的特点，这点在需要以条件进行数据分类的场景中很实用，典型的就是galgame，当然宝可梦也有很多
``` python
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
    ...
}
```
在后面的爬虫学习中大部分的数据的爬取存储和分类都很复杂，基本都是列表和字典的互相嵌套来完成
## 函数
函数：Lambda 匿名函数、Decorator 装饰器  
说句实话，我对这两个没有概念，也从来没有主动用过，现在只能靠ai科普了  
- Lambda  
我在后面的教务处通知分析ai有告诉我这个写法  
`df["通知人"].value_counts(normalize=True).map(lambda x: f"{x:.2%}")`  
没有名字的小函数  
`lambda 参数1, 参数2: 表达式`  
基本等价  
``` python
def square(x):
    return x * x

square = lambda x: x * x
```
它只能写一个表达式，表达式的结果会自动 return
不能写 if 语句块、循环、多行逻辑；但可以写条件表达式  
写到这感受得出他好像是一种简便写法  
- Decorator 装饰器  
装饰器本质上是一个接收函数、返回新函数的函数，让它在原函数执行前后执行一些额外操作，同时不用改动原函数内部代码。  
``` python
def say(func):
    def wrapper(*args, **kwargs):
        print("开始执行")
        result = func(*args, **kwargs)
        print("执行结束")
        return result
    return wrapper


@say
def add(a, b):
    return a + b
```
后面等价于`add = say(a,b)`  
装饰器是需要统一给多个函数加相同的前后操作（计时、日志、权限、缓存、路由）时用装饰器  
这两个自己实在没有体会，只能靠ai大人临时科普了  
## 面向对象：Class（类）与 Magic Methods（魔法方法），以及 OOP（面向对象编程）的思想  
面向对象class和oop的思想，做完整个task1我感觉就是循序渐进的学习这个，这里可以系统回顾一下
### OOP的核心思想  
- 封装 把数据和操作数据的方法放在一起，通过方法修改状态   	
比如宝可梦中hp、status、shield 存在对象内部，通过 take_damage()、check_status() 修改  
- 抽象	对外只暴露必要接口，隐藏内部实现	比如Game 只需调用 p_poke.attack_target(...)，不用关心它具体是皮卡丘还是小火龙  
- 继承  子类复用父类，再增加或覆盖自己的东西	Pokemon → ElectricPokemon → Pikachu  
- 	同一个方法调用，在不同类的对象上有不同表现	都调用 attack_target，皮卡丘、小火龙、妙蛙种子各走各的被动  
### class
類的普遍理解是把他當作模板或圖紙，定义这类对象有什么属性和对应的方法，属性就在初始化__init__中显示。self 指向当前这个对象；比如`p.is_alive()`等价于`Pokemon.is_alive(p)`。
`self.name`、`self.hp` 是实例属性，每个对象各有一份。
只有每个对象都相同的初始状态（例如 status = None、shield = False）可以不作为参数，在 __init__ 里直接设置默认值。

还有继承super，以宝可梦为例，Pikachu 是 ElectricPokemon 的一种，ElectricPokemon 又是 Pokemon 的一种，这种“是一种”的关系适合用继承。  
而子类定义同名方法在调用时优先使用子类的版本
### Magic Methods
魔法方法是名字前后各有两个下划线的方法，例如 __init__、__str__、__len__。
我不能直接调用，而是 Python 在遇到某个语法或操作时自动调用的，比如__init__在创建方法时自动调用，又或者  
```python
def __len__(self) -> int:
        return len(self.members)

```
会在使用len()时自动使用__len__,魔法方法意义是让自己的类与 Python 的语法体系联系起来。  
这里我也没有相关较多的体会，现在也只是处于了解的地步  
## re正则+列表推导式+生成器
这部分我在task1基本没体会，在爬虫的数据爬取倒是有过生成器，而在教务处通知正文的处理上用过正则，接下来只能放下教程和ai给的资料了，给自己科普和第一次系统了解
### re正则  
正则表达式用一套模式字符串描述文本规则，当你想“按某种规律查找、替换或拆分文本”时可以用它。  
|函数|作用|例子|  
| --- | --- | --- |
|`re.search(pattern, text)` |	从头到尾找第一个匹配 | 找文本里的日期 |  
|`re.match(pattern, text)`|	只从开头匹配 | 判断是否以某前缀开头 |  
|`re.findall(pattern, text)`| 找出所有匹配，返回列表 | 取出所有数字 |  
|`re.sub(pattern, repl, text)`| 替换所有匹配 | 把换行变空格 |  
|`re.split(pattern, text)` | 按模式切分	| 按逗号、空格拆分 |  
### 列表推导式  
用一行代码生成列表：
`[表达式 for 变量 in 可迭代对象 if 条件]`
宝可梦里我也使用过  
``` python
[p.name for p in self.player_team]     
[self.factory[c]() for c in choices]    
```
推导式适合一行能看清的情况，嵌套太深、逻辑太杂就改回普通 for 循环  
### Type Hint类型注释  
给参数、返回值、变量标上期望的类型，方便自己和编辑器阅读
``` python 
def add(a: int, b: int) -> int:
    return a + b

class Character:
    def __init__(self, name: str, role: str, affinity: int = 0) -> None:
        self.name: str = name
        self.role: str = role
        self.affinity: int = affinity

scores: list[int] = [90, 85, 78]
info: dict[str, int] = {"语文": 90}
```
这部分跟c语言的函数写法倒是有很好的类比，主要给 IDE、类型检查工具和读代码的人看  
### 生成器yield 
生成器是“按需一个个产出值”的对象，不一次性把所有结果放进内存。举个例子
```python
def count_up(n):
    for i in range(1, n + 1):
        yield i
```
或者`squares_gen = (x * x for x in range(5)) `  
() 这种叫生成器表达式，常直接传给 sum、max、any 等函数，不需要先建一个列表。
处理大文件、流式数据、逐页爬取时特别有用，边读边处理，不用把全部结果一次性装进列表。 
普通 def 里没有 yield 就是普通函数；一出现 yield，调用它就得到生成器，而不是直接拿到结果。  



