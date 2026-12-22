#!/usr/bin/env python3
# Wstawia rozmowa/modul.html do game/index.html (zaraz za czatem, przed blokiem JEDEN PANEL). Użycie: python3 rozmowa/wstaw.py
import pathlib
R=pathlib.Path(__file__).resolve().parent;f=R.parent/"game"/"index.html";s=f.read_text(encoding="utf8")
m=(R/"modul.html").read_text(encoding="utf8")
A,B="<!-- ROZMOWA: początek","<!-- ROZMOWA: koniec -->\n"
if A in s:i=s.index(A);j=s.index(B)+len(B);s=s[:i]+s[j:]
i=s.index("<!-- JEDEN PANEL: początek");f.write_text(s[:i]+m+s[i:],encoding="utf8");print("wstawiono",len(m)//1024,"KB")
