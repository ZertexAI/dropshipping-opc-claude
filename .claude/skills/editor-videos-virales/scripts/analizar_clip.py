#!/usr/bin/env python3
"""Mide un clip antes de montarlo (nada a ojo):
  - duración, resolución, fps y si trae audio;
  - cortes de escena (para --final_omitir, --plano_cuerpo y para saber dónde recortar);
  - ARRANQUE del movimiento real (para --gancho_inicio: quita el tiempo muerto del principio) y
    dónde se para (cola muerta al final);
  - volumen por tramos de 0,5 s (tramos mudos = escena sin sonido; picos raros = posible música generada:
    ESCUCHA ese tramo).

Uso: python3 scripts/analizar_clip.py clip.mp4 [--umbral_escena 0.3] [--umbral_mov 3.0]
"""
import argparse, re, subprocess, sys


def probe(p, entries, stream="v:0"):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", stream, "-show_entries", entries, "-of", "csv=p=0", p],
                       capture_output=True, text=True).stdout.strip()
    return r


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("clip"); a.add_argument("--umbral_escena", type=float, default=0.3)
    a.add_argument("--umbral_mov", type=float, default=0.0,
                   help="diferencia media entre fotogramas (0-255) que cuenta como movimiento; 0 = automático (2x el temblor de base del móvil, mínimo 3)")
    o = a.parse_args()
    p = o.clip
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                               capture_output=True, text=True).stdout.strip())
    wh = probe(p, "stream=width,height,r_frame_rate")
    audio = bool(probe(p, "stream=index", "a"))
    print(f"Duración {dur:.2f} s · vídeo {wh} · audio: {'sí' if audio else 'NO (escena muda: no se entrega así)'}")

    err = subprocess.run(["ffmpeg", "-i", p, "-vf", f"select='gt(scene,{o.umbral_escena})',showinfo", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    cuts = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", err)]
    planos = [0.0] + cuts + [dur]
    print(f"Cortes de escena ({len(cuts)}): " + ", ".join(f"{t:.2f}" for t in cuts))
    print("Planos: " + " | ".join(f"{i + 1}: {planos[i]:.2f}-{planos[i + 1]:.2f}" for i in range(len(planos) - 1)))

    # movimiento: fotogramas pequeños en gris a 10 fps, diferencia media entre consecutivos
    w, h, fps = 48, 85, 10
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", f"fps={fps},scale={w}:{h},format=gray", "-f", "rawvideo", "-"],
                         capture_output=True).stdout
    n = len(raw) // (w * h)
    diffs = []
    for i in range(1, n):
        a0 = raw[(i - 1) * w * h:i * w * h]; a1 = raw[i * w * h:(i + 1) * w * h]
        diffs.append(sum(abs(x - y) for x, y in zip(a0, a1)) / (w * h))
    base = sorted(diffs)[len(diffs) // 4] if diffs else 0
    umbral = o.umbral_mov or max(3.0, base * 2)
    mov = [i for i, dv in enumerate(diffs) if dv >= umbral]
    print(f"Umbral de movimiento {umbral:.1f} (temblor de base {base:.1f})")
    if mov:
        ini = (mov[0] + 1) / fps; fin = (mov[-1] + 1) / fps
        print(f"Movimiento real desde {ini:.1f} s hasta {fin:.1f} s → sugerencia: --gancho_inicio {max(0, ini - 0.1):.1f}"
              + (f" · cola quieta desde {fin:.1f} s" if dur - fin > 0.5 else ""))
    else:
        print("Sin movimiento claro (¿plano fijo?). Baja --umbral_mov o revisa con fotogramas.py.")
    print("Movimiento por 0,5 s: " + " ".join(f"{max(diffs[i:i + 5] or [0]):.0f}" for i in range(0, len(diffs), 5)))

    if audio:
        err = subprocess.run(["ffmpeg", "-i", p, "-af", "asetnsamples=22050,astats=metadata=1:reset=1,"
                              "ametadata=print:key=lavfi.astats.Overall.RMS_level", "-f", "null", "-"],
                             capture_output=True, text=True).stderr
        lv = [float(x) if x not in ("-inf", "inf") else -99 for x in re.findall(r"RMS_level=(-?[0-9.]+|-?inf)", err)]
        print("Volumen RMS dB por ~0,5 s: " + " ".join(f"{v:.0f}" for v in lv))
        if lv and max(lv) < -45:
            print("AVISO: audio prácticamente mudo.")
        print("Escucha el clip: si trae MÚSICA generada, silencia o baja ese tramo.")


if __name__ == "__main__":
    sys.exit(main())
