"""
Magnetic pixel cubes (about 3 cm, magnets on all six faces): geometry, validation and rendering.

Grid: x, y, z in cube units. Every cube has one colour
(plain colours: the plans are shape-first, colour is only a suggestion).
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

# Plans are shape-first: cubes are drawn in plain colours (colour = only a suggestion, e.g. to tell head from body).
MATS = {  # id -> (zh name, hex)
    "red": ("红色", "#E0443A"), "orange": ("橙色", "#F28A2E"), "yellow": ("黄色", "#F6C935"),
    "green": ("绿色", "#5BB547"), "dgreen": ("深绿色", "#2F7D3A"), "blue": ("蓝色", "#3F7FD6"),
    "lblue": ("浅蓝色", "#8CC8EE"), "brown": ("棕色", "#8A5A36"), "tan": ("米色", "#E2C891"),
    "white": ("白色", "#F3F5F7"), "gray": ("灰色", "#9AA1A8"), "dgray": ("深灰色", "#5E656C"),
    "pink": ("粉色", "#F29CBF"), "purple": ("紫色", "#9468C8"),
}
ORDER = list(MATS)


def full_name(mat):
    return MATS[mat][0] + "方块"


def _rgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def texture(mat, face):
    """plain colour with a slightly lighter rim, so neighbouring cubes of one colour still read as cubes"""
    c = np.array(_rgb(MATS[mat][1]), float)
    t = np.empty((N, N, 3)); t[:] = c
    rim = np.clip(c + (255 - c) * 0.22, 0, 255)
    t[0, :] = t[:, 0] = rim
    t[-1, :] = t[:, -1] = c * 0.9
    return t.astype(np.uint8)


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
