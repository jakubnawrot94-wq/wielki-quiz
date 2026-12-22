#!/usr/bin/env python3
# Podmienia w skompilowanym manifeście atrybut-atrapę android:maxLines (0x01010153) na android:foregroundServiceType (0x01010599), którego aapt z API 23 nie zna.
# Oba numery są największe w swoim elemencie, więc kolejność atrybutów wymagana przez Androida się nie zmienia. Użycie: typ_uslugi.py gra.apk
import sys,struct,zipfile,shutil,os
p=sys.argv[1];t=p+".tmp";STARY,NOWY=struct.pack("<I",0x01010153),struct.pack("<I",0x01010599)
with zipfile.ZipFile(p) as z,zipfile.ZipFile(t,"w") as w:
    for i in z.infolist():
        d=z.read(i)
        if i.filename=="AndroidManifest.xml":
            assert d.count(STARY)==1,"atrapa maxLines powinna być w manifeście dokładnie raz";d=d.replace(STARY,NOWY)
        w.writestr(i,d,compress_type=i.compress_type)
shutil.move(t,p);print("typ usługi: mikrofon + odtwarzanie")
