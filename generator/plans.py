"""
Age groups, themes and designs for magnetic pixel cubes (original builds only).
Coordinates: x to the right, y away from the viewer (front row y=0), z up; one unit = one cube.
Every step puts cubes down from above; validate_steps() checks overlap / one piece / placeable.
"""
from cubes import C, row

AGES = [
    {"id": "3-4", "name": "3–4 岁", "desc": "6–12 块，一步 1–2 块", "per_page": 6},
    {"id": "4-6", "name": "4–6 岁", "desc": "10–25 块，一步 2–4 块", "per_page": 8},
    {"id": "6+", "name": "6 岁以上", "desc": "大作品，几十块", "per_page": 8},
]

THEMES = [
    {"id": "nature", "name": "自然风景", "icon": "🌳", "desc": "大树、山坡、瀑布、火山、小岛"},
    {"id": "house", "name": "房屋建筑", "icon": "🏠", "desc": "小木屋、石塔、水井、城门、灯塔"},
    {"id": "adventure", "name": "冒险探险", "icon": "🗺️", "desc": "金字塔、矿洞、篝火、迷宫"},
    {"id": "animals", "name": "方块动物", "icon": "🐾", "desc": "小黄鸭、绵羊、小熊、乌龟、企鹅"},
    {"id": "vehicles", "name": "交通工具", "icon": "🚂", "desc": "小船、汽车、飞机、火车、火箭"},
]

SIZE = "磁力方块（边长约 3 cm，六个面都有磁铁）"

CAM_FRONT = (-0.75, -1.35, 0.95)   # front face + left side
CAM_SIDE = (-1.1, -1.2, 0.9)


def st(text, *cubes):
    out = []
    for c in cubes:
        out += c if isinstance(c, list) else [c]
    return {"text": text, "add": out}


MODELS = [
    # ================================================================ 自然风景
    dict(id="c-small-tree", theme="nature", name="小树", age="3-4", level=1, minutes=5,
         desc="原木树干，上面顶着一团绿绿的树叶。",
         tip="树叶挂在旁边时靠磁铁吸住，放的时候让它贴紧中间那块再松手。",
         steps=[
             st("原木方块放在桌上，做树干。", C(1, 1, 0, "log")),
             st("再放一块原木，树干长高了。", C(1, 1, 1, "log")),
             st("树叶方块放在树干上面。", C(1, 1, 2, "leaves")),
             st("左边、右边各吸一块树叶。", C(0, 1, 2, "leaves"), C(2, 1, 2, "leaves")),
             st("前面、后面各吸一块树叶。", C(1, 0, 2, "leaves"), C(1, 2, 2, "leaves")),
             st("最上面再放一块树叶，小树做好啦！", C(1, 1, 3, "leaves")),
         ]),

    dict(id="c-hill", theme="nature", name="小山坡", age="3-4", level=1, minutes=5,
         desc="中间高、两边低的小山坡，山顶长着青草。",
         tip="露在最上面的都用草地方块，埋在里面的用泥土方块。",
         steps=[
             st("两块草地方块隔开放，中间空三格。", C(0, 0, 0, "grass"), C(4, 0, 0, "grass")),
             st("中间放两块泥土方块。", C(1, 0, 0, "dirt"), C(2, 0, 0, "dirt")),
             st("再放一块泥土，把第一层填满。", C(3, 0, 0, "dirt")),
             st("第二层：左边草地，中间泥土，右边草地。", C(1, 0, 1, "grass"), C(2, 0, 1, "dirt")),
             st("第二层右边再放一块草地。", C(3, 0, 1, "grass")),
             st("山顶放一块草地方块，小山坡做好啦！", C(2, 0, 2, "grass")),
         ]),

    dict(id="c-mushroom", theme="nature", name="红蘑菇", age="3-4", level=1, minutes=4,
         desc="木头做的蘑菇杆，顶着一顶红红的大帽子。",
         tip="没有红砖方块，就用颜色鲜艳的方块做蘑菇帽。",
         cam=CAM_FRONT,
         steps=[
             st("两块原木叠起来，做蘑菇杆。", C(1, 0, 0, "log"), C(1, 0, 1, "log")),
             st("红砖方块放在杆子上面。", C(1, 0, 2, "brick")),
             st("左右两边各吸一块红砖，帽子变宽了。", C(0, 0, 2, "brick"), C(2, 0, 2, "brick")),
             st("最上面再放一块红砖，蘑菇做好啦！", C(1, 0, 3, "brick")),
         ]),

    dict(id="c-cactus", theme="nature", name="沙漠仙人掌", age="3-4", level=2, minutes=6,
         desc="沙地上长出的仙人掌，左右各伸出一只小手臂。",
         tip="两只手臂一高一低才好看。手臂靠磁铁吸在旁边。",
         cam=CAM_FRONT,
         steps=[
             st("三块沙子方块排成一排，做沙地。", row("sand", 0, 0, 0, 3)),
             st("中间放一块树叶方块，做仙人掌。", C(1, 0, 1, "leaves")),
             st("再往上叠两块树叶。", C(1, 0, 2, "leaves"), C(1, 0, 3, "leaves")),
             st("左边低一点吸一只手臂。", C(0, 0, 2, "leaves")),
             st("右边高一点吸一只手臂，仙人掌做好啦！", C(2, 0, 3, "leaves")),
         ]),

    dict(id="c-waterfall", theme="nature", name="山间瀑布", age="4-6", level=2, minutes=12,
         desc="石头山崖中间流下一条瀑布，落进下面的小水潭。",
         tip="瀑布那一列从上到下都用水方块，看起来水是一直流下来的。",
         cam=CAM_FRONT,
         steps=[
             st("前排放小水潭：沙子、水、沙子。", C(0, 0, 0, "sand"), C(1, 0, 0, "water"), C(2, 0, 0, "sand")),
             st("后排放山崖底：石头、水、石头。", C(0, 1, 0, "stone"), C(1, 1, 0, "water"), C(2, 1, 0, "stone")),
             st("后排第二层，同样是石头、水、石头。", C(0, 1, 1, "stone"), C(1, 1, 1, "water"), C(2, 1, 1, "stone")),
             st("后排第三层，再来一次石头、水、石头。", C(0, 1, 2, "stone"), C(1, 1, 2, "water"), C(2, 1, 2, "stone")),
             st("山顶：两边草地，中间还是水。", C(0, 1, 3, "grass"), C(1, 1, 3, "water"), C(2, 1, 3, "grass")),
             st("左边山顶放一块树叶做小树丛。", C(0, 1, 4, "leaves")),
         ]),

    dict(id="c-volcano", theme="nature", name="小火山", age="4-6", level=2, minutes=12,
         desc="石头堆成的小火山，山口冒出岩浆，还有岩浆从前面流下来。",
         tip="第一层是 3×3 的正方形，中间那块被盖住看不见，用什么方块都可以。",
         cam=CAM_FRONT,
         steps=[
             st("第一层前排：三块石头。", row("stone", 0, 0, 0, 3)),
             st("第一层中排：石头、岩浆、石头。", C(0, 1, 0, "stone"), C(1, 1, 0, "lava"), C(2, 1, 0, "stone")),
             st("第一层后排：三块石头。", row("stone", 0, 2, 0, 3)),
             st("第二层：左、右、后各放一块石头。", C(0, 1, 1, "stone"), C(2, 1, 1, "stone"), C(1, 2, 1, "stone")),
             st("第二层中间和前面放岩浆。", C(1, 1, 1, "lava"), C(1, 0, 1, "lava")),
             st("山口再冒一块岩浆，前面地上也流一块岩浆。", C(1, 1, 2, "lava"), C(1, -1, 0, "lava")),
         ]),

    dict(id="c-snow-mountain", theme="nature", name="雪山", age="4-6", level=2, minutes=12,
         desc="两边是草地，越往上石头越多，山顶盖着白白的雪。",
         tip="雪山有前后两排，搭每一层时先搭前排再搭后排。",
         cam=CAM_FRONT,
         steps=[
             st("第一层前排：草地、三块石头、草地。", C(0, 0, 0, "grass"), row("stone", 1, 0, 0, 3), C(4, 0, 0, "grass")),
             st("第一层后排也一样。", C(0, 1, 0, "grass"), row("stone", 1, 1, 0, 3), C(4, 1, 0, "grass")),
             st("第二层前排：雪、石头、雪。", C(1, 0, 1, "snow"), C(2, 0, 1, "stone"), C(3, 0, 1, "snow")),
             st("第二层后排也一样。", C(1, 1, 1, "snow"), C(2, 1, 1, "stone"), C(3, 1, 1, "snow")),
             st("山顶放两块雪，雪山做好啦！", C(2, 0, 2, "snow"), C(2, 1, 2, "snow")),
         ]),

    dict(id="c-island", theme="nature", name="椰子树小岛", age="4-6", level=3, minutes=15,
         desc="海水围着一座沙子小岛，岛上有一棵椰子树。",
         tip="先把一圈海水铺好，再填中间的沙子。",
         cam=CAM_FRONT,
         steps=[
             st("前排铺五块水。", row("water", 0, 0, 0, 5)),
             st("中排两头放水，中间三块沙子。", C(0, 1, 0, "water"), row("sand", 1, 1, 0, 3), C(4, 1, 0, "water")),
             st("后排铺五块水。", row("water", 0, 2, 0, 5)),
             st("沙子中间叠两块原木，做树干。", C(2, 1, 1, "log"), C(2, 1, 2, "log")),
             st("树干上放树叶，再往左右各吸一块。", C(2, 1, 3, "leaves"), C(1, 1, 3, "leaves"), C(3, 1, 3, "leaves")),
             st("前后也各吸一块树叶，椰子树做好啦！", C(2, 0, 3, "leaves"), C(2, 2, 3, "leaves")),
         ]),

    # ================================================================ 房屋建筑
    dict(id="c-hut", theme="house", name="小木屋", age="3-4", level=2, minutes=6,
         desc="木板墙、红屋顶，中间留着一扇门。",
         tip="门上面那块木板是挂在两边的木板之间的，用磁铁吸住。",
         cam=CAM_FRONT,
         steps=[
             st("两块木板隔开一格放，中间是门。", C(0, 0, 0, "planks"), C(2, 0, 0, "planks")),
             st("两边各叠一块木板。", C(0, 0, 1, "planks"), C(2, 0, 1, "planks")),
             st("门上面吸一块木板。", C(1, 0, 1, "planks")),
             st("屋顶放两块红砖。", C(0, 0, 2, "brick"), C(1, 0, 2, "brick")),
             st("屋顶右边再放一块红砖。", C(2, 0, 2, "brick")),
             st("最上面放一块红砖，小木屋做好啦！", C(1, 0, 3, "brick")),
         ]),

    dict(id="c-tower", theme="house", name="石头塔", age="3-4", level=1, minutes=5,
         desc="高高的碎石塔，中间有玻璃窗，顶上插着金色小旗。",
         tip="塔是两块宽的，每一层放两块。",
         cam=CAM_FRONT,
         steps=[
             st("两块碎石并排放。", C(0, 0, 0, "cobble"), C(1, 0, 0, "cobble")),
             st("第二层：碎石和玻璃窗。", C(0, 0, 1, "cobble"), C(1, 0, 1, "glass")),
             st("第三层：两块碎石。", C(0, 0, 2, "cobble"), C(1, 0, 2, "cobble")),
             st("塔顶左边放碎石，右边放金块小旗。", C(0, 0, 3, "cobble"), C(1, 0, 3, "gold")),
         ]),

    dict(id="c-well", theme="house", name="小水井", age="3-4", level=2, minutes=6,
         desc="一圈碎石围着中间的一汪清水。",
         tip="先放中间的水，再一块一块围上碎石。",
         steps=[
             st("水方块放在中间。", C(1, 1, 0, "water")),
             st("前面吸两块碎石。", C(0, 0, 0, "cobble"), C(1, 0, 0, "cobble")),
             st("前面右角再放一块。", C(2, 0, 0, "cobble")),
             st("左边和右边各一块。", C(0, 1, 0, "cobble"), C(2, 1, 0, "cobble")),
             st("后面放两块。", C(0, 2, 0, "cobble"), C(1, 2, 0, "cobble")),
             st("后面右角最后一块，水井做好啦！", C(2, 2, 0, "cobble")),
         ]),

    dict(id="c-bridge", theme="house", name="小河木桥", age="3-4", level=1, minutes=5,
         desc="一条小河从两块草地中间流过，上面架着木桥。",
         tip="木桥的四块木板要排成一条直线。",
         steps=[
             st("两块草地隔开放，中间空两格。", C(0, 0, 0, "grass"), C(3, 0, 0, "grass")),
             st("中间放两块水，做小河。", C(1, 0, 0, "water"), C(2, 0, 0, "water")),
             st("左边放两块木板。", C(0, 0, 1, "planks"), C(1, 0, 1, "planks")),
             st("右边放两块木板，木桥做好啦！", C(2, 0, 1, "planks"), C(3, 0, 1, "planks")),
         ]),

    dict(id="c-brick-house", theme="house", name="红砖房子", age="4-6", level=3, minutes=15,
         desc="两层高的红砖房，前面有门和两扇玻璃窗，木板屋顶上还有烟囱。",
         tip="房子有前后两排。门那一格空着不放，上面的窗户靠两边吸住。",
         cam=CAM_FRONT,
         steps=[
             st("后排放三块红砖。", row("brick", 0, 1, 0, 3)),
             st("前排两边各放一块红砖，中间留门。", C(0, 0, 0, "brick"), C(2, 0, 0, "brick")),
             st("后排第二层放三块红砖。", row("brick", 0, 1, 1, 3)),
             st("前排第二层：玻璃、红砖、玻璃。", C(0, 0, 1, "glass"), C(1, 0, 1, "brick"), C(2, 0, 1, "glass")),
             st("屋顶后排放三块木板。", row("planks", 0, 1, 2, 3)),
             st("屋顶前排放三块木板。", row("planks", 0, 0, 2, 3)),
             st("右后角放一块红砖做烟囱，房子做好啦！", C(2, 1, 3, "brick")),
         ]),

    dict(id="c-castle-gate", theme="house", name="城门", age="4-6", level=3, minutes=15,
         desc="五块宽的碎石城墙，中间是大门洞，顶上有城垛和金色旗子。",
         tip="门洞两格高，最上面横过去的那块碎石靠两边的磁铁吸住。",
         cam=CAM_FRONT,
         steps=[
             st("左边两块、右边两块碎石，中间空一格。", row("cobble", 0, 0, 0, 2), row("cobble", 3, 0, 0, 2)),
             st("第二层也一样，中间空着。", row("cobble", 0, 0, 1, 2), row("cobble", 3, 0, 1, 2)),
             st("第三层先放两边的四块。", row("cobble", 0, 0, 2, 2), row("cobble", 3, 0, 2, 2)),
             st("门洞上面吸一块碎石，把城墙连起来。", C(2, 0, 2, "cobble")),
             st("城墙顶上隔一格放一块，做城垛。", C(0, 0, 3, "cobble"), C(2, 0, 3, "cobble"), C(4, 0, 3, "cobble")),
             st("两头的城垛上放金块旗子，城门做好啦！", C(0, 0, 4, "gold"), C(4, 0, 4, "gold")),
         ]),

    dict(id="c-lighthouse", theme="house", name="海边灯塔", age="4-6", level=2, minutes=12,
         desc="红白条纹的高灯塔，顶上有闪亮的金色灯。",
         tip="灯塔是 2×2 的，每一层放四块。红白一层隔一层，像真的灯塔。",
         cam=CAM_FRONT,
         steps=[
             st("四块石头拼成正方形，做底座。", C(0, 0, 0, "stone"), C(1, 0, 0, "stone"), C(0, 1, 0, "stone"), C(1, 1, 0, "stone")),
             st("第二层四块雪块（白色）。", C(0, 0, 1, "snow"), C(1, 0, 1, "snow"), C(0, 1, 1, "snow"), C(1, 1, 1, "snow")),
             st("第三层四块红砖。", C(0, 0, 2, "brick"), C(1, 0, 2, "brick"), C(0, 1, 2, "brick"), C(1, 1, 2, "brick")),
             st("第四层：金块和玻璃交叉着放，这是灯。", C(0, 0, 3, "gold"), C(1, 0, 3, "glass"), C(0, 1, 3, "glass"), C(1, 1, 3, "gold")),
             st("塔顶放四块红砖，灯塔做好啦！", C(0, 0, 4, "brick"), C(1, 0, 4, "brick"), C(0, 1, 4, "brick"), C(1, 1, 4, "brick")),
         ]),

    dict(id="c-pavilion", theme="house", name="木头凉亭", age="4-6", level=3, minutes=15,
         desc="四根原木柱子撑起一个木板屋顶，下面可以放小人乘凉。",
         tip="屋顶边上的木板吸在柱子上，中间那块最后放，靠四周吸住。",
         steps=[
             st("四个角各放一块原木。", C(0, 0, 0, "log"), C(2, 0, 0, "log"), C(0, 2, 0, "log"), C(2, 2, 0, "log")),
             st("每根柱子再叠一块原木。", C(0, 0, 1, "log"), C(2, 0, 1, "log"), C(0, 2, 1, "log"), C(2, 2, 1, "log")),
             st("柱子顶上各放一块木板。", C(0, 0, 2, "planks"), C(2, 0, 2, "planks"), C(0, 2, 2, "planks"), C(2, 2, 2, "planks")),
             st("四条边的中间各吸一块木板。", C(1, 0, 2, "planks"), C(0, 1, 2, "planks"), C(2, 1, 2, "planks"), C(1, 2, 2, "planks")),
             st("屋顶正中间放木板，再在上面放一块原木做尖顶。", C(1, 1, 2, "planks"), C(1, 1, 3, "log")),
         ]),

    # ================================================================ 冒险探险
    dict(id="c-pyramid", theme="adventure", name="沙漠金字塔", age="3-4", level=1, minutes=6,
         desc="一层比一层窄的沙子金字塔，塔尖藏着一块金子。",
         tip="每往上一层，两头各少一块。",
         cam=CAM_FRONT,
         steps=[
             st("三块沙子排成一排。", row("sand", 1, 0, 0, 3)),
             st("两头各加一块沙子，底层有五块了。", C(0, 0, 0, "sand"), C(4, 0, 0, "sand")),
             st("第二层放两块沙子。", C(1, 0, 1, "sand"), C(2, 0, 1, "sand")),
             st("第二层再放一块。", C(3, 0, 1, "sand")),
             st("塔尖放金块，金字塔做好啦！", C(2, 0, 2, "gold")),
         ]),

    dict(id="c-gold-cave", theme="adventure", name="金矿洞", age="3-4", level=2, minutes=6,
         desc="石头拱门的小矿洞，洞口地上闪着一块金子。",
         tip="先放金块，再盖拱顶。中间的拱顶方块靠两边吸住。",
         cam=CAM_FRONT,
         steps=[
             st("左石头、中间金块、右石头。", C(0, 0, 0, "stone"), C(1, 0, 0, "gold"), C(2, 0, 0, "stone")),
             st("两边各叠一块石头。", C(0, 0, 1, "stone"), C(2, 0, 1, "stone")),
             st("两边再各叠一块石头。", C(0, 0, 2, "stone"), C(2, 0, 2, "stone")),
             st("中间吸一块石头，拱门合上，矿洞做好啦！", C(1, 0, 2, "stone")),
         ]),

    dict(id="c-campfire", theme="adventure", name="篝火", age="3-4", level=1, minutes=4,
         desc="四根原木围成十字，中间燃着岩浆火苗。",
         tip="原木的位置像加号：前、后、左、右。",
         steps=[
             st("岩浆方块放在中间。", C(1, 1, 0, "lava")),
             st("左右各吸一块原木。", C(0, 1, 0, "log"), C(2, 1, 0, "log")),
             st("前后各吸一块原木。", C(1, 0, 0, "log"), C(1, 2, 0, "log")),
             st("火苗往上再放一块岩浆，篝火点着啦！", C(1, 1, 1, "lava")),
         ]),

    dict(id="c-mine", theme="adventure", name="山洞隧道", age="4-6", level=3, minutes=15,
         desc="长着青草的小山，中间穿过一条隧道，石壁里藏着两块金矿。",
         tip="隧道那一列第一层空着，第二层的石头靠两边吸住，能从前面一直看到后面。",
         cam=CAM_FRONT,
         steps=[
             st("前排：左右两块石头，中间留隧道口。", C(0, 0, 0, "stone"), C(2, 0, 0, "stone")),
             st("后排：左边石头，右边金矿。", C(0, 1, 0, "stone"), C(2, 1, 0, "gold")),
             st("第二层两边：左前金矿、其余三块石头。", C(0, 0, 1, "gold"), C(0, 1, 1, "stone"), C(2, 0, 1, "stone"), C(2, 1, 1, "stone")),
             st("隧道顶上前后各吸一块石头。", C(1, 0, 1, "stone"), C(1, 1, 1, "stone")),
             st("山顶后排铺三块草地。", row("grass", 0, 1, 2, 3)),
             st("山顶前排铺三块草地，山洞做好啦！", row("grass", 0, 0, 2, 3)),
         ]),

    dict(id="c-lava-bridge", theme="adventure", name="岩浆石桥", age="4-6", level=3, minutes=15,
         desc="碎石围住一池岩浆，一座木板桥从前面跨到后面。",
         tip="桥的三块木板第一块放在前面的碎石上，最后一块放在后面的碎石上，中间那块悬在岩浆上面。",
         steps=[
             st("中间一排放三块岩浆。", row("lava", 1, 1, 0, 3)),
             st("岩浆两头各放一块碎石。", C(0, 1, 0, "cobble"), C(4, 1, 0, "cobble")),
             st("前排铺五块碎石。", row("cobble", 0, 0, 0, 5)),
             st("后排铺五块碎石。", row("cobble", 0, 2, 0, 5)),
             st("在正中间搭木板桥：前、中、后三块。", C(2, 0, 1, "planks"), C(2, 1, 1, "planks"), C(2, 2, 1, "planks")),
         ]),

    dict(id="c-maze", theme="adventure", name="树叶迷宫", age="4-6", level=3, minutes=15,
         desc="树叶墙围成的小迷宫，从前面的入口走进去，找到中间的金子。",
         tip="搭好以后，用手指从入口走一走，看能不能找到金块。",
         steps=[
             st("左边一整列放五块树叶。", row("leaves", 0, 0, 0, 5, "y")),
             st("右边一整列也放五块。", row("leaves", 4, 0, 0, 5, "y")),
             st("后面一排补上三块。", row("leaves", 1, 4, 0, 3)),
             st("前面入口右边放两块。", C(2, 0, 0, "leaves"), C(3, 0, 0, "leaves")),
             st("中间横着放两块，挡住一条路。", C(2, 2, 0, "leaves"), C(3, 2, 0, "leaves")),
             st("金块放在里面，迷宫做好啦！", C(3, 3, 0, "gold")),
         ]),

    # ================================================================ 方块动物
    dict(id="c-duck", theme="animals", name="游泳的小黄鸭", age="3-4", level=2, minutes=6,
         desc="水面上浮着金黄色的小鸭子，有橙色的嘴巴和翘起的尾巴。",
         tip="嘴巴吸在头的左边，尾巴吸在身体右边上面。",
         cam=CAM_SIDE,
         steps=[
             st("四块水排成一排。", row("water", 0, 0, 0, 4)),
             st("水上放两块金块，做身体。", C(1, 0, 1, "gold"), C(2, 0, 1, "gold")),
             st("身体右边再放一块金块。", C(3, 0, 1, "gold")),
             st("身体左边上面放一块金块，做头。", C(1, 0, 2, "gold")),
             st("头的左边吸一块岩浆，做嘴巴。", C(0, 0, 2, "lava")),
             st("身体右边上面放一块金块，做尾巴。嘎嘎！", C(3, 0, 2, "gold")),
         ]),

    dict(id="c-sheep", theme="animals", name="小绵羊", age="3-4", level=2, minutes=5,
         desc="白白的羊毛身体，灰色的腿和脑袋。",
         tip="头吸在羊毛的左边，悬在半空，要贴紧再松手。",
         cam=CAM_SIDE,
         steps=[
             st("两块石头隔开一格放，做腿。", C(0, 0, 0, "stone"), C(2, 0, 0, "stone")),
             st("腿上放两块雪块，做身体。", C(0, 0, 1, "snow"), C(1, 0, 1, "snow")),
             st("身体右边再放一块雪块。", C(2, 0, 1, "snow")),
             st("身体左边上面放一块雪块。", C(0, 0, 2, "snow")),
             st("左边吸一块石头，做头。咩～", C(-1, 0, 2, "stone")),
         ]),

    dict(id="c-bear", theme="animals", name="小棕熊", age="3-4", level=2, minutes=6,
         desc="站着的小棕熊，有圆圆的耳朵和米色的脸。",
         tip="脸在头的正中间，用沙子方块。",
         cam=CAM_FRONT,
         steps=[
             st("两块泥土隔开一格放，做两条腿。", C(0, 0, 0, "dirt"), C(2, 0, 0, "dirt")),
             st("腿上放两块泥土。", C(0, 0, 1, "dirt"), C(2, 0, 1, "dirt")),
             st("中间吸一块泥土，身体连起来了。", C(1, 0, 1, "dirt")),
             st("头：泥土、沙子脸、泥土。", C(0, 0, 2, "dirt"), C(1, 0, 2, "sand"), C(2, 0, 2, "dirt")),
             st("两边放耳朵，小熊做好啦！", C(0, 0, 3, "dirt"), C(2, 0, 3, "dirt")),
         ]),

    dict(id="c-turtle", theme="animals", name="大乌龟", age="4-6", level=3, minutes=15,
         desc="四条腿撑着绿色的大龟壳，头和尾巴从前后探出来。",
         tip="龟壳是 3×3 的，先放四个角（在腿上），再放四边，最后放中间。",
         steps=[
             st("四个角各放一块泥土，做四条腿。", C(0, 0, 0, "dirt"), C(2, 0, 0, "dirt"), C(0, 2, 0, "dirt"), C(2, 2, 0, "dirt")),
             st("腿上各放一块树叶，龟壳的四个角。", C(0, 0, 1, "leaves"), C(2, 0, 1, "leaves"), C(0, 2, 1, "leaves"), C(2, 2, 1, "leaves")),
             st("四条边的中间各吸一块树叶。", C(1, 0, 1, "leaves"), C(0, 1, 1, "leaves"), C(2, 1, 1, "leaves"), C(1, 2, 1, "leaves")),
             st("中间放树叶，再在上面放一块，龟壳鼓起来了。", C(1, 1, 1, "leaves"), C(1, 1, 2, "leaves")),
             st("前面吸沙子做头，后面吸泥土做尾巴。", C(1, -1, 1, "sand"), C(1, 3, 1, "dirt")),
         ]),

    dict(id="c-giraffe", theme="animals", name="长颈鹿", age="4-6", level=2, minutes=12,
         desc="金色和沙色花纹的长颈鹿，长长的脖子，脑袋伸向前面。",
         tip="腿要两块高，身体放在四块腿上。花纹是金块和沙子一块隔一块。",
         cam=CAM_SIDE,
         steps=[
             st("两块沙子隔开一格放，做前腿和后腿。", C(0, 0, 0, "sand"), C(2, 0, 0, "sand")),
             st("每条腿再叠一块金块。", C(0, 0, 1, "gold"), C(2, 0, 1, "gold")),
             st("身体：沙子、金块、沙子。", C(0, 0, 2, "sand"), C(1, 0, 2, "gold"), C(2, 0, 2, "sand")),
             st("前面往上叠脖子：金块、沙子。", C(0, 0, 3, "gold"), C(0, 0, 4, "sand")),
             st("脖子上放金块做头，左边吸一块沙子做嘴巴。", C(0, 0, 5, "gold"), C(-1, 0, 5, "sand")),
             st("身体后面上方吸一块泥土，做尾巴。", C(3, 0, 2, "dirt")),
         ]),

    dict(id="c-penguin", theme="animals", name="小企鹅", age="4-6", level=2, minutes=10,
         desc="黑白相间的小企鹅，白肚皮、金色的脚和小嘴巴。",
         tip="白肚皮在正中间，两边是灰色的翅膀。",
         cam=CAM_FRONT,
         steps=[
             st("两块金块隔开一格放，做脚。", C(0, 0, 0, "gold"), C(2, 0, 0, "gold")),
             st("脚上放两块石头，做翅膀。", C(0, 0, 1, "stone"), C(2, 0, 1, "stone")),
             st("中间吸一块雪块，做白肚皮。", C(1, 0, 1, "snow")),
             st("第二层：石头、雪块、石头。", C(0, 0, 2, "stone"), C(1, 0, 2, "snow"), C(2, 0, 2, "stone")),
             st("头：三块石头。", row("stone", 0, 0, 3, 3)),
             st("头的正前面吸一块金块，做嘴巴。", C(1, -1, 3, "gold")),
         ]),

    # ================================================================ 交通工具
    dict(id="c-boat", theme="vehicles", name="小帆船", age="3-4", level=2, minutes=6,
         desc="木板船在水上航行，原木桅杆挂着一面白帆。",
         tip="帆吸在桅杆的右边。",
         cam=CAM_SIDE,
         steps=[
             st("四块水排成一排。", row("water", 0, 0, 0, 4)),
             st("水上放两块木板。", C(0, 0, 1, "planks"), C(1, 0, 1, "planks")),
             st("再放两块木板，船身做好了。", C(2, 0, 1, "planks"), C(3, 0, 1, "planks")),
             st("船上叠两块原木，做桅杆。", C(1, 0, 2, "log"), C(1, 0, 3, "log")),
             st("桅杆右边吸一块雪块，做帆。出发！", C(2, 0, 3, "snow")),
         ]),

    dict(id="c-car", theme="vehicles", name="红色小汽车", age="3-4", level=1, minutes=5,
         desc="石头轮子、红砖车身，还有玻璃车窗。",
         tip="两个轮子之间空两格，车身靠磁铁吸住。",
         cam=CAM_SIDE,
         steps=[
             st("两块石头隔开两格放，做轮子。", C(0, 0, 0, "stone"), C(3, 0, 0, "stone")),
             st("轮子上各放一块红砖。", C(0, 0, 1, "brick"), C(3, 0, 1, "brick")),
             st("中间吸两块红砖，车身连起来了。", C(1, 0, 1, "brick"), C(2, 0, 1, "brick")),
             st("上面放玻璃车窗和红砖车顶。滴滴！", C(1, 0, 2, "glass"), C(2, 0, 2, "brick")),
         ]),

    dict(id="c-plane", theme="vehicles", name="白色小飞机", age="3-4", level=2, minutes=6,
         desc="白色机身，两边伸出机翼，尾巴翘起来，下面有一个轮子。",
         tip="机翼吸在机身的前后两边。",
         cam=CAM_SIDE,
         steps=[
             st("一块石头放在桌上，做轮子。", C(1, 0, 0, "stone")),
             st("轮子上放雪块，再往左右各吸一块。", C(1, 0, 1, "snow"), C(0, 0, 1, "snow"), C(2, 0, 1, "snow")),
             st("最右边再吸一块，机身变长了。", C(3, 0, 1, "snow")),
             st("机身两边吸两块雪块，做机翼。", C(1, -1, 1, "snow"), C(1, 1, 1, "snow")),
             st("前面放玻璃驾驶舱，后面放尾翼。起飞！", C(0, 0, 2, "glass"), C(3, 0, 2, "snow")),
         ]),

    dict(id="c-train", theme="vehicles", name="蒸汽小火车", age="4-6", level=3, minutes=15,
         desc="红砖火车头拖着一节运金子的木板车厢。",
         tip="两节车厢中间用一块原木连起来。",
         cam=CAM_SIDE,
         steps=[
             st("三块石头排成一排，做火车头的底盘。", row("stone", 0, 0, 0, 3)),
             st("右边放一块原木连接，再放三块石头做车厢底盘。", C(3, 0, 0, "log"), row("stone", 4, 0, 0, 3)),
             st("火车头放三块红砖。", row("brick", 0, 0, 1, 3)),
             st("车厢放三块木板。", row("planks", 4, 0, 1, 3)),
             st("火车头前面放原木烟囱，后面放玻璃驾驶室。", C(0, 0, 2, "log"), C(2, 0, 2, "glass")),
             st("驾驶室上放红砖车顶，车厢里装一块金子。呜呜！", C(2, 0, 3, "brick"), C(5, 0, 2, "gold")),
         ]),

    dict(id="c-rocket", theme="vehicles", name="小火箭", age="4-6", level=2, minutes=10,
         desc="白色的火箭，两边有尾翼，下面喷着火焰，顶上是红色的尖头。",
         tip="火焰在两片尾翼中间，先放火焰再放尾翼。",
         cam=CAM_FRONT,
         steps=[
             st("中间放岩浆火焰，两边放石头尾翼。", C(1, 0, 0, "lava"), C(0, 0, 0, "stone"), C(2, 0, 0, "stone")),
             st("第二层放三块雪块。", row("snow", 0, 0, 1, 3)),
             st("中间往上放雪块和玻璃窗。", C(1, 0, 2, "snow"), C(1, 0, 3, "glass")),
             st("再放一块雪块，顶上放红砖尖头。发射！", C(1, 0, 4, "snow"), C(1, 0, 5, "brick")),
         ]),

    dict(id="c-bus", theme="vehicles", name="黄色大巴车", age="4-6", level=2, minutes=12,
         desc="长长的金色大巴，车身中间一排玻璃窗。",
         tip="大巴是五块长的。轮子只放两头，中间车身靠磁铁吸住。",
         cam=CAM_SIDE,
         steps=[
             st("两块石头隔开三格放，做轮子。", C(0, 0, 0, "stone"), C(4, 0, 0, "stone")),
             st("轮子上各放一块金块。", C(0, 0, 1, "gold"), C(4, 0, 1, "gold")),
             st("中间吸三块金块，车身连起来了。", row("gold", 1, 0, 1, 3)),
             st("第二层：金块，三块玻璃窗，金块。", C(0, 0, 2, "gold"), row("glass", 1, 0, 2, 3), C(4, 0, 2, "gold")),
             st("车顶放五块金块。嘀嘀，上车啦！", row("gold", 0, 0, 3, 5)),
         ]),
]

ids = [m["id"] for m in MODELS]
assert len(ids) == len(set(ids)), "duplicate plan id"
