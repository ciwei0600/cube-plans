"""
20 more plans for 3–4 and 20 more for 4–6 (shape-first, see plans.py for the rules).
Numbers 0–9 are generated from a 3×5 pixel font, one row per step, texts written from the row's positions.
"""
from cubes import C, row

CAM_FLAT = (-0.42, -1.5, 0.55)
CAM_3D = (-0.85, -1.3, 1.0)


def st(text, *cubes):
    out = []
    for c in cubes:
        out += c if isinstance(c, list) else [c]
    return {"text": text, "add": out}


def flat(**kw):
    kw.setdefault("cam", CAM_FLAT)
    return dict(**kw)


# ------------------------------------------------------------------ numbers 0–9 (3 wide, 5 high, top row first)
DIGITS = {
    "0": ["111", "101", "101", "101", "111"],
    "1": ["010", "110", "010", "010", "111"],
    "2": ["111", "001", "111", "100", "111"],
    "3": ["111", "001", "111", "001", "111"],
    "4": ["101", "101", "111", "001", "001"],
    "5": ["111", "100", "111", "001", "111"],
    "6": ["111", "100", "111", "101", "111"],
    "7": ["111", "001", "001", "001", "001"],
    "8": ["111", "101", "111", "101", "111"],
    "9": ["111", "101", "111", "001", "111"],
}
ZH = "零一二三四五六七八九"
DCOL = ["red", "orange", "yellow", "green", "blue", "purple", "pink", "red", "orange", "blue"]
WHERE = {"111": "一排三块", "100": "左边一块", "001": "右边一块", "010": "中间一块",
         "101": "左右各一块，中间空着", "110": "左边两块", "011": "右边两块"}


def digit_plan(d):
    rows = DIGITS[d][::-1]                       # bottom row first
    col = DCOL[int(d)]
    steps, below = [], set()
    for z, r in enumerate(rows):
        xs = [x for x in range(3) if r[x] == "1"]
        hang = [x for x in xs if x not in below]
        if z == 0:
            text = f"最下面：{WHERE[r]}。"
        else:
            text = f"上面：{WHERE[r]}。"
            if hang and len(xs) > 1:
                text = text[:-1] + "，" + ("悬空的那块吸在旁边。" if len(hang) == 1 else "悬空的吸在旁边。")
        if z == len(rows) - 1:
            text += f"数字 {d} 做好啦！"
        steps.append(st(text, *[C(x, 0, z, col) for x in xs]))
        below = set(xs)
    n = sum(r.count("1") for r in rows)
    return flat(id=f"c-num{d}", theme="numbers", name=f"数字 {d}", age="3-4", level=1 if n <= 9 else 2,
                minutes=4 if n <= 9 else 6,
                desc=f"用 {n} 块方块拼出一个大大的数字 {d}（{ZH[int(d)]}）。",
                tip="从下往上一排一排搭。搭好后和孩子一起念一念这个数字，数一数用了几块。",
                steps=steps)


MODELS = [digit_plan(d) for d in "0123456789"] + [
    # ================================================================ 3–4 岁
    flat(id="c-cactus", theme="nature", name="仙人掌", age="3-4", level=2, minutes=6,
         desc="高高的仙人掌，左边一只手臂低一点，右边一只手臂高一点，都朝上举着。",
         tip="手臂先吸一块在旁边，再往上放一块，就举起来了。",
         steps=[
             st("三块方块叠起来。", C(1, 0, 0, "green"), C(1, 0, 1, "green"), C(1, 0, 2, "green")),
             st("最上面再放一块，仙人掌长高了。", C(1, 0, 3, "green")),
             st("左边低处吸一块，再往上放一块，做左手臂。", C(0, 0, 1, "dgreen"), C(0, 0, 2, "dgreen")),
             st("右边高处吸一块，再往上放一块，做右手臂，仙人掌做好啦！", C(2, 0, 2, "dgreen"), C(2, 0, 3, "dgreen")),
         ]),

    flat(id="c-pine", theme="nature", name="松树", age="3-4", level=2, minutes=6,
         desc="下面一截短短的树干，上面是一层比一层窄的尖尖树冠。",
         tip="树冠从下往上：五块、三块、一块。",
         steps=[
             st("一块放在桌上，做树干。", C(2, 0, 0, "brown")),
             st("树干上面放一块，左右各吸一块。", C(2, 0, 1, "dgreen"), C(1, 0, 1, "dgreen"), C(3, 0, 1, "dgreen")),
             st("左右再各吸一块，最下面一层有五块了。", C(0, 0, 1, "dgreen"), C(4, 0, 1, "dgreen")),
             st("上面放一排三块。", row("dgreen", 1, 0, 2, 3)),
             st("最上面中间放一块，松树尖尖的，做好啦！", C(2, 0, 3, "dgreen")),
         ]),

    flat(id="c-tulip", theme="nature", name="郁金香", age="3-4", level=2, minutes=5,
         desc="一根花茎带一片叶子，上面是像小杯子一样张开的花朵。",
         tip="花朵最上面两边各一块，中间空着，像杯子的口。",
         steps=[
             st("两块叠起来，做花茎。", C(1, 0, 0, "green"), C(1, 0, 1, "green")),
             st("花茎右边吸一块，做叶子。", C(2, 0, 1, "dgreen")),
             st("花茎上面放一块，左右各吸一块，一排三块。", C(1, 0, 2, "red"), C(0, 0, 2, "red"), C(2, 0, 2, "red")),
             st("最上面左右各放一块，中间空着，郁金香开啦！", C(0, 0, 3, "red"), C(2, 0, 3, "red")),
         ]),

    flat(id="c-tent", theme="house", name="帐篷", age="3-4", level=1, minutes=5,
         desc="尖尖的三角形帐篷，下面中间有一个门洞。",
         tip="门洞上面那块吸在两边。",
         steps=[
             st("左边两块、右边两块，中间空一格做门。", row("orange", 0, 0, 0, 2), row("orange", 3, 0, 0, 2)),
             st("上面左右各放一块，再在中间吸一块，盖住门。", C(1, 0, 1, "orange"), C(3, 0, 1, "orange"), C(2, 0, 1, "orange")),
             st("最上面中间放一块，帐篷搭好啦！", C(2, 0, 2, "red")),
         ]),

    flat(id="c-stairs", theme="house", name="楼梯", age="3-4", level=1, minutes=5,
         desc="一级一级往右上方升高的楼梯。",
         tip="每往上一层，左边少一块。可以让小人一级一级爬上去。",
         steps=[
             st("四块排成一排。", row("tan", 0, 0, 0, 4)),
             st("上面靠右放三块，最左边空出来。", row("tan", 1, 0, 1, 3)),
             st("上面再靠右放两块。", row("tan", 2, 0, 2, 2)),
             st("最右边最上面放一块，楼梯做好啦！", C(3, 0, 3, "tan")),
         ]),

    flat(id="c-cat", theme="animals", name="小猫", age="3-4", level=2, minutes=6,
         desc="正面坐着的小猫：方方的身体和脑袋，头上两只小耳朵，右边尾巴翘起来。",
         tip="耳朵在头的两边，中间空一格。尾巴在身体右边单独叠起来。",
         steps=[
             st("三块排成一排，做身体。", row("gray", 0, 0, 0, 3)),
             st("上面再放一排三块。", row("gray", 0, 0, 1, 3)),
             st("上面再放一排三块，做脑袋。", row("white", 0, 0, 2, 3)),
             st("头上左右各放一块，中间空着，做耳朵。", C(0, 0, 3, "gray"), C(2, 0, 3, "gray")),
             st("身体右边叠两块，做翘起来的尾巴。喵～", C(3, 0, 0, "gray"), C(3, 0, 1, "gray")),
         ]),

    flat(id="c-bunny", theme="animals", name="小兔子", age="3-4", level=1, minutes=5,
         desc="正面的小兔子：圆圆的身体，脑袋上竖着两只长长的耳朵。",
         tip="耳朵各是两块高，中间空一格，这样才像兔子。",
         steps=[
             st("三块排成一排，做身体。", row("white", 0, 0, 0, 3)),
             st("上面放一排三块，做脑袋。", row("white", 0, 0, 1, 3)),
             st("头上左右各放一块，中间空着。", C(0, 0, 2, "pink"), C(2, 0, 2, "pink")),
             st("耳朵上面再各放一块，长耳朵竖起来啦！", C(0, 0, 3, "pink"), C(2, 0, 3, "pink")),
         ]),

    flat(id="c-bird", theme="animals", name="小鸟", age="3-4", level=1, minutes=4,
         desc="侧面的小鸟：一条腿站着，头朝左，尖嘴巴，后面有尾巴。",
         tip="嘴巴和尾巴都吸在旁边，悬在半空。",
         steps=[
             st("一块放在桌上，做小鸟的腿。", C(1, 0, 0, "orange")),
             st("腿上放一块，左右各吸一块，做身体。", C(1, 0, 1, "blue"), C(0, 0, 1, "blue"), C(2, 0, 1, "blue")),
             st("身体左边上面放一块做头，头的左边吸一块做嘴巴。", C(0, 0, 2, "blue"), C(-1, 0, 2, "orange")),
             st("身体右边吸一块，做尾巴。叽叽喳喳！", C(3, 0, 1, "lblue")),
         ]),

    flat(id="c-truck", theme="vehicles", name="小卡车", age="3-4", level=1, minutes=5,
         desc="侧面的小卡车：左边是车头和车窗，右边是装货的车斗，下面两个轮子。",
         tip="车头和车斗中间空一格，看起来是两部分。",
         steps=[
             st("两块隔开两格放，做轮子。", C(0, 0, 0, "dgray"), C(3, 0, 0, "dgray")),
             st("轮子上各放一块，中间吸两块，做车底。", C(0, 0, 1, "blue"), C(3, 0, 1, "blue"), C(1, 0, 1, "blue"), C(2, 0, 1, "blue")),
             st("左边放一块车窗，做车头。", C(0, 0, 2, "lblue")),
             st("右边放两块，做车斗。嘟嘟，运货啦！", C(2, 0, 2, "orange"), C(3, 0, 2, "orange")),
         ]),

    flat(id="c-ufo", theme="vehicles", name="飞碟", age="3-4", level=2, minutes=6,
         desc="扁扁的大圆盘，上面一个圆圆的玻璃罩，下面一道光柱撑着。",
         tip="圆盘有五块宽，先放中间，再一块一块往两边吸。",
         steps=[
             st("一块放在桌上，做光柱。", C(2, 0, 0, "yellow")),
             st("上面放一块，左右各吸一块。", C(2, 0, 1, "gray"), C(1, 0, 1, "gray"), C(3, 0, 1, "gray")),
             st("左右再各吸一块，圆盘有五块宽了。", C(0, 0, 1, "gray"), C(4, 0, 1, "gray")),
             st("圆盘上面放一排三块，做玻璃罩。", row("lblue", 1, 0, 2, 3)),
             st("最上面中间放一块，飞碟起飞啦！", C(2, 0, 3, "lblue")),
         ]),

    # ================================================================ 4–6 岁
    flat(id="c-palm", theme="nature", name="椰子树", age="4-6", level=2, minutes=10,
         desc="高高的树干，顶上张开宽宽的树叶，下面挂着两个椰子。",
         tip="先挂椰子，再放树叶。树叶最下面一排五块，最上面三块。",
         steps=[
             st("四块叠起来，做高高的树干。", row("brown", 2, 0, 0, 4, "z")),
             st("树干最上面左右各吸一块，做两个椰子。", C(1, 0, 3, "tan"), C(3, 0, 3, "tan")),
             st("树干上面放一块，左右各吸两块，树叶张开了。", C(2, 0, 4, "green"), C(1, 0, 4, "green"), C(3, 0, 4, "green"), C(0, 0, 4, "green"), C(4, 0, 4, "green")),
             st("树叶上面中间放一排三块，椰子树做好啦！", row("green", 1, 0, 5, 3)),
         ]),

    flat(id="c-sunflower", theme="nature", name="向日葵", age="4-6", level=3, minutes=12,
         desc="长长的花茎带两片叶子，顶上是一朵大大的向日葵，中间是花心。",
         tip="花朵是 3×3 的方块，中间那块是花心，上、左、右再各多一片花瓣。",
         steps=[
             st("四块叠起来，做花茎。", row("green", 2, 0, 0, 4, "z")),
             st("花茎左边低处、右边高处各吸一块，做叶子。", C(1, 0, 1, "dgreen"), C(3, 0, 2, "dgreen")),
             st("花茎上面放一块，左右各吸一块，花朵第一排。", C(2, 0, 4, "yellow"), C(1, 0, 4, "yellow"), C(3, 0, 4, "yellow")),
             st("上面放一排三块，中间那块是花心。", C(1, 0, 5, "yellow"), C(2, 0, 5, "brown"), C(3, 0, 5, "yellow")),
             st("上面再放一排三块。", row("yellow", 1, 0, 6, 3)),
             st("左、右、上各多吸一片花瓣，向日葵开啦！", C(0, 0, 5, "orange"), C(4, 0, 5, "orange"), C(2, 0, 7, "orange")),
         ]),

    flat(id="c-volcano", theme="nature", name="火山", age="4-6", level=2, minutes=12,
         desc="下宽上窄的大山，山口正在往上喷红红的岩浆。",
         tip="山的三层分别是七块、五块、三块。山口中间那块和喷出来的岩浆用红色或橙色。",
         steps=[
             st("四块排成一排。", row("gray", 0, 0, 0, 4)),
             st("右边再接三块，一排七块，做山脚。", row("gray", 4, 0, 0, 3)),
             st("上面放一排五块，两头各空一格。", row("gray", 1, 0, 1, 5)),
             st("上面放三块：两边灰色，中间是岩浆。", C(2, 0, 2, "gray"), C(3, 0, 2, "orange"), C(4, 0, 2, "gray")),
             st("岩浆往上再叠两块，火山喷发啦！", C(3, 0, 3, "orange"), C(3, 0, 4, "red")),
         ]),

    flat(id="c-pagoda", theme="house", name="宝塔", age="4-6", level=3, minutes=12,
         desc="一层一层的宝塔，每层的屋檐都比塔身宽出来，顶上有塔尖。",
         tip="塔身三块宽，屋檐五块宽，两头各伸出一块。",
         steps=[
             st("三块排成一排，做第一层塔身。", row("red", 1, 0, 0, 3)),
             st("上面放三块，两头各多吸一块，做第一层屋檐。", row("dgray", 1, 0, 1, 3), C(0, 0, 1, "dgray"), C(4, 0, 1, "dgray")),
             st("屋檐上面中间放三块，做第二层塔身。", row("red", 1, 0, 2, 3)),
             st("同样放五块，做第二层屋檐。", row("dgray", 1, 0, 3, 3), C(0, 0, 3, "dgray"), C(4, 0, 3, "dgray")),
             st("最上面中间叠两块，做塔尖，宝塔做好啦！", C(2, 0, 4, "red"), C(2, 0, 5, "yellow")),
         ]),

    flat(id="c-two-story", theme="house", name="两层小楼", age="4-6", level=3, minutes=15,
         desc="两层高的小楼：一楼中间是门，二楼有两扇窗，上面是尖尖的屋顶。",
         tip="门和窗户都是空出来的格子。门上面那块吸在两边。",
         steps=[
             st("左边两块、右边两块，中间空一格做门。", row("yellow", 0, 0, 0, 2), row("yellow", 3, 0, 0, 2)),
             st("上面放一排五块，门上面那块吸在两边。", row("yellow", 0, 0, 1, 5)),
             st("二楼：左、中、右各放一块，中间空出两扇窗。", C(0, 0, 2, "yellow"), C(2, 0, 2, "yellow"), C(4, 0, 2, "yellow")),
             st("上面放一排五块，窗户上面的吸在两边。", row("yellow", 0, 0, 3, 5)),
             st("屋顶：上面放一排五块。", row("red", 0, 0, 4, 5)),
             st("再放三块，最上面一块，屋顶尖尖的，小楼做好啦！", row("red", 1, 0, 5, 3), C(2, 0, 6, "red")),
         ]),

    flat(id="c-owl", theme="animals", name="猫头鹰", age="4-6", level=2, minutes=10,
         desc="正面站着的猫头鹰：胖胖的身体，两只大眼睛，头上两撮竖起来的耳朵。",
         tip="眼睛是最上面一排的左右两块，可以用白色或浅色方块。",
         steps=[
             st("两块隔开一格放，做两只脚。", C(0, 0, 0, "orange"), C(2, 0, 0, "orange")),
             st("脚上放一排三块，中间那块吸在两边。", row("brown", 0, 0, 1, 3)),
             st("上面再放一排三块。", row("brown", 0, 0, 2, 3)),
             st("上面放眼睛、嘴巴、眼睛。", C(0, 0, 3, "white"), C(1, 0, 3, "orange"), C(2, 0, 3, "white")),
             st("头上左右各放一块，做耳朵。咕咕！", C(0, 0, 4, "brown"), C(2, 0, 4, "brown")),
         ]),

    flat(id="c-horse", theme="animals", name="小马", age="4-6", level=2, minutes=10,
         desc="侧面的小马：四块长的身体，高高的腿，脖子短短的，头朝左，后面有尾巴。",
         tip="和长颈鹿比，小马的身体更长、脖子更短。",
         steps=[
             st("两边各叠两块，做前腿和后腿，中间空两格。", C(0, 0, 0, "brown"), C(0, 0, 1, "brown"), C(3, 0, 0, "brown"), C(3, 0, 1, "brown")),
             st("腿上放一排四块，做身体。", row("brown", 0, 0, 2, 4)),
             st("身体左边上面放一块做脖子，再往上放一块做头。", C(0, 0, 3, "brown"), C(0, 0, 4, "brown")),
             st("头的左边吸一块做嘴巴，身体右边吸一块做尾巴。", C(-1, 0, 4, "tan"), C(4, 0, 2, "dgray")),
         ]),

    flat(id="c-croc", theme="animals", name="鳄鱼", age="4-6", level=3, minutes=12,
         desc="侧面的鳄鱼：又长又扁的身体，短短的腿，背上一排小疙瘩，头朝左。",
         tip="身体有八块长，左边两块是头，右边最后一块是尾巴尖。",
         steps=[
             st("两块隔开两格放，做短腿。", C(0, 0, 0, "dgreen"), C(3, 0, 0, "dgreen")),
             st("腿上放一排四块。", row("green", 0, 0, 1, 4)),
             st("左边吸两块做头，右边吸两块做尾巴，身体有八块长了。", C(-1, 0, 1, "green"), C(-2, 0, 1, "green"), C(4, 0, 1, "green"), C(5, 0, 1, "green")),
             st("背上隔一格放一块，一共三块，做小疙瘩和眼睛。", C(0, 0, 2, "dgreen"), C(2, 0, 2, "dgreen"), C(4, 0, 2, "dgreen")),
         ]),

    flat(id="c-butterfly", theme="animals", name="蝴蝶", age="4-6", level=3, minutes=12,
         desc="正面的蝴蝶：中间细细的身体，两边张开大翅膀，上面的翅膀大，下面的小。",
         tip="两边翅膀一模一样，左边搭一块，右边就搭一块。",
         steps=[
             st("四块叠起来，做蝴蝶的身体。", row("dgray", 2, 0, 0, 4, "z")),
             st("身体左右各吸一块，做下面的小翅膀。", C(1, 0, 1, "pink"), C(3, 0, 1, "pink")),
             st("上面一排：身体两边各吸两块。", C(1, 0, 2, "purple"), C(0, 0, 2, "purple"), C(3, 0, 2, "purple"), C(4, 0, 2, "purple")),
             st("再上面一排：身体两边各吸两块。", C(1, 0, 3, "purple"), C(0, 0, 3, "purple"), C(3, 0, 3, "purple"), C(4, 0, 3, "purple")),
             st("最上面：中间放头，两边翅膀尖各放一块，蝴蝶飞起来啦！", C(2, 0, 4, "dgray"), C(0, 0, 4, "pink"), C(4, 0, 4, "pink")),
         ]),

    flat(id="c-crab", theme="animals", name="螃蟹", age="4-6", level=3, minutes=15,
         desc="正面的螃蟹：宽宽的身体，三条腿，头上两只眼睛，两边高高举着大钳子。",
         tip="钳子先吸在身体旁边，再往上叠，最后往外吸一块。",
         steps=[
             st("三块隔一格放一块，做腿。", C(0, 0, 0, "red"), C(2, 0, 0, "red"), C(4, 0, 0, "red")),
             st("腿上放一排五块。", row("red", 0, 0, 1, 5)),
             st("上面再放一排五块，身体变厚了。", row("red", 0, 0, 2, 5)),
             st("身体上面左右各放一块，做眼睛。", C(1, 0, 3, "dgray"), C(3, 0, 3, "dgray")),
             st("身体两边各吸一块，再往上各放一块。", C(-1, 0, 2, "orange"), C(5, 0, 2, "orange"), C(-1, 0, 3, "orange"), C(5, 0, 3, "orange")),
             st("钳子顶上往外各吸一块，大钳子举起来啦！", C(-2, 0, 3, "orange"), C(6, 0, 3, "orange")),
         ]),

    flat(id="c-penguin", theme="animals", name="企鹅", age="4-6", level=2, minutes=10,
         desc="正面的企鹅：黑黑的身体，中间白肚皮，两边伸出小翅膀，下面两只脚。",
         tip="白肚皮在正中间一列。翅膀吸在身体两边。",
         steps=[
             st("两块隔开一格放，做两只脚。", C(0, 0, 0, "orange"), C(2, 0, 0, "orange")),
             st("脚上放三块：两边黑色，中间白肚皮。", C(0, 0, 1, "dgray"), C(1, 0, 1, "white"), C(2, 0, 1, "dgray")),
             st("上面再放三块：两边黑色，中间白肚皮。", C(0, 0, 2, "dgray"), C(1, 0, 2, "white"), C(2, 0, 2, "dgray")),
             st("身体两边各吸一块，做小翅膀。", C(-1, 0, 2, "dgray"), C(3, 0, 2, "dgray")),
             st("上面放一排三块，做脑袋，企鹅做好啦！", row("dgray", 0, 0, 3, 3)),
         ]),

    flat(id="c-heli", theme="vehicles", name="直升机", age="4-6", level=3, minutes=12,
         desc="侧面的直升机：下面是起落架，左边是驾驶舱，右边长长的尾巴，头顶一根长长的螺旋桨。",
         tip="螺旋桨有五块长，先放中间那块，再往两边吸。",
         steps=[
             st("三块排成一排，做起落架。", row("dgray", 0, 0, 0, 3)),
             st("上面左边放两块驾驶舱，右边放一块，再往右吸两块做尾巴。", C(0, 0, 1, "lblue"), C(1, 0, 1, "red"), C(2, 0, 1, "red"), C(3, 0, 1, "red"), C(4, 0, 1, "red")),
             st("尾巴尖上放一块，驾驶舱上面放一块做转轴。", C(4, 0, 2, "red"), C(1, 0, 2, "dgray")),
             st("转轴上面放一块，左边吸两块、右边吸两块，螺旋桨转起来啦！", C(1, 0, 3, "dgray"), C(0, 0, 3, "dgray"), C(-1, 0, 3, "dgray"), C(2, 0, 3, "dgray"), C(3, 0, 3, "dgray")),
         ]),

    flat(id="c-firetruck", theme="vehicles", name="消防车", age="4-6", level=3, minutes=12,
         desc="侧面的消防车：三个轮子，长长的红色车身，左边是车头，后面背着云梯，车顶有警灯。",
         tip="车身六块长，没有轮子的地方吸在两边。",
         steps=[
             st("三块做轮子：左边两块隔开一格，最右边再放一块。", C(0, 0, 0, "dgray"), C(2, 0, 0, "dgray"), C(5, 0, 0, "dgray")),
             st("左边两个轮子上放三块，中间那块吸在两边。", row("red", 0, 0, 1, 3)),
             st("右边最后一个轮子上放一块，中间吸两块，车身有六块长了。", C(5, 0, 1, "red"), C(3, 0, 1, "red"), C(4, 0, 1, "red")),
             st("左边放车窗和车头。", C(0, 0, 2, "lblue"), C(1, 0, 2, "red")),
             st("车头上放警灯，右边放三块云梯。呜哇呜哇！", C(1, 0, 3, "blue"), row("gray", 3, 0, 2, 3)),
         ]),

    flat(id="c-submarine", theme="vehicles", name="潜水艇", age="4-6", level=3, minutes=12,
         desc="长长的潜水艇浮在水上，中间有指挥塔和弯弯的潜望镜，尾巴上有螺旋桨。",
         tip="下面两块是水波，潜水艇放在上面。潜望镜先往上，再往左拐。",
         steps=[
             st("两块隔开两格放，做水波。", C(1, 0, 0, "blue"), C(4, 0, 0, "blue")),
             st("两块水波上各放一块，再在左边吸一块。", C(1, 0, 1, "yellow"), C(4, 0, 1, "yellow"), C(0, 0, 1, "yellow")),
             st("中间吸两块，右边再吸一块，艇身有六块长了。", C(2, 0, 1, "yellow"), C(3, 0, 1, "yellow"), C(5, 0, 1, "yellow")),
             st("艇身中间放两块，做指挥塔；右边尾巴吸一块螺旋桨。", C(2, 0, 2, "yellow"), C(3, 0, 2, "yellow"), C(6, 0, 1, "dgray")),
             st("指挥塔右边往上叠两块，再往左吸一块，做潜望镜。", C(3, 0, 3, "dgray"), C(3, 0, 4, "dgray"), C(2, 0, 4, "dgray")),
         ]),

    flat(id="c-digger", theme="vehicles", name="挖掘机", age="4-6", level=3, minutes=15,
         desc="侧面的挖掘机：下面是履带，左边是驾驶室，右边高高的大手臂，最下面是挖斗。",
         tip="挖斗那一列先单独叠起来，最后用一块把手臂和它连起来。",
         steps=[
             st("三块排成一排，做履带。", row("dgray", 0, 0, 0, 3)),
             st("上面放一排三块，做车身。", row("yellow", 0, 0, 1, 3)),
             st("车身左边放两块驾驶室，前面那块是窗户。", C(0, 0, 2, "lblue"), C(1, 0, 2, "yellow")),
             st("车身右边吸一块，再往上叠两块，做手臂。", C(3, 0, 1, "yellow"), C(3, 0, 2, "yellow"), C(3, 0, 3, "yellow")),
             st("右边隔开一格，叠四块，最下面那块是挖斗。", C(5, 0, 0, "dgray"), C(5, 0, 1, "yellow"), C(5, 0, 2, "yellow"), C(5, 0, 3, "yellow")),
             st("最上面中间吸一块，把手臂连起来，挖掘机开工啦！", C(4, 0, 3, "yellow")),
         ]),

    flat(id="c-bus", theme="vehicles", name="公交车", age="4-6", level=2, minutes=12,
         desc="侧面的长长公交车：下面两个轮子，中间一排车窗，上面平平的车顶。",
         tip="公交车五块长。两个轮子之间空三格，车身吸在两边。",
         steps=[
             st("两块隔开三格放，做轮子。", C(0, 0, 0, "dgray"), C(4, 0, 0, "dgray")),
             st("轮子上各放一块，中间吸三块，车身有五块长。", C(0, 0, 1, "yellow"), C(4, 0, 1, "yellow"), row("yellow", 1, 0, 1, 3)),
             st("上面放一排五块车窗。", row("lblue", 0, 0, 2, 5)),
             st("最上面放一排五块车顶。上车啦，嘀嘀！", row("yellow", 0, 0, 3, 5)),
         ]),

    flat(id="c-ferris", theme="fun", name="摩天轮", age="4-6", level=3, minutes=15,
         desc="一个大大的方形轮子，中间有十字轮辐，下面两条腿撑着。",
         tip="轮子是空心的 5×5 方框，中间一个十字。没有东西托着的方块都吸在旁边。",
         steps=[
             st("两块隔开一格放，做支架。", C(1, 0, 0, "dgray"), C(3, 0, 0, "dgray")),
             st("上面放一排五块，做轮子的最下面一排。", row("blue", 0, 0, 1, 5)),
             st("左边往上叠三块。", row("blue", 0, 0, 2, 3, "z")),
             st("右边也往上叠三块。", row("blue", 4, 0, 2, 3, "z")),
             st("中间往上叠三块，再左右各吸一块，做十字。", row("yellow", 2, 0, 2, 3, "z"), C(1, 0, 3, "yellow"), C(3, 0, 3, "yellow")),
             st("最上面放一排五块，摩天轮做好啦！", row("blue", 0, 0, 5, 5)),
         ]),

    flat(id="c-gift", theme="fun", name="礼物盒", age="4-6", level=2, minutes=10,
         desc="一个方方的礼物盒，中间一竖一横两条丝带，上面打着蝴蝶结。",
         tip="盒子五块宽三块高。中间一列和中间一排用另一种颜色做丝带。",
         steps=[
             st("最下面一排：两边各两块红色，中间一块丝带。", row("red", 0, 0, 0, 2), C(2, 0, 0, "yellow"), row("red", 3, 0, 0, 2)),
             st("中间一排五块都是丝带。", row("yellow", 0, 0, 1, 5)),
             st("上面一排：两边各两块红色，中间一块丝带。", row("red", 0, 0, 2, 2), C(2, 0, 2, "yellow"), row("red", 3, 0, 2, 2)),
             st("最上面放三块蝴蝶结：中间、左边隔一格、右边隔一格。", C(2, 0, 3, "yellow"), C(0, 0, 3, "pink"), C(4, 0, 3, "pink")),
         ]),

    flat(id="c-trophy", theme="fun", name="奖杯", age="4-6", level=2, minutes=10,
         desc="金色的大奖杯：下面是底座和杯柄，上面是越来越宽的杯子，杯口两边翘起来。",
         tip="杯子从下往上：三块、五块，最上面两头各一块。",
         steps=[
             st("三块排成一排，做底座。", row("brown", 0, 0, 0, 3)),
             st("中间放一块，做杯柄。", C(1, 0, 1, "yellow")),
             st("杯柄上面放一块，左右各吸一块。", C(1, 0, 2, "yellow"), C(0, 0, 2, "yellow"), C(2, 0, 2, "yellow")),
             st("上面放三块，两头再各多吸一块，杯子变宽了。", row("yellow", 0, 0, 3, 3), C(-1, 0, 3, "yellow"), C(3, 0, 3, "yellow")),
             st("最上面两头各放一块，奖杯做好啦！", C(-1, 0, 4, "yellow"), C(3, 0, 4, "yellow")),
         ]),

    flat(id="c-note", theme="fun", name="音符", age="4-6", level=2, minutes=8,
         desc="一个大大的音符：左下角一个方方的音符头，竖起一根长杆，杆顶右边飘着小旗。",
         tip="音符头是 2×2 的四块，杆子从音符头的右边那列往上长。",
         steps=[
             st("两块并排放，上面再放两块，做音符头。", C(0, 0, 0, "purple"), C(1, 0, 0, "purple"), C(0, 0, 1, "purple"), C(1, 0, 1, "purple")),
             st("右边那列往上叠四块，做长杆。", row("purple", 1, 0, 2, 4, "z")),
             st("杆子上部右边吸两块，再在左边那块上面放一块，做小旗。", C(2, 0, 4, "purple"), C(3, 0, 4, "purple"), C(2, 0, 5, "purple")),
         ]),
]
