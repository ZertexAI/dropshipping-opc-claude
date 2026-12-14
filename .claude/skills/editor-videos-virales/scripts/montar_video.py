#!/usr/bin/env python3
"""Monta GANCHO + CUERPO (unboxing/demostración) + FINAL en un MP4 vertical 1080x1920 listo para publicar,
con el texto de arriba (letra de la casa: Inter 700, blanco con borde negro, emojis de Apple), el CTA en el
último plano y la canción mezclada (voz del gancho alta, música baja en el gancho y al 100 % después).

Requisitos: python3 + Pillow, ffmpeg/ffprobe en el PATH. La fuente y los emojis se leen de ../assets.

Uso típico (ver references/montaje.md):
  python3 scripts/montar_video.py --gancho G.mp4 --gancho_inicio 0.9 --gancho_fin 4.0 \
     --cuerpo U.mp4 --final F.mp4 --final_omitir 0 --plano_cuerpo 0.65 \
     --final_primero 1.2 --plano_final 1.0 --final_ultimo 1.8 --max_total 16 \
     --musica cancion.m4a --texto 'Every [NICHE] NEEDS this… 😍🔥' \
     --cta 'Comment "WORD" if you want one 👇' --salida trabajo/video_720.mp4

Con --sin_texto monta el vídeo SIN texto y guarda <salida>.tramos.json para ponerle el texto después
con scripts/poner_textos.py (así el texto se corrige sin pagar otro escalado).
"""
import argparse, json, os, re, subprocess, tempfile, urllib.request
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_TT = os.path.join(SKILL_DIR, "assets", "fonts", "inter.ttf")      # Inter variable (sustituta de SF Pro / "System" de CapCut)
EMO_ATLAS = os.path.join(SKILL_DIR, "assets", "emoji_atlas.png")      # 3.793 emojis de Apple a 64 px en una sola imagen
EMO_INDEX = os.path.join(SKILL_DIR, "assets", "emoji_index.json")     # código -> posición en el atlas
EMO_CACHE = os.path.join(tempfile.gettempdir(), "emoji_apple_cache")  # emojis que falten en el atlas, bajados de GitHub
MUSICA_DIR = os.path.join(SKILL_DIR, "assets", "musica")

# Estilo por defecto = letra "Sistema" de CapCut del usuario (medida sobre su vídeo, 2026-11-18): peso medio, ~66 px,
# borde negro fino (~3 px) y emoji del tamaño de la letra. Antes era Inter 700 a 90 px con borde gordo: al usuario no le gusta.
WGT = int(os.environ.get("PESO_TEXTO", "600"))       # peso de la letra (Inter variable: 400-900)
OPSZ = int(os.environ.get("OPSZ_TEXTO", "14"))       # tamaño óptico de Inter: 14 = ancha como "Sistema" de CapCut, 32 = estrecha
BORDE = float(os.environ.get("BORDE_TEXTO", "0.045"))  # grosor del borde negro, en fracción del tamaño
EMOJI_F = float(os.environ.get("EMOJI_TEXTO", "0.95"))  # tamaño del emoji respecto a la letra
SAFE_W = float(os.environ.get("ANCHO_TEXTO", "0.66"))  # ancho máx. del texto (Instagram recorta ~9 % por lado). Nunca > 0.82
TEXTO_Y = float(os.environ.get("TEXTO_Y", "0.15"))     # parte de arriba del texto. Nunca < 0.12 (la interfaz tapa el 12 % de arriba)
TAM_TEXTO = int(os.environ.get("TAM_TEXTO", "64"))     # tamaño base (se reduce solo si no cabe)
SHOP, SHBLUR = 0.95, 5


def run(cmd):
    r = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
    if r.returncode != 0:
        raise SystemExit("ffmpeg falló:\n" + " ".join(cmd) + "\n" + r.stderr[-2000:])


def fetch(src, d, name):
    if src.startswith("http"):
        p = os.path.join(d, name); urllib.request.urlretrieve(src, p); return p
    return src


def dur(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                         capture_output=True, text=True).stdout
    return float(out.strip())


def has_audio(p):
    return bool(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                                "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip())


def norm(src, dst, end=None, start=0.0):
    """Normaliza un clip a 1080x1920, 30 fps, audio estéreo 44,1 kHz (añade silencio si no trae audio)."""
    cmd = ["ffmpeg", "-y"] + (["-ss", str(start)] if start else []) + ["-i", src]
    if not has_audio(src):
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest"]
    if end:
        cmd += ["-t", str(end)]
    cmd += ["-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},"
                   "unsharp=5:5:0.6:5:5:0.0,fps=30,format=yuv420p",
            "-af", "aresample=44100", "-c:v", "libx264", "-crf", "16", "-preset", "fast",
            "-c:a", "aac", "-b:a", "160k", "-ac", "2", dst]
    run(cmd)


UMBRAL_ESCENA = 0.2


def scene_cuts(p, umbral=None):
    out = subprocess.run(["ffmpeg", "-i", p, "-vf", f"select='gt(scene,{umbral or UMBRAL_ESCENA})',showinfo", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    return [float(x) for x in re.findall(r"pts_time:([0-9.]+)", out)]


def last_scene_cut(p):
    ts = [t for t in scene_cuts(p) if t > 0.5]
    return ts[-1] if ts else 0.0


# ---------------------------------------------------------------- texto con emojis de Apple
ZWJ, VS16 = "‍", "️"


def _es_mod(c):  # tonos de piel, keycap, variación: van pegados al emoji anterior
    o = ord(c)
    return c in (ZWJ, VS16, "⃣") or 0x1F3FB <= o <= 0x1F3FF or 0xE0020 <= o <= 0xE007F


def _tokens(line):
    """Separa una línea en trozos de texto ('t') y emojis ('e'), con secuencias ZWJ, tonos y FE0F."""
    out = []; i = 0; buf = ""
    while i < len(line):
        c = line[i]
        keycap = c in "0123456789#*" and i + 1 < len(line) and line[i + 1] in (VS16, "\u20e3")
        if keycap or (ord(c) >= 0x2190 and c not in "’“”…–—"):
            seq = c; i += 1
            if 0x1F1E6 <= ord(c) <= 0x1F1FF and i < len(line) and 0x1F1E6 <= ord(line[i]) <= 0x1F1FF:
                seq += line[i]; i += 1  # bandera = pareja de letras regionales
            while i < len(line) and (_es_mod(line[i]) or seq.endswith(ZWJ)):
                seq += line[i]; i += 1
            if buf:
                out.append(("t", buf)); buf = ""
            out.append(("e", seq))
        else:
            buf += c; i += 1
    if buf:
        out.append(("t", buf))
    return out


def _emoji_code(seq):
    return "-".join(f"{ord(c):04x}" for c in seq)


_ATLAS = None; _IDX = None


def _emoji_bytes(name):
    """Recorta el emoji del atlas; si no está, lo baja de iamcal/emoji-data (GitHub) y lo cachea."""
    global _ATLAS, _IDX
    if _IDX is None and os.path.exists(EMO_INDEX):
        _IDX = json.load(open(EMO_INDEX)); _ATLAS = Image.open(EMO_ATLAS).convert("RGBA")
    key = name[:-4]
    if _IDX and key in _IDX:
        x, y = _IDX[key]; return _ATLAS.crop((x, y, x + 64, y + 64))
    os.makedirs(EMO_CACHE, exist_ok=True); c = os.path.join(EMO_CACHE, name)
    if not os.path.exists(c):
        try:
            urllib.request.urlretrieve("https://raw.githubusercontent.com/iamcal/emoji-data/master/img-apple-64/" + name, c)
        except Exception:
            return None
    return c


def _emoji_img(seq, size):
    for cand in [seq, seq.replace(VS16, ""), seq + VS16]:
        b = _emoji_bytes(_emoji_code(cand) + ".png")
        if b is not None:
            try:
                im = b if isinstance(b, Image.Image) else Image.open(b)
                return im.convert("RGBA").resize((size, size), Image.LANCZOS)
            except Exception:
                pass
    print(f"AVISO: emoji no disponible, se omite: {seq!r}")
    return None


def fuente(size):
    f = ImageFont.truetype(FONT_TT, size)
    try:
        f.set_variation_by_axes([OPSZ, WGT])
    except Exception:
        pass
    return f


def text_png(text, path, size=None, y_rel=None, safe_w=None):
    """Capa PNG 1080x1920 con el texto centrado arriba. Reglas:
    - nunca más ancho que safe_w (por defecto 66 %); si no cabe en 2 líneas va en 3 (y entonces un 20 % más pequeño);
    - solo se encoge la letra si en 3 líneas sigue sin caber;
    - una línea solo de emojis mantiene un tamaño mínimo."""
    size = size or TAM_TEXTO; safe_w = safe_w or SAFE_W
    y_rel = TEXTO_Y if y_rel is None else y_rel
    lines = text.split("\n")
    _d = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    _f0 = fuente(size)
    _txt = [l for l in lines if any(k == "t" and v.strip() for k, v in _tokens(l))]

    def _lw(l, fnt, sz):
        return sum(_d.textlength(v, font=fnt) if k == "t" else int(sz * 1.17) for k, v in _tokens(l))

    def _split(words, n, fnt):
        import itertools
        best = None
        for cuts in itertools.combinations(range(1, len(words)), n - 1):
            idx = (0,) + cuts + (len(words),)
            ls = [" ".join(words[idx[i]:idx[i + 1]]) for i in range(n)]
            m = max(_lw(l, fnt, size) for l in ls)
            if best is None or m < best[0]:
                best = (m, ls)
        return best

    if _txt and max(_lw(l, _f0, size) for l in _txt) > W * safe_w:
        words = " ".join(_txt).split(" ")
        first = lines.index(_txt[0])
        chosen = None
        for n in (2, 3):
            if len(words) <= n:
                continue
            b = _split(words, n, _f0)
            if b and b[0] <= W * safe_w:
                chosen = b[1]; break
        if chosen is None and len(words) > 3:
            chosen = _split(words, 3, _f0)[1]
        if chosen:
            lines = lines[:first] + chosen + [l for l in lines[first:] if l not in _txt]
    if len([l for l in lines if any(k == "t" and v.strip() for k, v in _tokens(l))]) >= 3:
        size = int(size * 0.8)  # 3 líneas = letra más pequeña para no tapar caras
    while size > 44:
        f = fuente(size)
        if max(_lw(l, f, size) for l in lines) <= W * safe_w:
            break
        size -= 4
    f = fuente(size)
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
    emo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    esz = int(size * EMOJI_F); gap = int(size * 0.12); lh = int(size * 1.12)
    # centro vertical de las mayúsculas (de la parte de arriba de la "H" a la línea base): el emoji se centra ahí.
    # Antes se pegaba a la línea de ascendentes (y + 2 %) y quedaba más alto que el texto (corrección del usuario 2026-11-21).
    _hb = d.textbbox((0, 0), "H", font=f)
    cap_mid = (_hb[1] + _hb[3]) / 2
    y = int(H * y_rel)
    for ln in lines:
        toks = _tokens(ln)
        only_emoji = all(k == "e" or not v.strip() for k, v in toks)
        e_sz = max(esz, 86) if only_emoji else esz
        if only_emoji:
            y += int(size * 0.25)
        widths = [d.textlength(v, font=f) if k == "t" else e_sz + gap for k, v in toks]
        x = (W - sum(widths)) / 2
        for (k, v), wd in zip(toks, widths):
            if k == "t":
                d.text((x, y), v, font=f, fill="white", stroke_width=max(2, round(size * BORDE)), stroke_fill="black")
            else:
                ei = _emoji_img(v, e_sz)
                if ei is not None:
                    ey = y + (cap_mid - e_sz / 2) if not only_emoji else y + size * 0.02
                    emo.alpha_composite(ei, (int(x + gap / 2), int(ey)))
            x += wd
        y += int(e_sz * 1.15) if only_emoji else lh
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(txt); out.alpha_composite(emo)
    out.save(path)


# ---------------------------------------------------------------- ritmo
def tighten(src, dst, max_shot, last_shot=None, keep_first=None, skip=()):
    """Acorta cada plano (entre cortes de escena) a max_shot s conservando su arranque.
    keep_first: duración del primer plano; last_shot: duración del último (congela si el clip es más corto);
    skip: planos a quitar (numerados desde 1)."""
    T = dur(src); cuts = [0.0] + [t for t in scene_cuts(src) if 0.3 < t < T - 0.3] + [T]
    segs = []
    for i in range(len(cuts) - 1):
        a, b = cuts[i], cuts[i + 1]; lim = max_shot
        if i == 0 and keep_first:
            lim = keep_first
        if i == len(cuts) - 2 and last_shot:
            lim = last_shot
        if (i + 1) in skip:
            continue
        segs.append((a, min(b, a + lim)))
    vf = "".join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}];"
                 for i, (a, b) in enumerate(segs))
    vf += "".join(f"[v{i}][a{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=1[vc][ac]"
    pad = max(0.0, (last_shot or 0) - (segs[-1][1] - segs[-1][0]))
    vf += f";[vc]tpad=stop_mode=clone:stop_duration={pad:.2f}[v];[ac]apad=pad_dur={pad:.2f}[a]"
    run(["ffmpeg", "-y", "-i", src, "-filter_complex", vf, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "16",
         "-preset", "fast", "-c:a", "aac", "-b:a", "160k", dst])


def buscar_cancion_por_defecto():
    if os.path.isdir(MUSICA_DIR):
        for f in sorted(os.listdir(MUSICA_DIR)):
            if f.startswith("cancion_por_defecto"):
                return os.path.join(MUSICA_DIR, f)
    return None


def main():
    global UMBRAL_ESCENA
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--gancho", required=True); a.add_argument("--gancho_fin", type=float, default=3.0,
                   help="segundo del gancho (original) donde se corta: ~1 s después de ver el producto")
    a.add_argument("--gancho_inicio", type=float, default=0.0, help="quita el tiempo muerto del principio (medido con analizar_clip.py)")
    a.add_argument("--cuerpo", required=True, help="unboxing / demostración"); a.add_argument("--final", required=True)
    a.add_argument("--texto", default=""); a.add_argument("--cta", default="")
    a.add_argument("--texto2", default="", help="sustituye al texto de arriba desde el fin del gancho hasta el CTA (remate tipo 'Jk, we make them 🤭\\n(Link in bio)')")
    a.add_argument("--musica"); a.add_argument("--sin_musica", action="store_true", help="solo para pruebas: un vídeo entregable SIEMPRE lleva canción")
    a.add_argument("--salida", required=True)
    a.add_argument("--sin_texto", action="store_true", help="monta sin texto y guarda <salida>.tramos.json para poner_textos.py después")
    a.add_argument("--max_total", type=float, default=14.0, help="duración máxima (s); hasta 16 si hace falta para que el cuerpo dure ≥4,5 s")
    a.add_argument("--plano_cuerpo", type=float, default=1.2, help="duración máx. de cada plano del cuerpo (vídeo modelo: 0.65)")
    a.add_argument("--plano_final", type=float, default=1.2, help="planos intermedios del final (vídeo modelo: 1.0)")
    a.add_argument("--final_primero", type=float, default=1.6, help="primer plano del final (revelado; vídeo modelo: 1.2)")
    a.add_argument("--final_ultimo", type=float, default=1.5, help="último plano (CTA; vídeo modelo: 1.8)")
    a.add_argument("--final_omitir", default="", help="planos del final a quitar, p. ej. '2' (desde 1); '0' = ninguno")
    a.add_argument("--voz_gancho", type=float, default=1.6, help="volumen del audio del gancho (voz)")
    a.add_argument("--musica_en_gancho", type=float, default=0.35, help="volumen de la música durante el gancho")
    a.add_argument("--permitir_cuerpo_corto", action="store_true", help="salta el mínimo de 4,5 s del cuerpo (solo si el usuario lo pide)")
    a.add_argument("--texto_y", type=float, help=f"altura del texto (por defecto {TEXTO_Y}); nunca < 0.12")
    a.add_argument("--tam_texto", type=int, help=f"tamaño base de la letra (por defecto {TAM_TEXTO})")
    a.add_argument("--umbral_escena", type=float, default=0.2, help="sensibilidad de los cortes de escena (0.2-0.4)")
    o = a.parse_args()
    UMBRAL_ESCENA = o.umbral_escena
    if not (o.texto and o.cta):
        raise SystemExit("ERROR: faltan --texto y --cta (también con --sin_texto: se guardan para ponerlos después con poner_textos.py).")
    if not o.musica and not o.sin_musica:
        o.musica = buscar_cancion_por_defecto()
        if not o.musica:
            raise SystemExit("ERROR: todo vídeo lleva canción. Pasa --musica cancion.m4a (o deja una en assets/musica/cancion_por_defecto.m4a).")
        print("Usando la canción por defecto:", o.musica)
    if o.gancho_fin <= o.gancho_inicio:
        raise SystemExit("ERROR: --gancho_fin es el segundo del clip ORIGINAL donde se corta; tiene que ser mayor que --gancho_inicio.")
    if o.texto_y is not None and o.texto_y < 0.12:
        print("AVISO: texto por encima de y=0.12: la interfaz de Instagram lo tapará.")
    tkw = dict(y_rel=o.texto_y, size=o.tam_texto)
    o.texto = o.texto.replace("\\n", "\n"); o.cta = o.cta.replace("\\n", "\n"); o.texto2 = o.texto2.replace("\\n", "\n")
    with tempfile.TemporaryDirectory() as d:
        g = fetch(o.gancho, d, "g.mp4"); c = fetch(o.cuerpo, d, "c.mp4"); f = fetch(o.final, d, "f.mp4")
        # Que el gancho no empiece ni acabe a pocos fotogramas de un corte de escena (saldría un plano colado de 1-10 fotogramas)
        for t in scene_cuts(g):
            if o.gancho_inicio < t < o.gancho_fin and o.gancho_fin - t < 0.35:
                print(f"AVISO: --gancho_fin {o.gancho_fin:.2f} caía {o.gancho_fin - t:.2f} s después de un corte; lo dejo en {t:.2f}.")
                o.gancho_fin = t
            elif o.gancho_inicio < t < o.gancho_fin and t - o.gancho_inicio < 0.35:
                print(f"AVISO: --gancho_inicio {o.gancho_inicio:.2f} caía {t - o.gancho_inicio:.2f} s antes de un corte; lo dejo en {t:.2f}.")
                o.gancho_inicio = t
        parts = []
        for i, (src, end) in enumerate([(g, o.gancho_fin - o.gancho_inicio), (c, None), (f, None)]):
            p = os.path.join(d, f"n{i}.mp4"); norm(src, p, end, start=(o.gancho_inicio if i == 0 else 0.0)); parts.append(p)
        u_cuts = [t for t in scene_cuts(parts[1]) if 0.3 < t < dur(parts[1]) - 0.3]
        if len(u_cuts) < 5:
            print(f"AVISO: el cuerpo solo tiene {len(u_cuts) + 1} planos (mínimo 6, ideal 8-12). 'Quitar el plástico y ya' no es un unboxing.")
        c2 = os.path.join(d, "n1t.mp4"); tighten(parts[1], c2, o.plano_cuerpo); parts[1] = c2
        f2 = os.path.join(d, "n2t.mp4")
        tighten(parts[2], f2, o.plano_final, last_shot=o.final_ultimo, keep_first=o.final_primero,
                skip=tuple(int(x) for x in o.final_omitir.split(",") if x.strip())); parts[2] = f2
        if o.musica:
            song = min(dur(o.musica), o.max_total); room = song - dur(parts[0]) - dur(parts[2])
            if room < dur(parts[1]):  # el cuerpo es la pieza que se ajusta, siempre en un corte de escena
                cuts = [t for t in scene_cuts(parts[1]) if 0.5 < t <= room]
                cut = cuts[-1] if cuts else max(room, 0.5)
                p = os.path.join(d, "n1b.mp4")
                run(["ffmpeg", "-y", "-i", parts[1], "-t", str(cut), "-c:v", "libx264", "-crf", "18", "-preset", "fast", "-c:a", "aac", p]); parts[1] = p
        if dur(parts[1]) < 4.5 and not o.permitir_cuerpo_corto:
            raise SystemExit(f"ERROR: el cuerpo se queda en {dur(parts[1]):.1f} s (mínimo 4,5 s). Acorta el gancho (--gancho_fin), "
                             "sube --max_total (hasta 16) o usa un cuerpo más largo. No se entrega así.")
        lst = os.path.join(d, "l.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
        joined = os.path.join(d, "j.mp4"); run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", joined])
        T = dur(joined); G0 = dur(parts[0])
        cta_start = G0 + dur(parts[1]) + last_scene_cut(parts[2])  # CTA en la última escena del final
        TT = min(T, dur(o.musica), o.max_total) if o.musica else T
        if o.sin_texto:
            vf = "[0:v]null[v]"; cmd = ["ffmpeg", "-y", "-i", joined]; mi = 1
            tramos = []
            if o.texto2:
                tramos += [[0.0, G0, o.texto], [G0, cta_start, o.texto2]]
            elif o.texto:
                tramos += [[0.0, cta_start, o.texto]]
            if o.cta:
                tramos += [[cta_start, TT, o.cta]]
            json.dump({"tramos": [[round(x, 3), round(y, 3), t] for x, y, t in tramos], "texto_y": o.texto_y, "tam_texto": o.tam_texto},
                      open(o.salida + ".tramos.json", "w"), ensure_ascii=False, indent=1)
        else:
            t1 = os.path.join(d, "t1.png"); t2 = os.path.join(d, "t2.png")
            text_png(o.texto, t1, **tkw); text_png(o.cta, t2, **tkw)
            vf = (f"[0:v][1:v]overlay=0:0:enable='lt(t,{cta_start})'[v1];[v1][2:v]overlay=0:0:enable='gte(t,{cta_start})'[v]")
            cmd = ["ffmpeg", "-y", "-i", joined, "-i", t1, "-i", t2]; mi = 3
            if o.texto2:
                t3 = os.path.join(d, "t3.png"); text_png(o.texto2, t3, **tkw); cmd += ["-i", t3]; mi = 4
                vf = (f"[0:v][1:v]overlay=0:0:enable='lt(t,{G0})'[v0];[v0][3:v]overlay=0:0:enable='between(t,{G0},{cta_start})'[v1];"
                      f"[v1][2:v]overlay=0:0:enable='gte(t,{cta_start})'[v]")
        if o.musica:
            cmd += ["-stream_loop", "-1", "-i", o.musica]
            # gancho: voz alta y música baja; rampa de 0,8 s y después música al 100 % y clips al 25 %
            R = 0.8
            ramp = lambda x, y: f"'if(lt(t,{G0}),{x},if(lt(t,{G0}+{R}),{x}+({y}-{x})*(t-{G0})/{R},{y}))'"
            fc = vf + (f";[0:a]volume={ramp(o.voz_gancho, 0.25)}:eval=frame[a0]"
                       f";[{mi}:a]volume={ramp(o.musica_en_gancho, 1.0)}:eval=frame[a1]"
                       f";[a0][a1]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]")
            cmd += ["-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", str(TT)]
        else:
            cmd += ["-filter_complex", vf, "-map", "[v]", "-map", "0:a"]
        cmd += ["-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                "-movflags", "+faststart", o.salida]
        run(cmd)
        print(f"OK {o.salida} · total {TT:.2f} s · gancho {G0:.2f} s · cuerpo {dur(parts[1]):.2f} s · final {dur(parts[2]):.2f} s · CTA desde {cta_start:.2f} s")
        if o.sin_texto:
            print("Tramos de texto en", o.salida + ".tramos.json")


if __name__ == "__main__":
    main()
