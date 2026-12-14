#!/usr/bin/env python3
"""Montaje libre de N escenas (cada una con su recorte y su texto) + canción. Para vídeos que no siguen el
esquema gancho+cuerpo+final: réplicas plano a plano de un reel viral, demostraciones de producto, memes
"Babe stop buying… / Me:", "What people think we sell / VS / What we actually sell", etc.

Uso:
  python3 scripts/montar_escenas.py \
     --clip c1.mp4 0 1.33 "\"Babe stop buying [NICHE] stuff, you're 35 🙄\"" \
     --clip c2.mp4 0.3 1.7 "\"Babe stop buying [NICHE] stuff, you're 35 🙄\"|0.5|0.15|74|c ;; Me: 😎|0.14|0.44|82|l" \
     --clip c3.mp4 0 2.1 "PNG=capa.png" \
     --clip c4.mp4 0.6 2.6 "" \
     --musica cancion.m4a --musica_inicio 49.2 --vol_musica 0.35 --salida trabajo/video_720.mp4

  CAPA de cada clip: "" = sin texto · texto normal = centrado arriba (text_png) · "texto|x|y|tam|alin" (varios con " ;; ")
  · "PNG=ruta". Con --sin_texto se monta sin texto y se guarda <salida>.tramos.json para poner_textos.py después.
--musica_inicio: segundo de la canción donde empieza (el estribillo o la frase más reconocible).
"""
import argparse, json, os, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from montar_video import norm, run, dur, buscar_cancion_por_defecto  # noqa: E402
from poner_textos import render  # noqa: E402


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--clip", nargs=4, action="append", metavar=("ARCHIVO", "INICIO", "FIN", "CAPA"), required=True)
    a.add_argument("--musica"); a.add_argument("--musica_inicio", type=float, default=0.0)
    a.add_argument("--vol_musica", type=float, default=0.35, help="0.35 si hay voz/efectos importantes; 1.0 si la canción manda")
    a.add_argument("--vol_clips", type=float, default=1.3)
    a.add_argument("--sin_texto", action="store_true")
    a.add_argument("--salida", required=True)
    o = a.parse_args()
    if not o.musica:
        o.musica = buscar_cancion_por_defecto()
        if not o.musica:
            raise SystemExit("ERROR: todo vídeo lleva canción: pasa --musica.")
    with tempfile.TemporaryDirectory() as tmp:
        partes, tramos, t = [], [], 0.0
        for i, (src, ini, fin, spec) in enumerate(o.clip):
            ini, fin = float(ini), float(fin)
            if fin <= ini:
                raise SystemExit(f"ERROR: clip {i + 1}: FIN debe ser mayor que INICIO (segundos del clip original).")
            n = os.path.join(tmp, f"n{i}.mp4")
            norm(src, n, end=fin - ini, start=ini)
            d = dur(n)
            if spec.strip():
                if tramos and tramos[-1][2] == spec and abs(tramos[-1][1] - t) < 1e-6:
                    tramos[-1][1] = t + d
                else:
                    tramos.append([t, t + d, spec])
                if not o.sin_texto:
                    png = render(spec, os.path.join(tmp, f"t{i}.png"))
                    con = os.path.join(tmp, f"c{i}.mp4")
                    run(["ffmpeg", "-y", "-i", n, "-i", png, "-filter_complex", "[0:v][1:v]overlay=0:0,format=yuv420p",
                         "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-c:a", "copy", con])
                    n = con
            partes.append(n); t += d
        lista = os.path.join(tmp, "lista.txt")
        open(lista, "w").writelines(f"file '{p}'\n" for p in partes)
        unido = os.path.join(tmp, "unido.mp4")
        run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", unido])
        total = dur(unido); fade = max(0.0, total - 0.8)
        run(["ffmpeg", "-y", "-i", unido, "-ss", str(o.musica_inicio), "-i", o.musica, "-filter_complex",
             f"[0:a]volume={o.vol_clips}[v];[1:a]atrim=0:{total},asetpts=N/SR/TB,volume={o.vol_musica},"
             f"anull[m];[v][m]amix=inputs=2:duration=first:normalize=0,"
             f"loudnorm=I=-14:TP=-1.5:LRA=11[a]",
             "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
             "-movflags", "+faststart", o.salida])
    if o.sin_texto:
        json.dump({"tramos": [[round(x, 3), round(y, 3), s] for x, y, s in tramos]}, open(o.salida + ".tramos.json", "w"),
                  ensure_ascii=False, indent=1)
        print("Tramos de texto en", o.salida + ".tramos.json")
    print(f"OK {o.salida} ({total:.2f} s)")


if __name__ == "__main__":
    main()
