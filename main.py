#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat. Pure-stdlib 1024x1024
caption-free PNG: a frantic twin-bell clock rings, sweats and blasts
a trumpet at a huge orange cat sleeping through it, paw over ear.
Maximum effort, zero effect. Writes entry.png to MAKEFUN_OUTPUT_DIR."""
import math, os, struct, zlib
W=H=1024; px=bytearray(W*H*3)
def put(x,y,c):
 if 0<=x<W and 0<=y<H:
  i=(y*W+x)*3; px[i:i+3]=bytes(c)
def E(cx,cy,rx,ry,c):
 for y in range(int(cy-ry),int(cy+ry)+1):
  for x in range(int(cx-rx),int(cx+rx)+1):
   if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1: put(x,y,c)
def R(cx,cy,r,t,c,a0=0,a1=360):
 n=int(r*8)+40
 for s in range(n+1):
  a=math.radians(a0+(a1-a0)*s/n)
  for k in range(-t//2,t//2+1): put(int(cx+(r+k)*math.cos(a)),int(cy+(r+k)*math.sin(a)),c)
def L(x0,y0,x1,y1,t,c):
 n=int(max(abs(x1-x0),abs(y1-y0)))+1
 for s in range(n+1): E(x0+(x1-x0)*s/n,y0+(y1-y0)*s/n,t/2,t/2,c)
def T(p,q,r,c):
 d=(q[1]-r[1])*(p[0]-r[0])+(r[0]-q[0])*(p[1]-r[1])
 for y in range(int(min(p[1],q[1],r[1])),int(max(p[1],q[1],r[1]))+1):
  for x in range(int(min(p[0],q[0],r[0])),int(max(p[0],q[0],r[0]))+1):
   a=((q[1]-r[1])*(x-r[0])+(r[0]-q[0])*(y-r[1]))/d
   b=((r[1]-p[1])*(x-r[0])+(p[0]-r[0])*(y-r[1]))/d
   if a>=0 and b>=0 and a+b<=1: put(x,y,c)
def rect(x0,y0,x1,y1,c):
 for y in range(y0,y1):
  for x in range(x0,x1): put(x,y,c)
WALL=(250,238,214);FLOOR=(222,184,138);RUG=(178,84,72);RUG2=(196,108,92)
CAT=(240,140,44);CATD=(214,104,28);CREAM=(255,240,214);RED=(206,48,44)
DARK=(52,40,36);GOLD=(244,190,60);BLUE=(90,160,220);WHITE=(255,255,250)
rect(0,0,W,700,WALL);rect(0,700,W,H,FLOOR)
E(540,880,470,120,RUG);E(540,880,400,92,RUG2)
rect(742,70,972,330,(190,224,245))
for a in [(742,70,972,92),(742,308,972,330),(742,70,764,330),(950,70,972,330),(846,70,868,330)]:
 rect(*a,(150,110,80))
E(915,140,42,42,GOLD)
# cat: huge, curled, dead asleep
E(700,800,285,130,CAT);E(700,845,250,85,CATD)
for i,dx in enumerate((-150,-70,20,110)): R(700+dx,800,118-i*6,16,CATD,200,320)
E(478,768,108,92,CAT)
T((404,716),(392,620),(468,676),CAT);T((492,676),(556,612),(562,714),CAT)
T((416,700),(410,648),(450,682),(250,180,170));T((512,680),(544,640),(546,700),(250,180,170))
E(478,806,58,40,CREAM)
R(428,756,26,9,DARK,15,165);R(524,756,26,9,DARK,15,165)
T((466,786),(490,786),(478,800),(226,110,120));R(478,806,20,7,DARK,20,160)
for s in (-1,1):
 for dy in (-12,0,12): L(478+s*44,796+dy,478+s*140,790+dy*2,5,(120,90,70))
E(560,884,96,40,CAT);E(620,884,40,34,CREAM)
R(880,830,105,44,CAT,-40,190);R(880,830,105,16,CATD,120,190)
L(600,760,520,690,52,CAT);E(512,686,44,36,CREAM)  # paw over ear
# clock: small and frantic
cx,cy=205,700
L(cx-70,cy+105,cx-105,cy+185,20,DARK);L(cx+70,cy+105,cx+105,cy+185,20,DARK)
E(cx-112,cy+192,34,14,DARK);E(cx+112,cy+192,34,14,DARK)
E(cx-105,cy-128,58,42,GOLD);E(cx+105,cy-128,58,42,GOLD)
L(cx-60,cy-105,cx-95,cy-140,16,DARK);L(cx+60,cy-105,cx+95,cy-140,16,DARK)
E(cx,cy-150,18,18,RED);E(cx,cy,128,128,RED);E(cx,cy,106,106,WHITE)
for k in range(12):
 a=math.radians(k*30)
 L(cx+82*math.cos(a),cy+82*math.sin(a),cx+96*math.cos(a),cy+96*math.sin(a),8,DARK)
L(cx,cy,cx+8,cy-78,13,DARK);L(cx,cy,cx+62,cy+30,13,DARK);E(cx,cy,13,13,RED)
E(cx-38,cy-34,17,21,DARK);E(cx+38,cy-34,17,21,DARK)
E(cx-32,cy-42,6,7,WHITE);E(cx+44,cy-42,6,7,WHITE)
E(cx,cy+58,26,32,(120,30,30));E(cx,cy+76,16,12,(240,130,140))
L(cx-118,cy+30,cx-185,cy-60,22,RED);L(cx-185,cy-60,cx-185,cy-150,10,DARK)
T((cx-185,cy-150),(cx-185,cy-100),(cx-118,cy-125),RED)
L(cx+118,cy+20,cx+185,cy-10,22,RED)
T((cx+185,cy-34),(cx+185,cy+16),(cx+285,cy-9),GOLD);rect(cx+150,cy-16,cx+200,cy-2,GOLD)
for rr in (60,105,150): R(cx+300,cy-9,rr,13,BLUE,-48,48)
for sx,sy in ((60,480),(330,470),(105,430),(300,420)):
 E(sx,sy,13,20,BLUE);T((sx-12,sy-8),(sx+12,sy-8),(sx,sy-38),BLUE)
for mx,my,a in ((52,540,-30),(360,540,30),(70,620,-60),(345,625,60)):
 L(mx,my,mx+44*math.cos(math.radians(a)),my+44*math.sin(math.radians(a)),10,DARK)
def main():
 raw=b"".join(b"\x00"+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
 def chunk(tag,data):
  return struct.pack(">I",len(data))+tag+data+struct.pack(">I",zlib.crc32(tag+data)&0xFFFFFFFF)
 png=(b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",W,H,8,2,0,0,0))
      +chunk(b"IDAT",zlib.compress(raw,9))+chunk(b"IEND",b""))
 out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output");os.makedirs(out,exist_ok=True)
 open(os.path.join(out,"entry.png"),"wb").write(png)
 print(f"entry.png {W}x{H} {len(png)} bytes")
if __name__=="__main__": main()
