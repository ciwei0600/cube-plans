"""
Age groups, themes and designs for magnetic cubes (original builds only).

Shape-first: every model must be recognisable from its outline alone. Most are one cube deep and face the
viewer (a "silhouette" in the x-z plane, drawn with CAM_FLAT); a few are real 3D shapes (CAM_3D).
Colours are only suggestions; step texts talk about positions and counts, never about cube patterns.
Coordinates: x to the right, y away from the viewer (front row y=0), z up; one unit = one cube.
validate_steps() checks overlap / every group stands on the table / one piece at the end / placeable from above.
"""
from cubes import C, row

AGES = [
    {"id": "3-4", "name": "3–4 岁", "desc": "7–14 块"},
    {"id": "4-6", "name": "4–6 岁", "desc": "11–26 块"},
    {"id": "6+", "name": "6 岁以上", "desc": "大作品，几十块"},
]

THEMES = [
    {"id": "nature", "name": "自然", "icon": "🌳", "desc": "小树、小花、蘑菇、雪人、仙人掌、火山"},
    {"id": "house", "name": "房子建筑", "icon": "🏠", "desc": "房子、拱桥、城堡、帐篷、宝塔"},
    {"id": "animals", "name": "动物", "icon": "🐾", "desc": "小狗、小猫、小兔、长颈鹿、大象、螃蟹"},
    {"id": "vehicles", "name": "交通工具", "icon": "🚗", "desc": "汽车、火箭、火车、飞机、直升机、公交车"},
    {"id": "fun", "name": "生活趣味", "icon": "❤️", "desc": "桌子、椅子、爱心、机器人、摩天轮、奖杯"},
    {"id": "numbers", "name": "数字", "icon": "🔢", "desc": "0 到 9，边搭边认数字"},
]

SIZE = "磁力方块（六个面都有磁铁，任意两面都能吸在一起）"

CAM_FLAT = (-0.42, -1.5, 0.55)     # silhouettes: mostly the front face, a little of the left side and top
CAM_3D = (-0.85, -1.3, 1.0)
CAM_TOP = (-0.45, -0.8, 1.5)     # from above: shapes that read best from the top (plane)


def st(text, *cubes):
    out = []
    for c in cubes:
        out += c if isinstance(c, list) else [c]
    return {"text": text, "add": out}


def flat(**kw):
    kw.setdefault("cam", CAM_FLAT)
    return dict(**kw)


MODELS = [
    # ================================================================ 自然
    flat(id="c-tree", theme="nature", name="小树", age="3-4", level=1, minutes=5,
         desc="细细的树干，上面是宽宽的树冠，像一棵棒棒糖树。",
         tip="树冠两边的方块是吸在中间方块旁边的，放的时候贴紧再松手。",
         steps=[
             st("两块方块叠起来，做树干。", C(1, 0, 0, "brown"), C(1, 0, 1, "brown")),
             st("树干上面放一块，开始做树冠。", C(1, 0, 2, "green")),
             st("左边、右边各吸一块，树冠变宽了。", C(0, 0, 2, "green"), C(2, 0, 2, "green")),
             st("上面再放一排三块。", row("green", 0, 0, 3, 3)),
             st("最上面中间放一块，小树做好啦！", C(1, 0, 4, "green")),
         ]),

    flat(id="c-flower", theme="nature", name="小花", age="3-4", level=2, minutes=6,
         desc="长长的花茎，两边各有一片叶子，顶上开着一朵花。",
         tip="花是一个加号的形状：中间一块，上下左右各一块。",
         steps=[
             st("三块方块叠起来，做花茎。", C(2, 0, 0, "green"), C(2, 0, 1, "green"), C(2, 0, 2, "green")),
             st("花茎左右各吸一块，做叶子。", C(1, 0, 1, "dgreen"), C(3, 0, 1, "dgreen")),
             st("花茎上面先放一块花瓣，再往上放一块花心。", C(2, 0, 3, "pink"), C(2, 0, 4, "yellow")),
             st("花心左右各吸一块花瓣。", C(1, 0, 4, "pink"), C(3, 0, 4, "pink")),
             st("花心上面再放一块花瓣，小花开啦！", C(2, 0, 5, "pink")),
         ]),

    flat(id="c-mushroom", theme="nature", name="大蘑菇", age="3-4", level=2, minutes=6,
         desc="短短的蘑菇杆，顶着一顶又宽又圆的大帽子。",
         tip="帽子下面一排五块，上面一排三块，像一把撑开的伞。",
         steps=[
             st("两块方块叠起来，做蘑菇杆。", C(2, 0, 0, "tan"), C(2, 0, 1, "tan")),
             st("杆子上面放一块，开始做帽子。", C(2, 0, 2, "red")),
             st("左右各吸一块。", C(1, 0, 2, "red"), C(3, 0, 2, "red")),
             st("左右再各吸一块，帽子有五块宽了。", C(0, 0, 2, "red"), C(4, 0, 2, "red")),
             st("帽子上面放一排三块，大蘑菇做好啦！", row("red", 1, 0, 3, 3)),
         ]),

    flat(id="c-snowman", theme="nature", name="雪人", age="3-4", level=1, minutes=5,
         desc="下面胖胖的身体，上面小小的脑袋，两边伸出手臂，头上戴着帽子。",
         tip="身体三块宽，脑袋一块宽，这样上小下大才像雪人。",
         steps=[
             st("三块排成一排，做身体。", row("white", 0, 0, 0, 3)),
             st("上面再放一排三块。", row("white", 0, 0, 1, 3)),
             st("左右各吸一块，做两只手臂。", C(-1, 0, 1, "brown"), C(3, 0, 1, "brown")),
             st("中间放一块做脑袋，再放一块做帽子。", C(1, 0, 2, "white"), C(1, 0, 3, "red")),
         ]),

    dict(id="c-big-tree", theme="nature", name="大树", age="4-6", level=3, minutes=15,
         desc="高高的树干，顶上一个圆圆的大树冠，从哪边看都是一棵树。",
         tip="树冠是 3×3 的：先放中间，再放四边，最后放四个角，全都靠磁铁吸住。",
         cam=CAM_3D,
         steps=[
             st("三块方块叠起来，做高高的树干。", C(1, 1, 0, "brown"), C(1, 1, 1, "brown"), C(1, 1, 2, "brown")),
             st("树干上面放一块，四边各吸一块，像一个加号。", C(1, 1, 3, "green"), C(1, 0, 3, "green"), C(0, 1, 3, "green"), C(2, 1, 3, "green"), C(1, 2, 3, "green")),
             st("四个角各吸一块，树冠变成正方形。", C(0, 0, 3, "green"), C(2, 0, 3, "green"), C(0, 2, 3, "green"), C(2, 2, 3, "green")),
             st("上面再放一个加号，五块。", C(1, 1, 4, "green"), C(1, 0, 4, "green"), C(0, 1, 4, "green"), C(2, 1, 4, "green"), C(1, 2, 4, "green")),
             st("最顶上放一块，大树做好啦！", C(1, 1, 5, "green")),
         ]),

    # ================================================================ 房子建筑
    flat(id="c-house", theme="house", name="小房子", age="3-4", level=2, minutes=8,
         desc="方方的墙，中间一扇门，上面是尖尖的三角形屋顶。",
         tip="屋顶比墙宽，两头各多出一块，这样才像房子。",
         steps=[
             st("两块隔开一格放，中间是门。", C(0, 0, 0, "yellow"), C(2, 0, 0, "yellow")),
             st("上面放一排三块，门上面那块吸在两边。", row("yellow", 0, 0, 1, 3)),
             st("屋顶：上面放一排三块。", row("red", 0, 0, 2, 3)),
             st("屋顶两头各多吸一块，屋檐伸出来了。", C(-1, 0, 2, "red"), C(3, 0, 2, "red")),
             st("再放一排三块。", row("red", 0, 0, 3, 3)),
             st("最上面中间放一块，屋顶尖尖的，小房子做好啦！", C(1, 0, 4, "red")),
         ]),

    flat(id="c-arch-bridge", theme="house", name="拱桥", age="3-4", level=2, minutes=6,
         desc="两边是桥墩，中间弯弯的桥洞，上面是平平的桥面。",
         tip="桥洞上面的方块都是吸在旁边的，最后放正中间那块，把桥合上。",
         steps=[
             st("两块隔开三格放，做桥墩。", C(0, 0, 0, "gray"), C(4, 0, 0, "gray")),
             st("桥墩上各放一块。", C(0, 0, 1, "gray"), C(4, 0, 1, "gray")),
             st("往里面各吸一块，桥洞变弯了。", C(1, 0, 1, "gray"), C(3, 0, 1, "gray")),
             st("上面两头各放两块桥面。", C(0, 0, 2, "brown"), C(1, 0, 2, "brown"), C(3, 0, 2, "brown"), C(4, 0, 2, "brown")),
             st("正中间吸一块，拱桥合上啦！", C(2, 0, 2, "brown")),
         ]),

    flat(id="c-pyramid", theme="house", name="金字塔", age="3-4", level=1, minutes=5,
         desc="一层比一层窄的三角形，尖尖朝上。",
         tip="每往上一层，两头各少一块。",
         steps=[
             st("三块排成一排。", row("tan", 1, 0, 0, 3)),
             st("两头各加一块，底下一共五块。", C(0, 0, 0, "tan"), C(4, 0, 0, "tan")),
             st("上面放一排三块，左右两头各空一格。", row("tan", 1, 0, 1, 3)),
             st("最上面中间放一块，金字塔做好啦！", C(2, 0, 2, "yellow")),
         ]),

    flat(id="c-big-house", theme="house", name="尖顶大房子", age="4-6", level=3, minutes=15,
         desc="五块宽的大房子，中间一扇门，上面是一层一层收尖的大屋顶。",
         tip="屋顶最下面一排有七块，比墙宽一圈；往上每层两头各少一块。",
         steps=[
             st("左边两块、右边两块，中间留一格做门。", row("yellow", 0, 0, 0, 2), row("yellow", 3, 0, 0, 2)),
             st("上面放一排五块，门上面那块吸在两边。", row("yellow", 0, 0, 1, 5)),
             st("屋顶第一排：上面放一排五块。", row("red", 0, 0, 2, 5)),
             st("屋顶两头各多吸一块，屋檐伸出来了。", C(-1, 0, 2, "red"), C(5, 0, 2, "red")),
             st("屋顶第二排：五块。", row("red", 0, 0, 3, 5)),
             st("屋顶第三排：三块。", row("red", 1, 0, 4, 3)),
             st("屋顶尖上放一块，大房子做好啦！", C(2, 0, 5, "red")),
         ]),

    flat(id="c-castle", theme="house", name="城堡", age="4-6", level=3, minutes=15,
         desc="两边两座高塔，中间是城墙和城门，墙上有城垛，塔顶插着小旗。",
         tip="两座塔都是四块高。城门上面那块吸在两边。",
         steps=[
             st("左边叠四块，做一座高塔。", row("gray", 0, 0, 0, 4, "z")),
             st("右边隔开三格，再叠一座四块高的塔。", row("gray", 4, 0, 0, 4, "z")),
             st("塔中间放两块城墙，正中间空一格做城门。", C(1, 0, 0, "gray"), C(3, 0, 0, "gray")),
             st("城墙上面放一排三块，城门上那块吸在两边。", row("gray", 1, 0, 1, 3)),
             st("城墙上隔一格放一块，做城垛。", C(1, 0, 2, "gray"), C(3, 0, 2, "gray")),
             st("两座塔顶各插一面小旗，城堡做好啦！", C(0, 0, 4, "red"), C(4, 0, 4, "red")),
         ]),

    # ================================================================ 动物
    flat(id="c-puppy", theme="animals", name="小狗", age="3-4", level=2, minutes=6,
         desc="侧面的小狗：前腿和后腿站着，头抬起来朝左边，耳朵竖着，尾巴往后翘。",
         tip="狗头朝左。嘴巴吸在头的左边，尾巴吸在身体右边，都悬在半空。",
         steps=[
             st("两块隔开两格放，做前腿和后腿。", C(0, 0, 0, "brown"), C(3, 0, 0, "brown")),
             st("腿上放一排四块，做身体，中间两块吸在两边。", row("brown", 0, 0, 1, 4)),
             st("身体左边上面放一块做头，头的左边吸一块做嘴巴。", C(0, 0, 2, "tan"), C(-1, 0, 2, "tan")),
             st("头上放一块做耳朵，身体右边吸一块、再往上放一块，做翘起来的尾巴。汪汪！", C(0, 0, 3, "brown"), C(4, 0, 1, "brown"), C(4, 0, 2, "brown")),
         ]),

    flat(id="c-duck", theme="animals", name="小鸭子", age="3-4", level=1, minutes=5,
         desc="侧面的小鸭子：长长的身体，脖子伸起来，头朝左，尾巴翘起来。",
         tip="嘴巴吸在头的左边。",
         steps=[
             st("四块排成一排，做身体。", row("yellow", 0, 0, 0, 4)),
             st("左边叠两块，做脖子和头。", C(0, 0, 1, "yellow"), C(0, 0, 2, "yellow")),
             st("头的左边吸一块做嘴巴，身体右边上面放一块做尾巴。嘎嘎！", C(-1, 0, 2, "orange"), C(3, 0, 1, "yellow")),
         ]),

    flat(id="c-fish", theme="animals", name="小鱼", age="3-4", level=2, minutes=6,
         desc="侧面的小鱼：身体在左边，右边是一条竖着的大尾巴。",
         tip="先分别搭好身体和尾巴，最后中间吸一块把它们连起来。",
         steps=[
             st("一块放在桌上，上面再叠一块。", C(1, 0, 0, "orange"), C(1, 0, 1, "orange")),
             st("左右各吸一块，再在上面放一块，像一个加号。", C(0, 0, 1, "orange"), C(2, 0, 1, "orange"), C(1, 0, 2, "orange")),
             st("右边隔开一格，叠三块做尾巴。", row("red", 4, 0, 0, 3, "z")),
             st("中间吸一块，把身体和尾巴连起来，小鱼游起来啦！", C(3, 0, 1, "orange")),
         ]),

    flat(id="c-giraffe", theme="animals", name="长颈鹿", age="4-6", level=2, minutes=10,
         desc="侧面的长颈鹿：高高的腿，长长的脖子，头朝左，后面有小尾巴。",
         tip="腿是两块高，脖子也是两块高，这样才够长。",
         steps=[
             st("两边各叠两块，做前腿和后腿，中间空一格。", C(0, 0, 0, "yellow"), C(0, 0, 1, "yellow"), C(2, 0, 0, "yellow"), C(2, 0, 1, "yellow")),
             st("腿上放一排三块，做身体。", row("yellow", 0, 0, 2, 3)),
             st("身体左边往上叠两块，做长脖子。", C(0, 0, 3, "yellow"), C(0, 0, 4, "yellow")),
             st("脖子上放一块做头，头的左边吸一块做嘴巴。", C(0, 0, 5, "orange"), C(-1, 0, 5, "orange")),
             st("身体右边吸一块，做尾巴。", C(3, 0, 2, "brown")),
         ]),

    flat(id="c-elephant", theme="animals", name="大象", age="4-6", level=3, minutes=15,
         desc="侧面的大象：胖胖的身体，头朝左，长鼻子一直垂到地上。",
         tip="鼻子是左边单独叠的三块，最后用头把鼻子和身体连起来。",
         steps=[
             st("两块隔开两格放，做前腿和后腿。", C(0, 0, 0, "gray"), C(3, 0, 0, "gray")),
             st("腿上放一排四块，做身体。", row("gray", 0, 0, 1, 4)),
             st("身体上面再放一排四块，大象变胖了。", row("gray", 0, 0, 2, 4)),
             st("左边隔开一格，叠三块做长鼻子。", row("dgray", -2, 0, 0, 3, "z")),
             st("鼻子和身体中间吸一块做头，头上再放一块。", C(-1, 0, 2, "gray"), C(-1, 0, 3, "gray")),
             st("身体右边吸一块，做尾巴。", C(4, 0, 2, "dgray")),
         ]),

    flat(id="c-dino", theme="animals", name="长脖子恐龙", age="4-6", level=3, minutes=12,
         desc="侧面的长脖子恐龙：长长的身体和尾巴，脖子高高地伸向左上方。",
         tip="脖子在身体最左边往上叠，头朝左伸出去。",
         steps=[
             st("两块隔开一格放，做前腿和后腿。", C(1, 0, 0, "green"), C(3, 0, 0, "green")),
             st("腿上放一排五块，做长长的身体。", row("green", 0, 0, 1, 5)),
             st("身体右边再吸一块，做尾巴；身体中间上面放一块，背拱起来。", C(5, 0, 1, "green"), C(2, 0, 2, "green")),
             st("身体最左边往上叠两块，做脖子。", C(0, 0, 2, "green"), C(0, 0, 3, "green")),
             st("脖子上放一块做头，左边吸一块做嘴巴。", C(0, 0, 4, "dgreen"), C(-1, 0, 4, "dgreen")),
         ]),

    # ================================================================ 交通工具
    flat(id="c-car", theme="vehicles", name="小汽车", age="3-4", level=1, minutes=5,
         desc="侧面的小汽车：下面两个轮子，长长的车身，上面是两块车窗。",
         tip="两个轮子之间空两格，车身靠磁铁吸住。",
         steps=[
             st("两块隔开两格放，做轮子。", C(0, 0, 0, "dgray"), C(3, 0, 0, "dgray")),
             st("轮子上各放一块车身。", C(0, 0, 1, "red"), C(3, 0, 1, "red")),
             st("中间吸两块，车身连起来了。", C(1, 0, 1, "red"), C(2, 0, 1, "red")),
             st("中间上面放两块车窗。滴滴！", C(1, 0, 2, "lblue"), C(2, 0, 2, "lblue")),
         ]),

    flat(id="c-rocket", theme="vehicles", name="小火箭", age="3-4", level=2, minutes=6,
         desc="高高的火箭：下面两片尾翼夹着火焰，中间一个窗户，顶上是尖头。",
         tip="下面三块：两边是尾翼，中间是火焰。",
         steps=[
             st("左尾翼、中间火焰、右尾翼，排成一排。", C(0, 0, 0, "red"), C(1, 0, 0, "orange"), C(2, 0, 0, "red")),
             st("上面放一排三块。", row("white", 0, 0, 1, 3)),
             st("中间往上叠两块，第二块是窗户。", C(1, 0, 2, "white"), C(1, 0, 3, "lblue")),
             st("最上面放尖头。3、2、1，发射！", C(1, 0, 4, "red")),
         ]),

    flat(id="c-train", theme="vehicles", name="小火车", age="4-6", level=3, minutes=12,
         desc="侧面的小火车：左边火车头有烟囱和驾驶室，后面拖着一节车厢。",
         tip="火车头和车厢先分开搭，最后中间吸一块连起来。",
         steps=[
             st("火车头：两块隔开一格放，做轮子，上面放一排三块。", C(0, 0, 0, "dgray"), C(2, 0, 0, "dgray"), row("red", 0, 0, 1, 3)),
             st("火车头左边放烟囱，右边叠两块做驾驶室。", C(0, 0, 2, "dgray"), C(2, 0, 2, "red"), C(2, 0, 3, "red")),
             st("车厢：右边隔开一格，两块轮子，上面一排三块。", C(4, 0, 0, "dgray"), C(6, 0, 0, "dgray"), row("blue", 4, 0, 1, 3)),
             st("中间吸一块，把火车头和车厢连起来。呜呜！", C(3, 0, 1, "dgray")),
         ]),

    dict(id="c-plane", theme="vehicles", name="飞机", age="4-6", level=3, minutes=12,
         desc="长长的机身，中间伸出两只大翅膀，后面有尾翼，下面两个轮子。",
         tip="机身从左到右五块。大翅膀在中间那块的前后两边，各伸出两块。",
         cam=CAM_TOP,
         steps=[
             st("两块隔开一格放，做轮子。", C(1, 1, 0, "dgray"), C(3, 1, 0, "dgray")),
             st("轮子上面放一排五块，做机身。", row("white", 0, 1, 1, 5)),
             st("机身中间那块的前面吸两块，做一只翅膀。", C(2, 0, 1, "blue"), C(2, -1, 1, "blue")),
             st("后面也吸两块，做另一只翅膀。", C(2, 2, 1, "blue"), C(2, 3, 1, "blue")),
             st("机身最右边：前后各吸一块小尾翼，上面放一块竖尾翼。起飞！", C(4, 0, 1, "blue"), C(4, 2, 1, "blue"), C(4, 1, 2, "red")),
         ]),

    flat(id="c-sailboat", theme="vehicles", name="帆船", age="4-6", level=2, minutes=10,
         desc="下窄上宽的船身，中间竖着桅杆，右边挂着三角形的帆。",
         tip="帆是三角形：下面两块，上面一块，贴着桅杆。",
         steps=[
             st("三块排成一排，做船底。", row("brown", 1, 0, 0, 3)),
             st("上面放一排三块，两头再各多吸一块，船身变宽了。", row("brown", 1, 0, 1, 3), C(0, 0, 1, "brown"), C(4, 0, 1, "brown")),
             st("中间叠三块，做桅杆。", row("dgray", 2, 0, 2, 3, "z")),
             st("桅杆右边放两块，再往上放一块，做三角形的帆。", C(3, 0, 2, "white"), C(4, 0, 2, "white"), C(3, 0, 3, "white")),
             st("桅杆顶上放一面小旗，开船啦！", C(2, 0, 5, "red")),
         ]),

    # ================================================================ 生活趣味
    dict(id="c-table", theme="fun", name="小桌子", age="3-4", level=2, minutes=8,
         desc="四个角各有一条腿，上面是一块平平的方桌面，桌子下面是空的。",
         tip="四条腿放在四个角，中间空一格。桌面先放四个角，再放四边，最后放中间。",
         cam=CAM_3D,
         steps=[
             st("前面两条腿：两块隔开一格放。", C(0, 0, 0, "brown"), C(2, 0, 0, "brown")),
             st("后面两条腿：往后隔开一格，再放两块。", C(0, 2, 0, "brown"), C(2, 2, 0, "brown")),
             st("四条腿上各放一块桌面。", C(0, 0, 1, "tan"), C(2, 0, 1, "tan"), C(0, 2, 1, "tan"), C(2, 2, 1, "tan")),
             st("四条边的中间各吸一块。", C(1, 0, 1, "tan"), C(0, 1, 1, "tan"), C(2, 1, 1, "tan"), C(1, 2, 1, "tan")),
             st("正中间吸一块，桌面平平的，桌子做好啦！", C(1, 1, 1, "tan")),
         ]),

    flat(id="c-chair", theme="fun", name="小椅子", age="3-4", level=1, minutes=4,
         desc="侧面的椅子：两条腿，平平的座位，右边高高的靠背。",
         tip="靠背在右边，往上叠两块。",
         steps=[
             st("两块隔开一格放，做椅子腿。", C(0, 0, 0, "brown"), C(2, 0, 0, "brown")),
             st("上面放一排三块，做座位。", row("tan", 0, 0, 1, 3)),
             st("右边往上叠两块，做靠背，椅子做好啦！", C(2, 0, 2, "brown"), C(2, 0, 3, "brown")),
         ]),

    flat(id="c-heart", theme="fun", name="爱心", age="4-6", level=2, minutes=10,
         desc="一颗大大的爱心，下面尖尖的，上面两个圆鼓鼓的包。",
         tip="从下往上：一块、三块、五块，最上面两边各两块，中间空一格。",
         steps=[
             st("一块放在桌上，做爱心的尖尖。", C(2, 0, 0, "red")),
             st("上面放一块，左右各吸一块，一排三块。", C(2, 0, 1, "red"), C(1, 0, 1, "red"), C(3, 0, 1, "red")),
             st("上面放一排三块，两头再各多吸一块，一排五块。", row("red", 1, 0, 2, 3), C(0, 0, 2, "red"), C(4, 0, 2, "red")),
             st("最上面左边两块、右边两块，中间空一格，爱心做好啦！", C(0, 0, 3, "pink"), C(1, 0, 3, "pink"), C(3, 0, 3, "pink"), C(4, 0, 3, "pink")),
         ]),

    flat(id="c-robot", theme="fun", name="机器人", age="4-6", level=3, minutes=15,
         desc="站着的机器人：两条腿，方方的身体，两只手臂垂在两边，头上有天线。",
         tip="手臂吸在身体两边，先放下面那块，再往上放一块。",
         steps=[
             st("两边各叠两块，做两条腿，中间空一格。", C(1, 0, 0, "dgray"), C(1, 0, 1, "dgray"), C(3, 0, 0, "dgray"), C(3, 0, 1, "dgray")),
             st("腿上放一排三块，做身体。", row("blue", 1, 0, 2, 3)),
             st("身体上面再放一排三块。", row("blue", 1, 0, 3, 3)),
             st("身体左右两边各吸一块，再往上各放一块，做两只手臂。", C(0, 0, 2, "gray"), C(4, 0, 2, "gray"), C(0, 0, 3, "gray"), C(4, 0, 3, "gray")),
             st("中间放一块做头，头上放一块做天线。你好，我是机器人！", C(2, 0, 4, "gray"), C(2, 0, 5, "red")),
         ]),
]

from plans2 import MODELS as _MORE  # noqa: E402  (20 more plans for 3–4 and 20 for 4–6)
from challenge15 import MODELS as _CHALLENGE  # noqa: E402
MODELS += _MORE + _CHALLENGE

ids = [m["id"] for m in MODELS]
assert len(ids) == len(set(ids)), "duplicate plan id"
