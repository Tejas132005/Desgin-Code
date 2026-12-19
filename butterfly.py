import math, time
from turtle import *

W, H = 600, 550
setup(W, H)
bgcolor("black")
tracer(0)
hideturtle()

# ---- auto-fit: butterfly spans ~784 x 793 px in the reference image ----
IMG_W, IMG_H = 784, 793
MARGIN = 20
SCALE = min((W - 2*MARGIN) / IMG_W, (H - 2*MARGIN) / IMG_H)
CX, CY = 440, 408          # centre of the butterfly in image coords

pensize(max(1, 1.5 * SCALE * 1.4))
DELAY = 0.04

def P(px, py):
    return ((px - CX) * SCALE, (CY - py) * SCALE)

def catmull_closed(pts, n=14):
    out, m = [], len(pts)
    for i in range(m):
        p0, p1, p2, p3 = pts[i-1], pts[i], pts[(i+1) % m], pts[(i+2) % m]
        for j in range(n):
            t = j / n
            t2, t3 = t*t, t*t*t
            out.append(tuple(
                0.5*((2*p1[k]) + (-p0[k]+p2[k])*t +
                     (2*p0[k]-5*p1[k]+4*p2[k]-p3[k])*t2 +
                     (-p0[k]+3*p1[k]-3*p2[k]+p3[k])*t3) for k in (0, 1)))
    return out

def mix(a, b, t):
    return tuple(a[i] + (b[i]-a[i])*t for i in range(3))

def gradient(x, y):
    x, y = x / SCALE, y / SCALE            # back to reference units
    u = max(-1, min(1, x / 400))
    if u < 0:
        c = mix((255, 110, 235), (255, 95, 95), -u)
    else:
        c = mix((80, 170, 255), (150, 80, 255), u)
    if y < -40:
        yw = min(1, (-y - 40) / 260) * (1 - abs(u)*0.55)
        c = mix(c, (255, 225, 100), max(0, min(1, yw*1.3)))
    return "#%02x%02x%02x" % tuple(int(v) for v in c)

def draw_line(pts, color_fn):
    penup(); goto(pts[0])
    for x, y in pts[1:]:
        color(color_fn(x, y)); pendown(); goto(x, y)
    penup()
    update()
    time.sleep(DELAY)

def scaled(outline, root, s):
    rx, ry = root
    pts = [(rx + (x-rx)*s, ry + (y-ry)*s) for x, y in outline]
    pts.append(pts[0])
    return pts

def mirror(pts):
    return [(-x, y) for x, y in pts]

# ---------- wing outlines ----------
upper = [P(*p) for p in [(462,358),(475,290),(560,180),(700,60),(790,15),(830,30),
                         (825,110),(790,250),(770,330),(700,368),(600,370)]]
lower = [P(*p) for p in [(462,372),(580,368),(690,400),(745,500),(735,560),(690,620),
                         (688,670),(735,770),(720,802),(695,770),(670,690),(620,692),
                         (540,650),(480,560),(458,470)]]

up_c, lo_c = catmull_closed(upper), catmull_closed(lower)
up_root, lo_root = P(462, 362), P(462, 372)

wings = [
    (up_c, up_root),
    (mirror(up_c), (-up_root[0], up_root[1])),
    (lo_c, lo_root),
    (mirror(lo_c), (-lo_root[0], lo_root[1])),
]

N = 38
scales = [1 - i*(0.93/N) for i in range(N)]

# ---------- wings ----------
for s in scales:
    for outline, root in wings:
        draw_line(scaled(outline, root, s), gradient)

# ---------- body ----------
body = catmull_closed([P(*p) for p in [(420,320),(418,400),(422,500),(440,548),
                                       (458,500),(462,400),(460,320)]])
bx, by = P(440, 420)
yellow = lambda x, y: "#ffd966"
for i in range(14):
    s = 1 - i*0.07
    pts = [(bx + (x-bx)*s, y) for x, y in body]
    pts.append(pts[0])
    draw_line(pts, yellow)

# ---------- head ----------
hx, hy = P(440, 292)
for r in (22, 16, 10):
    rr = r * SCALE
    penup(); goto(hx, hy - rr); color("#ffd966"); pendown()
    for _ in range(36):
        circle(rr, 10); update()
    penup()
    time.sleep(DELAY)

# ---------- antennae ----------
def antenna(side, col):
    pts = [P(440 + side*8, 280), P(440 + side*35, 200), P(440 + side*70, 130),
           P(440 + side*85, 110), P(440 + side*70, 98), P(440 + side*60, 112)]
    penup(); goto(pts[0]); color(col); pendown()
    for x, y in pts[1:]:
        goto(x, y); update(); time.sleep(DELAY)
    penup()

antenna(-1, "#e8606a")
antenna(1, "#8a4fff")

penup()
goto(0, -20)
color("yellow")
write("!!! I am Butterfly !!!", align="center", font=("Arial", 20, "bold"))

done()