import os,sys
BASE=os.path.dirname(os.path.abspath(__file__))
files=[f for f in os.listdir(BASE) if os.path.isfile(os.path.join(BASE,f))]
ok=True
for f in files:
    sz=os.path.getsize(os.path.join(BASE,f))
    print(("OK" if sz>0 else "FAIL"),f,sz,"bytes")
    if sz==0: ok=False
expected={"EP040.md","EP041.md","EP042.md","state.json","check.py"}
missing=expected-set(files)
if missing:
    print("MISSING",missing); ok=False
else:
    print("All expected files present")
sys.exit(0 if ok else 1)
