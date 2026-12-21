# pośrednik udający złą sieć: porty 19001–19003 → broker 18832, sterowanie na 19100 („19002 drop\n”; patrz tl.tryb)
# tryby: ok – przepuszcza; drop – zrywa i odrzuca połączenia; freeze-zgub – połączenia wiszą, a dane przepadają
import asyncio
T={19001:'ok',19002:'ok',19003:'ok'};P={p:set() for p in T}
async def rura(port,r,w):
    try:
        while d:=await r.read(65536):
            if T[port]=='ok':w.write(d);await w.drain()
    except Exception:pass
    finally:
        try:w.close()
        except Exception:pass
def przyjmij(port):
    async def f(r,w):
        if T[port]=='drop':w.close();return
        try:r2,w2=await asyncio.open_connection('127.0.0.1',18832)
        except Exception:w.close();return
        P[port]|={w,w2};await asyncio.gather(rura(port,r,w2),rura(port,r2,w));P[port]-={w,w2}
    return f
async def ster(r,w):
    p,t=(await r.readline()).decode().split();p=int(p);T[p]=t
    if t=='drop':[x.close() for x in list(P[p])]
    w.write(b'ok');await w.drain();w.close()
async def main():
    for p in T:await asyncio.start_server(przyjmij(p),'127.0.0.1',p)
    await asyncio.start_server(ster,'127.0.0.1',19100);print('pośrednik działa',flush=True);await asyncio.Event().wait()
asyncio.run(main())
