"""Ficha de cada reel/post de Instagram SIN sesión (yt-dlp como librería).
Saca: cuenta, likes, comentarios, caption, fecha, miniatura, duración. (Las vistas y el sonido salen de Chrome.)
Uso: python3 ig_meta.py <codigos.txt> <salida.jsonl> [hilos=4]   — reanuda: salta los códigos ya hechos."""
import json, os, sys, time, threading
from concurrent.futures import ThreadPoolExecutor
import yt_dlp
IN, OUT = sys.argv[1], sys.argv[2]
N = int(sys.argv[3]) if len(sys.argv) > 3 else 4
codes = [l.strip() for l in open(IN) if l.strip()]
done = set()
if os.path.exists(OUT):
    for l in open(OUT):
        try: done.add(json.loads(l)['code'])
        except Exception: pass
todo = [c for c in codes if c not in done]
print('pendientes', len(todo), 'hechos', len(done), flush=True)
lock = threading.Lock(); fallos = [0]
def one(c):
    opts = {'quiet': True, 'no_warnings': True, 'skip_download': True, 'socket_timeout': 30, 'extract_flat': False}
    row = {'code': c}
    try:
        with yt_dlp.YoutubeDL(opts) as y:
            j = y.extract_info(f'https://www.instagram.com/p/{c}/', download=False)
        if j.get('_type') == 'playlist' and j.get('entries'):
            e0 = j['entries'][0]; j = {**e0, **{k: v for k, v in j.items() if v and k != 'entries'}}
        row.update({'cuenta': j.get('channel') or j.get('uploader'), 'user_id': j.get('uploader_id'),
                    'likes': j.get('like_count'), 'comentarios': j.get('comment_count'), 'ts': j.get('timestamp'),
                    'caption': j.get('description') or '', 'thumb': j.get('thumbnail'), 'dur': j.get('duration'),
                    'video': bool(j.get('vcodec') and j.get('vcodec') != 'none') or bool(j.get('formats'))})
    except Exception as e:
        row['error'] = str(e)[:200]; fallos[0] += 1
    with lock:
        open(OUT, 'a').write(json.dumps(row, ensure_ascii=False) + '\n')
    time.sleep(0.5)
    return row
t0 = time.time()
with ThreadPoolExecutor(N) as ex:
    for k, r in enumerate(ex.map(one, todo)):
        if k % 50 == 0:
            print(k, round(time.time() - t0), 's fallos', fallos[0], r.get('cuenta'), r.get('error', '')[:80], flush=True)
print('TERMINADO fallos', fallos[0], flush=True)
