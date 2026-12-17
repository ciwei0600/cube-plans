"""Parallel-projection renderer for finished models."""
import numpy as np
import vtk
from vtk.util.numpy_support import vtk_to_numpy
from PIL import Image


class Scene:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.ren = vtk.vtkRenderer()
        self.ren.SetBackground(1, 1, 1)
        self.pts = []

    def shot(self, cam):
        # Fit the visible silhouette, including every corner of every cube.
        direction = np.array(cam, float)
        direction /= np.linalg.norm(direction)
        right = np.cross((0, 0, 1), direction)
        right /= np.linalg.norm(right)
        up = np.cross(direction, right)
        basis = np.array([right, up, direction])
        projected = np.asarray(self.pts) @ basis.T
        lo, hi = projected.min(0), projected.max(0)
        center = ((lo + hi) / 2) @ basis
        width, height, _ = hi - lo
        camera = self.ren.GetActiveCamera()
        camera.SetFocalPoint(*center)
        camera.SetPosition(*(center + direction * 3000))
        camera.SetViewUp(*up)
        camera.ParallelProjectionOn()
        camera.SetParallelScale(max(height, width * self.h / self.w) / (2 * 0.85))
        self.ren.ResetCameraClippingRange()
        kit = vtk.vtkLightKit(); kit.SetKeyLightIntensity(1.0); kit.SetKeyToFillRatio(2.2); kit.SetKeyToHeadRatio(2.6)
        kit.SetKeyLightElevation(55); kit.SetKeyLightAzimuth(-25); kit.AddLightsToRenderer(self.ren)
        rw = vtk.vtkRenderWindow(); rw.SetOffScreenRendering(1); rw.SetSize(self.w, self.h); rw.AddRenderer(self.ren)
        rw.SetMultiSamples(8); rw.Render()
        f = vtk.vtkWindowToImageFilter(); f.SetInput(rw); f.Update()
        img = f.GetOutput(); w, h, _ = img.GetDimensions()
        arr = vtk_to_numpy(img.GetPointData().GetScalars()).reshape(h, w, -1)[::-1]
        rw.Finalize()
        return Image.fromarray(arr[:, :, :3].copy())
