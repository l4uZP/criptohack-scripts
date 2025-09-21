from Crypto.Util.number import *

label = "label"

flag=""
for v in label:
    o = ord(v) ^ 13
    flag = flag + chr(o)
    
print("crypto{"+flag+"}")