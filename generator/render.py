"""Rendering base (copied from lego-plans): fonts, parallel-projection VTK scene, arrows."""
import os
import numpy as np
import vtk
from vtk.util.numpy_support import vtk_to_numpy
from PIL import Image, ImageFont

# ------------------------------------------------------------------ rendering
def _font_path(name):
    for d in ("/usr/share/fonts/opentype/noto", "/usr/share/fonts/noto-cjk", "/usr/share/fonts"):
        for root, _, files in os.walk(d):
            if name in files:
                return os.path.join(root, name)
    raise SystemExit("missing font " + name + " (apt install fonts-noto-cjk)")


FB, FR = _font_path("NotoSansCJK-Bold.ttc"), _font_path("NotoSansCJK-Regular.ttc")
def font(sz, bold=False): return ImageFont.truetype(FB if bold else FR, sz, index=2)

ARROW = (0.95, 0.45, 0.08)
CAM = (-0.85, -1.3, 1.0)


class Scene:
    def __init__(self, w, h, bg=True):
        self.w, self.h = w, h
        self.ren = vtk.vtkRenderer()
        if bg:
            self.ren.GradientBackgroundOn(); self.ren.SetBackground(0.80, 0.89, 0.97); self.ren.SetBackground2(0.98, 0.99, 1.0)
        else:
            self.ren.SetBackground(1, 1, 1)
        self.cam = self.ren.GetActiveCamera()
        self.pts = []

    def add(self, pd, rgb, offset=(0, 0, 0), line=1.8):
        t = vtk.vtkTransform(); t.Translate(*offset)
        tf = vtk.vtkTransformPolyDataFilter(); tf.SetInputData(pd); tf.SetTransform(t); tf.Update()
        nm = vtk.vtkPolyDataNormals(); nm.SetInputConnection(tf.GetOutputPort()); nm.SetFeatureAngle(35); nm.SplittingOn()
        m = vtk.vtkPolyDataMapper(); m.SetInputConnection(nm.GetOutputPort())
        a = vtk.vtkActor(); a.SetMapper(m); pr = a.GetProperty()
        pr.SetColor(*rgb); pr.SetAmbient(0.42); pr.SetDiffuse(0.62); pr.SetSpecular(0.22); pr.SetSpecularPower(25)
        self.ren.AddActor(a)
        sil = vtk.vtkPolyDataSilhouette(); sil.SetInputConnection(nm.GetOutputPort()); sil.SetCamera(self.cam)
        sil.SetEnableFeatureAngle(1); sil.SetFeatureAngle(60); sil.BorderEdgesOn()
        sm = vtk.vtkPolyDataMapper(); sm.SetInputConnection(sil.GetOutputPort())
        sa = vtk.vtkActor(); sa.SetMapper(sm)
        dark = tuple(max(0, c * 0.35) for c in rgb) if sum(rgb) > 0.6 else (0.55, 0.55, 0.58)
        sa.GetProperty().SetColor(*dark); sa.GetProperty().SetLineWidth(line)
        self.ren.AddActor(sa)
        b = np.array(tf.GetOutput().GetBounds()).reshape(3, 2)
        self.pts += [b[:, 0], b[:, 1]]

    def arrow(self, start, end, radius=2.6):
        start, end = np.array(start, float), np.array(end, float)
        d = end - start; L = np.linalg.norm(d)
        src = vtk.vtkArrowSource(); src.SetTipLength(0.32); src.SetTipRadius(0.1); src.SetShaftRadius(0.04)
        src.SetTipResolution(30); src.SetShaftResolution(30)
        x = d / L; tmp = np.array([0, 0, 1.0]) if abs(x[2]) < 0.9 else np.array([1.0, 0, 0])
        y = np.cross(tmp, x); y /= np.linalg.norm(y); z = np.cross(x, y)
        mtx = vtk.vtkMatrix4x4()
        for i in range(3):
            mtx.SetElement(i, 0, x[i]); mtx.SetElement(i, 1, y[i]); mtx.SetElement(i, 2, z[i]); mtx.SetElement(i, 3, start[i])
        r = radius / 0.04
        t = vtk.vtkTransform(); t.Concatenate(mtx); t.Scale(L, r, r)
        tf = vtk.vtkTransformPolyDataFilter(); tf.SetInputConnection(src.GetOutputPort()); tf.SetTransform(t)
        m = vtk.vtkPolyDataMapper(); m.SetInputConnection(tf.GetOutputPort())
        a = vtk.vtkActor(); a.SetMapper(m); a.GetProperty().SetColor(*ARROW); a.GetProperty().SetAmbient(0.45)
        self.ren.AddActor(a)

    def shot(self, cam=CAM, zoom=0.9, frame=None, shift=(0, 0), project=()):
        """project: world points whose pixel positions (x, y from top-left) are stored in self.projected"""
        pts = np.array(frame if frame is not None else self.pts)
        lo, hi = pts.min(0), pts.max(0); c = (lo + hi) / 2
        d = np.array(cam, float); d /= np.linalg.norm(d)
        self.cam.SetFocalPoint(*c); self.cam.SetPosition(*(c + d * 3000)); self.cam.SetViewUp(0, 0, 1)
        self.cam.ParallelProjectionOn()
        self.ren.ResetCamera(lo[0], hi[0], lo[1], hi[1], lo[2], hi[2])
        self.cam.Zoom(zoom); self.cam.SetWindowCenter(*shift)
        kit = vtk.vtkLightKit(); kit.SetKeyLightIntensity(1.0); kit.SetKeyToFillRatio(2.2); kit.SetKeyToHeadRatio(2.6)
        kit.SetKeyLightElevation(55); kit.SetKeyLightAzimuth(-25); kit.AddLightsToRenderer(self.ren)
        rw = vtk.vtkRenderWindow(); rw.SetOffScreenRendering(1); rw.SetSize(self.w, self.h); rw.AddRenderer(self.ren)
        rw.SetMultiSamples(8); rw.Render()
        self.projected = []
        for pt in project:
            co = vtk.vtkCoordinate(); co.SetCoordinateSystemToWorld(); co.SetValue(*pt)
            dx, dy = co.GetComputedDoubleDisplayValue(self.ren)
            self.projected.append((dx, self.h - dy))
        f = vtk.vtkWindowToImageFilter(); f.SetInput(rw); f.Update()
        img = f.GetOutput(); w, h, _ = img.GetDimensions()
        arr = vtk_to_numpy(img.GetPointData().GetScalars()).reshape(h, w, -1)[::-1]
        rw.Finalize()
        return Image.fromarray(arr[:, :, :3].copy())
