import sys,time,importlib,os;from silnik import *
from multiprocessing import Pool
OUT=os.environ.get('WQ_OUT','/home/claude/audio/muz');os.makedirs(OUT,exist_ok=True)
def jeden(a):
    mod,k=a;t=time.time();u,o=importlib.import_module(mod).M[k]()
    try:x=u.render(**o)
    except Exception as e:
        import traceback;return f'BLAD {k} {traceback.format_exc()[-600:]}'
    zapisz(x,f'{OUT}/{k}.ogg');sf.write(f'{OUT}/{k}.wav',x,SR,subtype='PCM_16');return f'{k} {u.L:.1f}s render {time.time()-t:.0f}s {os.path.getsize(f"{OUT}/{k}.ogg")//1024} kB'
if __name__=='__main__':
    J=[]
    for m in ('utwory1','utwory2','utwory3','utwory4','utwory5','utwory6','utwory7','utwory8','utwory9','utwory10'):
        try:M=importlib.import_module(m).M
        except ModuleNotFoundError:continue
        J+=[(m,k) for k in M if len(sys.argv)<2 or k in sys.argv[1:]]
    with Pool(2) as p:
        for r in p.imap_unordered(jeden,J):print(r,flush=True)
