#!/usr/bin/env python3
# Wstawia synchro/modul.html do game/index.html (przed blokiem PŁYNNOŚĆ). Użycie: python3 synchro/wstaw.py
import pathlib
R=pathlib.Path(__file__).resolve().parent;f=R.parent/"game"/"index.html";s=f.read_text(encoding="utf8")
m=(R/"modul.html").read_text(encoding="utf8").replace("@@PODPIS@@",(R/"podpis.min.js").read_text(encoding="utf8").strip().replace("</","<\\/"))
A,B="<!-- SYNCHRONIZACJA: początek","<!-- SYNCHRONIZACJA: koniec -->\n"
if A in s:i=s.index(A);j=s.index(B)+len(B);s=s[:i]+s[j:]
i=s.index("<!-- PŁYNNOŚĆ: początek");f.write_text(s[:i]+m+s[i:],encoding="utf8");print("wstawiono",len(m)//1024,"KB")
