#!/usr/bin/env python3
# Mide el zoom real de un tramo: escala, desplazamiento y PUNTO FIJO del zoom (debe salir ~50 %/50 %). Uso: medir_zoom.py video t0 t1
import cv2, sys, numpy as np
# mide escala y desplazamiento de cada fotograma respecto al primero del tramo (ECC afín) y el temblor entre fotogramas
path, a, b, fps = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), None
cap = cv2.VideoCapture(path); fps = cap.get(cv2.CAP_PROP_FPS)
cap.set(cv2.CAP_PROP_POS_FRAMES, int(a*fps))
fr=[]
for i in range(int((b-a)*fps)):
    ok, f = cap.read()
    if not ok: break
    g = cv2.cvtColor(cv2.resize(f,(270,480)), cv2.COLOR_BGR2GRAY).astype(np.float32)
    fr.append(g)
ref = fr[0]; prev=None
for i,g in enumerate(fr):
    if i % max(1,int(fps/6)) and i!=len(fr)-1: continue
    W = np.eye(2,3,dtype=np.float32)
    try: cv2.findTransformECC(ref,g,W,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,100,1e-5),None,5)
    except cv2.error: print(i,'sin converger'); continue
    s = np.sqrt(abs(np.linalg.det(W[:,:2])))
    # punto de la imagen que queda fijo (centro del zoom), en % del ancho/alto
    try: c = np.linalg.solve(np.eye(2)-W[:,:2], W[:,2]); cs=f"{c[0]/270*100:5.0f}% {c[1]/480*100:5.0f}%"
    except: cs='-'
    print(f"t={a+i/fps:5.2f} escala {s:.4f} desplaz x {W[0,2]*4:+6.1f}px y {W[1,2]*4:+6.1f}px  centro_fijo {cs}")
