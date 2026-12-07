#!/usr/bin/env python3
"""Generate the X AI vector identity and PNG exports; standard library only."""
from pathlib import Path
import math, struct, zlib

ROOT = Path(__file__).resolve().parent.parent
INK = (10, 16, 20)
PAPER = (239, 245, 239)
GREEN = (181, 243, 109)
X = [(18, 19), (36, 19), (82, 81), (64, 81)]
Y = [(64, 19), (82, 19), (36, 81), (18, 81)]

class Raster:
    def __init__(self,w,h):
        self.w,self.h=w,h
        self.data=bytearray(bytes(INK)*(w*h))
    def polygon(self,pts,color):
        lo=max(0,math.floor(min(y for x,y in pts)))
        hi=min(self.h,math.ceil(max(y for x,y in pts)))
        for y in range(lo,hi):
            cy=y+.5; xs=[]
            for (x1,y1),(x2,y2) in zip(pts,pts[1:]+pts[:1]):
                if (y1<=cy<y2) or (y2<=cy<y1): xs.append(x1+(cy-y1)*(x2-x1)/(y2-y1))
            xs.sort()
            for a,b in zip(xs[::2],xs[1::2]):
                a=max(0,math.ceil(a-.5));b=min(self.w,math.ceil(b-.5))
                if b>a:self.data[(y*self.w+a)*3:(y*self.w+b)*3]=bytes(color)*(b-a)
    def rect(self,x,y,w,h,c):self.polygon([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],c)
    def mark(self,x,y,s):
        for p in [X,Y]:self.polygon([(x+a*s/100,y+b*s/100) for a,b in p],PAPER)
        self.rect(x+s*.76,y+s*.07,s*.17,s*.17,GREEN)
    def save(self,p):
        def chunk(t,d):return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
        scan=b''.join(b'\0'+self.data[y*self.w*3:(y+1)*self.w*3] for y in range(self.h))
        p.write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',self.w,self.h,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(scan,9))+chunk(b'IEND',b''))

def svg(body,w,h):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="X AI">{body}</svg>\n'
mark='<path fill="#eff5ef" d="M18 19H36L82 81H64Z M64 19H82L36 81H18Z"/><rect x="76" y="7" width="17" height="17" rx="3" fill="#b5f36d"/>'
icon=svg('<rect width="100" height="100" rx="23" fill="#0a1014"/>'+mark,100,100)
lockup=svg('<g>'+mark+'</g><text x="115" y="79" fill="#eff5ef" font-family="Arial,Helvetica,sans-serif" font-size="80" font-weight="700" letter-spacing="-5">AI</text>',230,100)
for rel in ['site/favicon.svg','extension/icons/favicon.svg','brand/mark.svg']:(ROOT/rel).write_text(icon)
for rel in ['site/lockup.svg','extension/icons/lockup.svg','brand/lockup.svg']:(ROOT/rel).write_text(lockup)
for n in [16,32,48,128]:
    r=Raster(n,n);r.mark(0,0,n);r.save(ROOT/f'extension/icons/icon{n}.png')
for rel,n in [('site/favicon-180.png',180),('brand/mark.png',512),('brand/x-ai-source.png',512),('brand/xeet-source.png',512)]:
    r=Raster(n,n);r.mark(0,0,n);r.save(ROOT/rel)

grid=''.join(f'<path d="M{x} 0V640" stroke="#19252b"/>' for x in range(0,1280,80))+''.join(f'<path d="M0 {y}H1280" stroke="#19252b"/>' for y in range(0,640,80))
banner=svg(f'''<defs><linearGradient id="fade"><stop stop-color="#0a1014"/><stop offset="1" stop-color="#111e22"/></linearGradient></defs><rect width="1280" height="640" fill="url(#fade)"/>{grid}<rect x="62" y="62" width="8" height="8" rx="2" fill="#b5f36d"/><text x="87" y="73" fill="#a9bbbd" font-family="Arial,sans-serif" font-size="15" letter-spacing="4">BUILT FOR THE TIMELINE</text><g transform="translate(38 165) scale(2.25)">{mark}</g><text x="295" y="345" fill="#eff5ef" font-family="Arial,Helvetica,sans-serif" font-size="174" font-weight="700" letter-spacing="-10">AI</text><text x="72" y="435" fill="#eff5ef" font-family="Arial,Helvetica,sans-serif" font-size="34" letter-spacing="-1">The timeline is the signal.</text><text x="74" y="480" fill="#94a8ad" font-family="Arial,sans-serif" font-size="18">Token discovery. Market context. Your next move.</text><path d="M760 420L815 362L860 386L921 265L970 295L1040 166L1125 184L1207 82" fill="none" stroke="#b5f36d" stroke-width="3"/><circle cx="1040" cy="166" r="7" fill="#b5f36d"/><circle cx="921" cy="265" r="5" fill="#0a1014" stroke="#b5f36d" stroke-width="2"/><path d="M72 554H1208" stroke="#334149"/><text x="74" y="588" fill="#94a8ad" font-family="Arial,sans-serif" font-size="13" letter-spacing="2">X AI / INDEPENDENT EXPERIMENTAL PROJECT</text><text x="1138" y="588" fill="#b5f36d" font-family="Arial,sans-serif" font-size="13">v0.1.0</text>''',1280,640)
(ROOT/'.github/banner.svg').write_text(banner)
(ROOT/'brand/banner.svg').write_text(banner)
# Raster social preview: geometric X / A / I, with the same palette.
r=Raster(1200,630)
for x in range(0,1200,60):r.rect(x,0,1,630,(22,34,40))
for y in range(0,630,60):r.rect(0,y,1200,1,(22,34,40))
r.mark(120,140,340)
r.polygon([(510,415),(600,205),(647,205),(737,415),(686,415),(623,258),(560,415)],PAPER)
r.rect(563,342,120,35,PAPER);r.rect(786,205,48,210,PAPER)
r.rect(100,510,1000,2,(49,67,73));r.rect(100,550,250,6,GREEN)
r.save(ROOT/'site/og.png');r.save(ROOT/'.github/banner.png')
print('Generated X AI brand assets')
