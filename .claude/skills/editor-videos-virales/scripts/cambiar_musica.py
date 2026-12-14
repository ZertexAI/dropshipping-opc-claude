#!/usr/bin/env python3
"""Cambia la canción de un vídeo ya terminado (con keyframes o escalado) sin rehacerlo:
vuelve a ejecutar el mismo comando de montaje con la canción nueva (a una carpeta temporal), coge su audio
y lo pega sobre el vídeo terminado (vídeo copiado tal cual) con loudnorm -14 LUFS.

Uso (todo lo que va después de "--" es el comando de montaje ORIGINAL, cambiando solo --musica/--musica_inicio;
su --salida se ignora):
  python3 scripts/cambiar_musica.py --video final.mp4 --salida final_cancion_nueva.mp4 -- \
      python3 scripts/montar_video.py --gancho G.mp4 ... --musica nueva.m4a --salida x.mp4
"""
import argparse, os, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from montar_video import run, dur  # noqa: E402


def main():
    if "--" not in sys.argv:
        print(__doc__); sys.exit(1)
    k = sys.argv.index("--")
    a = argparse.ArgumentParser()
    a.add_argument("--video", required=True); a.add_argument("--salida", required=True)
    o = a.parse_args(sys.argv[1:k])
    cmd = sys.argv[k + 1:]
    with tempfile.TemporaryDirectory() as d:
        tmp_out = os.path.join(d, "remontaje.mp4")
        if "--salida" in cmd:
            cmd[cmd.index("--salida") + 1] = tmp_out
        else:
            cmd += ["--salida", tmp_out]
        r = subprocess.run(cmd)
        if r.returncode != 0 or not os.path.exists(tmp_out):
            raise SystemExit("ERROR: el remontaje con la canción nueva falló.")
        dv, da = dur(o.video), dur(tmp_out)
        if abs(dv - da) > 0.3:
            print(f"AVISO: duraciones distintas (terminado {dv:.2f} s / remontaje {da:.2f} s): ¿mismo comando de montaje?")
        run(["ffmpeg", "-y", "-i", o.video, "-i", tmp_out, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
             "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", o.salida])
    print("OK", o.salida)


if __name__ == "__main__":
    main()
