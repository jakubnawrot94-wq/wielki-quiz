import sys,time,traceback,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import argparse;a=argparse.ArgumentParser();a.add_argument('names',nargs='*');a.add_argument('-w',type=int,default=640);a.add_argument('-s',type=int,default=12);a.add_argument('-o',default='/home/claude/render/prev');a.add_argument('--skip',action='store_true');a.add_argument('--maska',action='store_true');A=a.parse_args()
os.makedirs(A.o,exist_ok=True)
import contextlib,io,props
from kit import *
import kit
SC={}
for f in sorted(os.listdir(os.path.dirname(os.path.abspath(__file__)))):
    if f.startswith('sc_') and f.endswith('.py') and f!='sc_biblioteka.py':SC.update({k[2:]:v for k,v in vars(__import__(f[:-3])).items() if k.startswith('s_')})
for n in (A.names or SC):
    out=f'{A.o}/{n}'
    if A.skip and os.path.exists(out+('.npy' if A.maska else '.png')):continue
    t=time.time()
    try:
        kit.reset(sum(map(ord,n)));post=SC[n]() or {};tb=time.time()-t
        fd=os.dup(1);dn=os.open('/dev/null',os.O_WRONLY);os.dup2(dn,1)
        try:kit.maska(out) if A.maska else render(A.w,A.w*9//16,A.s,out,post)
        finally:os.dup2(fd,1)
        print(n,f'build {tb:.0f}s total {time.time()-t:.0f}s',flush=True)
    except Exception:print('BLAD',n);traceback.print_exc()
