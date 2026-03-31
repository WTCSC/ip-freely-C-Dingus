import sys
import math
import subprocess
t=input()
t.strip()
t=t.split(".")
if len(t) != 4:
    print("incorrect amount of sections")
    sys.exit(0)
q=t[3].split("/")
t[3]=q[0]
q=2**(32-int(q[1]))
r=[1,1,1,1]
for i in range(len(r)-1,-1,-1):
    z=256-int(t[i])
    if z<q:
        r[i]=z
        q-=z
        q=math.ceil(q/2**(8))
    else:
        r[i]=q
        break
t[0] = int(t[0])
t[1] = int(t[1])
t[2] = int(t[2])
t[3] = int(t[3])
for x in range(0,r[0]):
    for y in range(0,r[1]):
        for z in range(0,r[2]):
            for w in range(0,r[3]):
                g=f"{t[0]+x}.{t[1]+y}.{t[2]+z}.{t[3]+w}"
                subprocess.run(["ping", "-c", "1", "-W", "1", g])
