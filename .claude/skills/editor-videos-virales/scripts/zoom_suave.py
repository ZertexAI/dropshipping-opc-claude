#!/usr/bin/env python3
"""Keyframe de zoom SUAVE y CENTRADO: solo zooms ligeros, nunca hacia los lados, nada de temblor.
Sustituye al scale(eval=frame)+crop de ffmpeg, que (1) no recalcula el crop al cambiar el tamaño → el zoom se clava en la
esquina de arriba-izquierda, y (2) redondea a píxeles pares → temblor. Aquí cada fotograma se transforma con precisión
de subpíxel (cv2.warpAffine) alrededor de un centro FIJO durante todo el plano.

Uso como módulo:  from zoom_suave import render;  render(src, f0, n, z0, z1, crop, cx, cy, salida)
  - src: vídeo (se lee a 1080x1920); f0/n: fotogramas [f0, f0+n) (si el clip se acaba, repite el último)
  - z0→z1: zoom lineal del keyframe (1,0-1,06); crop: encuadre fijo extra (1,0 = ninguno)
  - cx, cy: punto del producto que queda en el CENTRO de la pantalla (0-1); se ajusta una vez para que no salga negro
Uso por terminal: zoom_suave.py src f0 n z0 z1 crop cx cy salida.mp4
"""
import subprocess, sys
import cv2
import numpy as np

W, H = 1080, 1920


def render(src, f0, n, z0, z1, crop, cx, cy, salida, fps=30):
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-vf",
                            f"select='between(n,{f0},{f0 + n - 1})',scale={W}:{H}:flags=lanczos,format=bgr24",
                            "-fps_mode", "passthrough", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                            "-r", str(fps), "-i", "-", "-c:v", "libx264", "-crf", "12", "-preset", "slow",
                            "-pix_fmt", "yuv420p", salida], stdin=subprocess.PIPE)
    smin = crop * min(z0, z1)
    # centro fijo para TODO el plano, ajustado con la escala más abierta (así nunca asoma borde ni se desplaza)
    Cx = min(max(cx * W, W / (2 * smin)), W - W / (2 * smin))
    Cy = min(max(cy * H, H / (2 * smin)), H - H / (2 * smin))
    ultimo = None
    for i in range(n):
        buf = dec.stdout.read(W * H * 3)
        if len(buf) == W * H * 3:
            ultimo = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        f = ultimo
        s = crop * (z0 + (z1 - z0) * i / max(n - 1, 1))
        M = np.float32([[s, 0, W / 2 - s * Cx], [0, s, H / 2 - s * Cy]])
        enc.stdin.write(cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT).tobytes())
    dec.stdout.close(); dec.wait()
    enc.stdin.close(); enc.wait()
    return salida


if __name__ == "__main__":
    a = sys.argv[1:]
    render(a[0], int(a[1]), int(a[2]), float(a[3]), float(a[4]), float(a[5]), float(a[6]), float(a[7]), a[8])
