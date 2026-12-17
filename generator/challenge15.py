"""Twenty 13–15 cube models. Read each silhouette from top to bottom."""
from cubes import C, validate_steps

COLORS = {
    "r": "red", "o": "orange", "y": "yellow", "p": "pink", "v": "purple",
    "g": "green", "G": "dgreen", "b": "blue", "l": "lblue", "w": "white",
    "t": "tan", "n": "brown", "s": "gray", "k": "dgray",
}


def model(slug, name, theme, desc, layers, cam, level):
    # Each layer is a footprint, with the nearest row first. Groups are only
    # used for checking geometry and never appear in the finished artwork.
    steps = [{"add": [C(x, y, z, COLORS[color])
                      for y, row in enumerate(layer)
                      for x, color in enumerate(row) if color != "."]}
             for z, layer in enumerate(layers)]
    count = len(validate_steps(steps))
    if not 13 <= count <= 15:
        raise ValueError(f"{name}: expected 13–15 cubes, got {count}")
    return dict(id=f"c-{slug}", name=name, theme=theme, desc=desc, age="4-6",
                minutes=10 if level == 2 else 12, level=level, steps=steps,
                cam=cam, collection="challenge15")


def flat(slug, name, theme, desc, *rows, level=2):
    if len({len(row) for row in rows}) != 1:
        raise ValueError(f"{name}: uneven rows")
    return model(slug, name, theme, desc, [(row,) for row in reversed(rows)],
                 (-0.42, -1.5, 0.55), level)


MODELS = [
    flat("apple", "红苹果", "nature", "果柄藏在凹口里，顶上歪着一片小绿叶。",
         "..ngg",
         ".rnr.",
         "rrrrr",
         ".rrr."),
    flat("rainbow", "云上彩虹", "nature", "弯弯的彩虹跨过两朵白云，中间留着一扇小拱门。",
         "..ooo..",
         ".ryyyb.",
         ".p...v.",
         "ww...ww", level=3),
    flat("carrot", "胡萝卜", "nature", "两片叶子朝上长，橙色的根越往下越细。",
         ".g.g.",
         ".GgG.",
         "ooooo",
         ".ooo.",
         "..o..",
         "..o.."),
    flat("lighthouse", "海边灯塔", "house", "塔身红白相间，红色尖顶下有一扇发亮的小窗。",
         ".r.",
         "rrr",
         ".y.",
         "sss",
         ".w.",
         ".r.",
         ".w.",
         "rrr", level=3),

    flat("snail", "小蜗牛", "animals", "圆鼓鼓的壳背在身上，长脖子从壳边探出来。",
         "..o..g",
         ".oyo.g",
         ".ooo.g",
         ".ggggg", level=3),
    flat("whale", "喷水鲸", "animals", "蓝鲸翘起尾巴，头顶喷出一小股水花。",
         ".l....",
         "bbb..b",
         "bkbbbb",
         ".www..", level=3),
    flat("swan", "白天鹅", "animals", "橙色的嘴、弯曲的长颈和微微翘起的尾羽。",
         "ow....",
         ".w....",
         ".w...w",
         ".wwwww",
         "..www.", level=3),
    flat("camel", "双峰骆驼", "animals", "长脖子前伸，背上两座小山峰之间隔着一格。",
         "nt.....",
         ".t.....",
         ".t.n.n.",
         ".tttttt",
         ".n....n", level=3),
    model("turtle", "小海龟", "animals", "四只短脚托着方方的龟壳，脑袋从前面探出来。",
          [("...", "g.g", "...", "g.g"),
           (".g.", "GGG", "GtG", "GGG"),
           ("...", "...", ".G.")], (-1.2, -1.3, 1.1), 3),
    flat("octopus", "小章鱼", "animals", "两只深色眼睛看向前方，下面的触手之间留有空隙。",
         ".vvv.",
         ".kvk.",
         "vvvvv",
         "v.v.v"),

    flat("balloon", "热气球", "vehicles", "条纹气球下方悬着一只棕色小吊篮。",
         ".ryr.",
         "ryryr",
         ".ryr.",
         "..t..",
         ".nnn.", level=3),
    flat("tractor", "拖拉机", "vehicles", "高高的驾驶室、长车头，后轮比前轮宽一格。",
         "ggg..",
         "glg..",
         "ggggy",
         "kk..k", level=3),
    flat("tugboat", "小拖船", "vehicles", "白色船舱顶着短烟囱，船头和船尾向外伸出。",
         "..k...",
         ".rww..",
         "bbbbbb",
         ".rrrr."),
    model("racer", "方程式赛车", "vehicles", "窄窄的车身夹在四个轮子中间，前后各有一道横翼。",
          [("rrr", "krk", ".r.", "krk", ".r."),
           ("...", "...", ".l.", "...", "rrr")], (-0.9, -1.1, 1.6), 3),

    flat("umbrella", "弯柄雨伞", "fun", "宽伞面下垂着一根细伞柄，底端弯向左边。",
         "..y..",
         ".lbl.",
         "blblb",
         "..n..",
         "..n..",
         ".nn..", level=3),
    flat("crown", "宝石王冠", "fun", "王冠有三个尖，中间最高，正中镶着一颗红宝石。",
         "..y..",
         "y.y.y",
         "yyryy",
         "yyyyy"),
    flat("popsicle", "草莓冰棒", "fun", "草莓冰棒中间夹着一条牛奶芯，底下露出短短的木棒。",
         "ppp",
         "pwp",
         "pwp",
         "rrr",
         ".t.",
         ".t."),
    flat("mug", "热可可杯", "fun", "杯口冒着一缕热气，右边的杯把中间是空的。",
         ".s...",
         "ooooy",
         "oyo.y",
         "ooooy", level=3),
    flat("handbag", "手提包", "fun", "拱形提手下面留着空格，包盖中央有一颗金色搭扣。",
         ".nnn.",
         ".n.n.",
         "rryrr",
         "rrrrr"),
    model("sofa", "双人沙发", "fun", "两侧有扶手，靠背前面并排留着两个座位。",
          [("bllb", "bbbb"), ("b..b", "bllb")], (-0.9, -1.5, 1.35), 3),
]
