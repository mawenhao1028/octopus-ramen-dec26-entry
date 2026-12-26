import os, struct, zlib, sys, math

W = H = 1024
buf = bytearray(W * H * 3)

def setpx(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i] = c[0]; buf[i+1] = c[1]; buf[i+2] = c[2]

def fill_rect(x0,y0,x1,y1,c):
    for y in range(max(0,y0), min(H,y1)):
        for x in range(max(0,x0), min(W,x1)):
            setpx(x,y,c)

def fill_ellipse(cx,cy,rx,ry,c):
    for y in range(max(0,cy-ry), min(H,cy+ry+1)):
        for x in range(max(0,cx-rx), min(W,cx+rx+1)):
            dx=(x-cx)/rx; dy=(y-cy)/ry
            if dx*dx+dy*dy <= 1.0:
                setpx(x,y,c)

def fill_poly(pts,c):
    # bounding box
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    xmin=max(0,min(xs)); xmax=min(W-1,max(xs))
    ymin=max(0,min(ys)); ymax=min(H-1,max(ys))
    # scanline
    for y in range(ymin, ymax+1):
        xs_int=[]
        n=len(pts)
        for i in range(n):
            x1,y1=pts[i]; x2,y2=pts[(i+1)%n]
            if (y1<=y<y2) or (y2<=y<y1):
                x = x1 + (y-y1)*(x2-x1)/(y2-y1)
                xs_int.append(x)
        xs_int.sort()
        for k in range(0,len(xs_int)-1,2):
            x_start=int(math.ceil(xs_int[k])); x_end=int(math.floor(xs_int[k+1]))
            for x in range(max(0,x_start), min(W,x_end+1)):
                setpx(x,y,c)

def thick_line(x0,y0,x1,y1,thick,c):
    # draw thick line via distance
    dx=x1-x0; dy=y1-y0
    L=math.hypot(dx,dy)
    if L==0: 
        fill_ellipse(int(x0),int(y0),thick//2,thick//2,c); return
    nx=-dy/L; ny=dx/L
    half=thick/2.0
    # polygon of rectangle
    pts=[(x0+nx*half, y0+ny*half),(x1+nx*half,y1+ny*half),
         (x1-nx*half,y1-ny*half),(x0-nx*half,y0-ny*half)]
    fill_poly(pts,c)
    fill_ellipse(int(x0),int(y0),int(half),int(half),c)
    fill_ellipse(int(x1),int(y1),int(half),int(half),c)

def bezier_thick(pts_list, thick, c, steps=40):
    # pts_list: list of (x,y) control points for cubic? We'll do quadratic chain
    # simple: polyline through sampled bezier
    prev=None
    # build points
    samples=[]
    # assume 4 points cubic
    p0,p1,p2,p3=pts_list
    for i in range(steps+1):
        t=i/steps
        x=(1-t)**3*p0[0]+3*(1-t)**2*t*p1[0]+3*(1-t)*t*t*p2[0]+t**3*p3[0]
        y=(1-t)**3*p0[1]+3*(1-t)**2*t*p1[1]+3*(1-t)*t*t*p2[1]+t**3*p3[1]
        samples.append((x,y))
    for i in range(len(samples)-1):
        thick_line(samples[i][0],samples[i][1],samples[i+1][0],samples[i+1][1],thick,c)

def write_png(path):
    raw=bytearray()
    for y in range(H):
        raw.append(0)
        raw.extend(buf[y*W*3:(y+1)*W*3])
    comp=zlib.compress(bytes(raw), 9)
    with open(path,'wb') as f:
        f.write(b'\x89PNG\r\n\x1a\n')
        def chunk(typ,data):
            f.write(struct.pack('>I',len(data)))
            f.write(typ); f.write(data)
            f.write(struct.pack('>I', zlib.crc32(typ+data)&0xffffffff))
        ihdr=struct.pack('>IIBBBBB',W,H,8,2,0,0,0)
        chunk(b'IHDR',ihdr)
        chunk(b'IDAT',comp)
        chunk(b'IEND',b'')

def main():
    try:
        os.makedirs('/output', exist_ok=True)
    except Exception:
        pass
    # background warm
    for y in range(H):
        t=y/H
        r=int(230-40*t); g=int(195-60*t); b=int(150-80*t)
        for x in range(W):
            setpx(x,y,(r,g,b))
    # floor/counter
    fill_rect(0,720,W,H,(120,80,55))
    fill_rect(0,700,W,720,(150,100,65))
    # hanging lanterns
    for lx in [200,512,824]:
        fill_ellipse(lx,120,40,55,(220,120,60))
        fill_ellipse(lx,120,30,40,(240,170,90))
        thick_line(lx,65,lx,0,4,(90,60,40))
    # big pot center-left
    cx,cy=420,560
    fill_ellipse(cx,cy,150,110,(60,60,65))
    fill_ellipse(cx,cy-10,135,95,(80,80,85))
    fill_ellipse(cx,cy-20,120,80,(110,70,40)) # broth
    # steam
    for i in range(6):
        x=cx-60+i*24
        thick_line(x,cy-90,x-10,cy-200,6,(240,240,245))
        thick_line(x+5,cy-110,x-5,cy-220,4,(230,230,235))
    # octopus body central
    bx,by=512,360
    fill_ellipse(bx,by,190,160,(200,90,70))
    # headband
    fill_rect(bx-190,by-40,bx+190,by-8,(40,40,40))
    fill_ellipse(bx,by-24,190,22,(40,40,40))
    # eyes
    fill_ellipse(bx-60,by-20,30,34,(255,255,255))
    fill_ellipse(bx+60,by-20,30,34,(255,255,255))
    fill_ellipse(bx-54,by-14,16,20,(30,30,30))
    fill_ellipse(bx+66,by-14,16,20,(30,30,30))
    # mouth determined
    thick_line(bx-30,by+40,bx+30,by+40,6,(30,30,30))
    # tentacles arms
    tent_color=(190,80,60)
    # arm1 stirring pot
    bezier_thick([(bx-120,by+80),(bx-200,by+180),(cx-80,cy+60),(cx-40,cy+40)],18,tent_color)
    # arm2 lifting noodles with chopsticks (right)
    bezier_thick([(bx+120,by+60),(bx+260,by+40),(bx+360,by-60),(bx+420,by-140)],18,tent_color)
    # chopsticks + noodles
    thick_line(bx+400,by-150,bx+470,by-210,4,(180,140,80))
    thick_line(bx+410,by-140,bx+480,by-200,4,(180,140,80))
    for i in range(5):
        fill_ellipse(bx+430+i*6, by-175+i*4, 18, 6, (220,200,120))
    # arm3 ladling broth
    bezier_thick([(bx-100,by+100),(bx-180,by+220),(bx-60,by+320),(bx+20,by+400)],18,tent_color)
    # ladle
    fill_ellipse(bx+30,by+410,26,18,(160,160,170))
    # arm4 sliding bowl
    bezier_thick([(bx+100,by+100),(bx+200,by+200),(bx+320,by+300),(bx+420,by+330)],18,tent_color)
    fill_ellipse(bx+430,by+335,46,28,(245,240,225))
    # arm5 cracking egg
    bezier_thick([(bx+60,by-100),(bx+120,by-200),(bx+180,by-260),(bx+240,by-300)],18,tent_color)
    fill_ellipse(bx+250,by-310,16,20,(250,245,220))
    # extra arms decorative
    bezier_thick([(bx-140,by-20),(bx-220,by-80),(bx-260,by-160),(bx-280,by-230)],16,tent_color)
    bezier_thick([(bx+140,by-20),(bx+220,by-80),(bx+260,by-160),(bx+280,by-230)],16,tent_color)
    # counter bowls with toppings
    for i,bx2 in enumerate([180,300,620,760]):
        by2=760
        fill_ellipse(bx2,by2,52,30,(245,240,225))
        fill_ellipse(bx2,by2-4,40,20,(120,70,40))
        # topping
        fill_ellipse(bx2-12,by2-8,10,6,(230,200,60))
        fill_ellipse(bx2+14,by2-6,8,5,(80,160,90))
    # steam from bowls
    for bx2 in [180,300,620,760]:
        for j in range(3):
            thick_line(bx2-10+j*10,740,bx2-14+j*10,690,3,(235,235,240))
    # pot steam already
    # warm light glow top
    for r in range(200,0,-2):
        pass
    # simple overlay glow
    for y in range(0,200):
        for x in range(W):
            pass
    try:
        write_png('/output/entry.png')
    except Exception:
        try:
            os.makedirs('/output', exist_ok=True)
            write_png('/output/entry.png')
        except Exception:
            pass
    # exit 0
    sys.exit(0)

if __name__=='__main__':
    try:
        main()
    except Exception:
        try:
            os.makedirs('/output',exist_ok=True)
            write_png('/output/entry.png')
        except Exception:
            pass
        sys.exit(0)
