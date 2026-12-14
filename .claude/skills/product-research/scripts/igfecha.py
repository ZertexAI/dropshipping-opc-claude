"""Fecha de publicación de un reel/post de Instagram a partir de su código (shortcode).
media_id = base64 del código; los 41 bits altos son milisegundos desde la época de IG (1314220021721)."""
A='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'
def media_id(code):
    code=code[:11] if len(code)>11 else code
    n=0
    for ch in code: n=n*64+A.index(ch)
    return n
def ts(code):
    return ((media_id(code)>>23)+1314220021721)/1000.0
if __name__=='__main__':
    import sys,datetime
    for c in sys.argv[1:]: print(c, datetime.datetime.fromtimestamp(ts(c)))
