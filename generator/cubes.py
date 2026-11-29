"""
Magnetic pixel cubes (about 3 cm, magnets on all six faces): geometry, validation and rendering.

Grid: x, y, z in cube units. Every cube is one material with an 8x8 pixel texture per face
(own procedural textures: generic materials, not copied from any game).
  C(x, y, z, mat)            one cube
  row(mat, x, y, z, n, axis) n cubes in a line ('x', 'y' or 'z')
Validation: no overlap, z >= 0, every group of cubes stands on the table during the build,
the finished model is one piece, and a new cube can be put down from above (nothing already sits above it).
"""
import numpy as np
import vtk
from PIL import Image
from render import Scene as _Scene, CAM

E = 30.0          # cube edge (mm)
GAP = 0.7         # visual gap between neighbours
N = 8             # texture pixels per face edge

MATS = {  # id -> zh name
    "grass": "草地", "dirt": "泥土", "stone": "石头", "cobble": "碎石", "log": "原木", "planks": "木板",
    "leaves": "树叶", "sand": "沙子", "water": "水", "glass": "玻璃", "brick": "红砖", "snow": "雪块",
    "lava": "岩浆", "gold": "金块",
}
ORDER = list(MATS)


def full_name(mat):
    n = MATS[mat]
    return n if n.endswith("块") else n + "方块"

# ------------------------------------------------------------------ textures
PAL = {
    "grass": [(96, 160, 54), (110, 176, 62), (82, 142, 46), (122, 186, 72)],
    "dirt": [(134, 96, 67), (121, 85, 58), (150, 108, 76), (106, 76, 50)],
    "stone": [(126, 126, 126), (116, 116, 116), (138, 138, 138), (104, 104, 104)],
    "bark": [(104, 82, 52), (86, 67, 41), (120, 96, 62), (94, 74, 46)],
    "leaves": [(52, 112, 36), (70, 136, 46), (42, 92, 30), (86, 152, 56)],
    "sand": [(220, 208, 164), (211, 197, 151), (229, 217, 174), (204, 189, 142)],
    "water": [(46, 92, 202), (60, 112, 216), (36, 76, 182), (82, 132, 226)],
    "snow": [(242, 248, 252), (230, 239, 246), (250, 252, 255), (222, 232, 241)],
    "lava": [(232, 102, 22), (250, 150, 32), (255, 204, 64), (202, 62, 12)],
}


def _noise(rng, pal, w=(4, 3, 2, 1)):
    p = np.array(w, float); p /= p.sum()
    idx = rng.choice(len(pal), size=(N, N), p=p)
    return np.array(pal, np.uint8)[idx]


def texture(mat, face):
    """face: 'top', 'bottom' or 'side' -> (8, 8, 3) uint8, row 0 = top edge of a side face"""
    rng = np.random.default_rng(ORDER.index(mat) * 7 + ("top", "bottom", "side").index(face))
    if mat == "grass":
        if face == "top":
            return _noise(rng, PAL["grass"])
        t = _noise(rng, PAL["dirt"])
        if face == "side":
            g = _noise(rng, PAL["grass"])
            t[:2] = g[:2]
            for c in range(N):
                if rng.random() < 0.55:
                    t[2, c] = g[2, c]
                    if rng.random() < 0.3:
                        t[3, c] = g[3, c]
        return t
    if mat == "dirt":
        t = _noise(rng, PAL["dirt"])
        for _ in range(3):
            t[rng.integers(N), rng.integers(N)] = (140, 136, 130)
        return t
    if mat == "stone":
        t = _noise(rng, PAL["stone"], (5, 3, 2, 1))
        for _ in range(3):
            r, c = rng.integers(N), rng.integers(N - 2)
            t[r, c:c + 3] = (96, 96, 96)
        return t
    if mat == "cobble":
        m = ["0001.000", "0001.010", "...1....", "1100.011", "1101.011", "....1...", "0110.000", "0110.100"]
        lite = [(150, 150, 150), (162, 162, 162), (138, 138, 138)]
        t = np.zeros((N, N, 3), np.uint8)
        for r in range(N):
            for c in range(N):
                ch = m[r][c]
                t[r, c] = (84, 84, 84) if ch == "." else lite[(int(ch) + r // 3 + c // 4) % 3]
        return t
    if mat == "log":
        if face == "side":
            t = np.zeros((N, N, 3), np.uint8)
            cols = rng.choice(4, N, p=[0.35, 0.3, 0.2, 0.15])
            for c in range(N):
                t[:, c] = PAL["bark"][cols[c]]
            for _ in range(4):
                t[rng.integers(N), rng.integers(N)] = (72, 56, 34)
            return t
        t = np.zeros((N, N, 3), np.uint8)
        for r in range(N):
            for c in range(N):
                d = max(abs(r - 3.5), abs(c - 3.5))
                t[r, c] = (104, 82, 52) if d > 3 else (176, 140, 88) if d < 1 else (150, 116, 70) if d < 2 else (190, 154, 100)
        return t
    if mat == "planks":
        base = [(176, 140, 88), (166, 130, 80), (186, 150, 96)]
        t = np.zeros((N, N, 3), np.uint8)
        for r in range(N):
            for c in range(N):
                t[r, c] = base[rng.integers(3)] if rng.random() < 0.35 else base[(r // 4)]
        t[3] = t[7] = (120, 90, 52)
        t[0:3, 2] = (132, 100, 60); t[4:7, 6] = (132, 100, 60)
        return t
    if mat == "leaves":
        t = _noise(rng, PAL["leaves"])
        for _ in range(5):
            t[rng.integers(N), rng.integers(N)] = (30, 66, 22)
        return t
    if mat == "sand":
        return _noise(rng, PAL["sand"])
    if mat == "water":
        t = _noise(rng, PAL["water"], (5, 3, 2, 0.6))
        for r in (1, 5):
            for c in range(N):
                if (c + r) % 4 < 2:
                    t[r, c] = (110, 160, 236)
        return t
    if mat == "glass":
        t = np.full((N, N, 3), (182, 224, 238), np.uint8)
        t[0, :] = t[-1, :] = t[:, 0] = t[:, -1] = (238, 248, 252)
        for i in range(2, 5):
            t[i, 6 - i] = (250, 254, 255)
        t[5, 5] = t[4, 6] = (250, 254, 255)
        return t
    if mat == "brick":
        t = np.zeros((N, N, 3), np.uint8)
        reds = [(158, 72, 56), (146, 64, 50), (170, 82, 62)]
        for r in range(N):
            for c in range(N):
                t[r, c] = reds[(r // 4 * 2 + (c + (r // 4) * 4) // 4) % 3]
        t[3] = t[7] = (204, 194, 182)
        t[0:3, 3] = (204, 194, 182); t[4:7, 7] = (204, 194, 182)
        return t
    if mat == "snow":
        return _noise(rng, PAL["snow"], (5, 3, 2, 1))
    if mat == "lava":
        t = _noise(rng, PAL["lava"], (4, 3, 1.5, 1.5))
        return t
    if mat == "gold":
        t = np.full((N, N, 3), (246, 204, 58), np.uint8)
        t[0, :] = t[:, 0] = (255, 238, 130)
        t[-1, :] = t[:, -1] = (206, 152, 28)
        t[2, 2:4] = t[3, 2] = (255, 246, 170)
        t[5, 4:6] = (226, 176, 40)
        return t
    raise KeyError(mat)


# ------------------------------------------------------------------ parts
class Cube:
    kind = "cube"

    def __init__(self, x, y, z, mat):
        if mat not in MATS:
            raise ValueError("unknown material " + mat)
        self.x, self.y, self.z, self.mat = x, y, z, mat

    def key(self): return ("cube", self.mat)
    def name(self): return full_name(self.mat)
    def pos(self): return (self.x, self.y, self.z)


def C(x, y, z, mat): return Cube(x, y, z, mat)


def row(mat, x, y, z, n, axis="x"):
    d = {"x": (1, 0, 0), "y": (0, 1, 0), "z": (0, 0, 1)}[axis]
    return [Cube(x + d[0] * i, y + d[1] * i, z + d[2] * i, mat) for i in range(n)]


def flat_list(items):
    out = []
    for it in items:
        if isinstance(it, (list, tuple)):
            out += flat_list(it)
        else:
            out.append(it)
    return out


NB = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]


def _components(cells):
    cells, comps = set(cells), []
    while cells:
        start = cells.pop(); comp, todo = {start}, [start]
        while todo:
            x, y, z = todo.pop()
            for dx, dy, dz in NB:
                q = (x + dx, y + dy, z + dz)
                if q in cells:
                    cells.discard(q); comp.add(q); todo.append(q)
        comps.append(comp)
    return comps


def validate_steps(steps):
    placed = {}
    for si, s in enumerate(steps, 1):
        if not s["add"]:
            raise ValueError(f"step {si} adds nothing")
        for c in s["add"]:
            k = c.pos()
            if c.z < 0:
                raise ValueError(f"step {si}: cube below the table at {k}")
            if k in placed:
                raise ValueError(f"step {si}: overlap at {k}")
            above = [p for p in placed if p[0] == c.x and p[1] == c.y and p[2] > c.z]
            if above:
                raise ValueError(f"step {si}: cube at {k} is under an already placed cube {above[0]}")
            placed[k] = c
        for comp in _components(placed):
            if not any(k[2] == 0 for k in comp):        # every group stands on the table
                raise ValueError(f"after step {si} cubes {sorted(comp)} float in the air")
    if len(_components(placed)) != 1:
        raise ValueError("finished model is not one piece")
    return list(placed.values())


# ------------------------------------------------------------------ geometry
FACES = {  # name, origin corner, u axis (columns), v axis (rows, downwards for sides), normal
    "+z": ("top", (0, 0, 1), (1, 0, 0), (0, 1, 0)),
    "-z": ("bottom", (0, 0, 0), (1, 0, 0), (0, 1, 0)),
    "-y": ("side", (0, 0, 1), (1, 0, 0), (0, 0, -1)),
    "+y": ("side", (1, 1, 1), (-1, 0, 0), (0, 0, -1)),
    "-x": ("side", (0, 1, 1), (0, -1, 0), (0, 0, -1)),
    "+x": ("side", (1, 0, 1), (0, 1, 0), (0, 0, -1)),
}
NORMAL = {"+z": (0, 0, 1), "-z": (0, 0, -1), "-y": (0, -1, 0), "+y": (0, 1, 0), "-x": (-1, 0, 0), "+x": (1, 0, 0)}
_TEX = {}


def _tex(mat, face):
    k = (mat, face)
    if k not in _TEX:
        _TEX[k] = texture(mat, face)
    return _TEX[k]


def cube_polys(c, offset=(0, 0, 0), hide=()):
    """textured faces of one cube -> (vtkPolyData with cell colours, outline vtkPolyData)"""
    o = np.array([c.x * E + offset[0], c.y * E + offset[1], c.z * E + offset[2]]) + GAP
    s = E - 2 * GAP
    pts, polys, cols = vtk.vtkPoints(), vtk.vtkCellArray(), vtk.vtkUnsignedCharArray()
    cols.SetNumberOfComponents(3); cols.SetName("rgb")
    nrm = vtk.vtkFloatArray(); nrm.SetNumberOfComponents(3); nrm.SetName("n")
    for fk, (kind, org, u, v) in FACES.items():
        if fk in hide:
            continue
        t = _tex(c.mat, kind)
        org, u, v = np.array(org, float) * s + o, np.array(u, float) * s / N, np.array(v, float) * s / N
        n = np.array(NORMAL[fk], float)
        for r in range(N):
            for q in range(N):
                corners = [org + u * q + v * r, org + u * (q + 1) + v * r,
                           org + u * (q + 1) + v * (r + 1), org + u * q + v * (r + 1)]
                if fk != "+z":                      # u x v points inwards on these faces
                    corners = corners[::-1]
                base = pts.GetNumberOfPoints()
                for p in corners:
                    pts.InsertNextPoint(*p)
                    cols.InsertNextTuple3(*[int(x) for x in t[r, q]])
                    nrm.InsertNextTuple3(*n)
                polys.InsertNextCell(4, [base, base + 1, base + 2, base + 3])
    pd = vtk.vtkPolyData(); pd.SetPoints(pts); pd.SetPolys(polys)
    pd.GetPointData().SetScalars(cols); pd.GetPointData().SetNormals(nrm)
    src = vtk.vtkCubeSource(); src.SetBounds(o[0], o[0] + s, o[1], o[1] + s, o[2], o[2] + s)
    fe = vtk.vtkFeatureEdges(); fe.SetInputConnection(src.GetOutputPort())
    fe.BoundaryEdgesOn(); fe.FeatureEdgesOff(); fe.ManifoldEdgesOff(); fe.NonManifoldEdgesOff(); fe.SetFeatureAngle(30); fe.ColoringOff(); fe.Update()
    ol = vtk.vtkPolyData(); ol.DeepCopy(fe.GetOutput())
    return pd, ol, (o, o + s)


vtk.vtkMapper.SetResolveCoincidentTopologyToPolygonOffset()


class Scene(_Scene):
    def cube(self, c, offset=(0, 0, 0), new=False):
        pd, ol, (lo, hi) = cube_polys(c, offset)
        m = vtk.vtkPolyDataMapper(); m.SetInputData(pd)
        m.SetScalarModeToUsePointData(); m.SetColorModeToDirectScalars()
        a = vtk.vtkActor(); a.SetMapper(m); pr = a.GetProperty()
        pr.SetInterpolationToFlat(); pr.SetAmbient(0.5); pr.SetDiffuse(0.6); pr.SetSpecular(0.05)
        pr.BackfaceCullingOff()
        self.ren.AddActor(a)
        lm = vtk.vtkPolyDataMapper(); lm.SetInputData(ol)
        la = vtk.vtkActor(); la.SetMapper(lm)
        la.GetProperty().SetColor(*((0.95, 0.42, 0.05) if new else (0.16, 0.18, 0.2)))
        la.GetProperty().SetLineWidth(4.0 if new else 2.0); la.GetProperty().LightingOff()
        self.ren.AddActor(la)
        self.pts += [np.array(lo), np.array(hi)]


def thumb(mat, size=150, cam=CAM):
    s = Scene(size * 2, size * 2, bg=False); s.cube(Cube(0, 0, 0, mat))
    return s.shot(cam, zoom=0.78).resize((size, size), Image.LANCZOS)
