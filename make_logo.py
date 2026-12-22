#!/usr/bin/env python3
"""Generate the Washstone logo: a mining canary perched on a Koblitz wampum belt,
with a three-fold (GLV endomorphism, cube roots of unity) ring behind it."""
import math, sys

GOLD, DEEP, CRIMSON, SHELL, INK = "#e8b400", "#b88700", "#b3202f", "#f4efe3", "#8b7a63"
o = []
a = o.append
a('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" role="img" aria-labelledby="title">')
a('<title id="title">Washstone logo: a mining canary on a wampum belt</title>')

# GLV undertone: three arcs rotated by 120 degrees (the order-3 endomorphism x -> beta*x)
a('<g fill="none" stroke="%s" stroke-width="2.4" stroke-linecap="round" opacity=".45">' % CRIMSON)
R, CX, CY = 51, 60, 56
for k in range(3):
    c = math.radians(-90 + 120 * k)
    s0, s1 = c - math.radians(42), c + math.radians(42)
    a('<path d="M%.1f %.1f A%d %d 0 0 1 %.1f %.1f"/>' % (CX + R*math.cos(s0), CY + R*math.sin(s0), R, R, CX + R*math.cos(s1), CY + R*math.sin(s1)))
a('</g>')
# faint three-fold spokes
a('<g stroke="%s" stroke-width="1" opacity=".18">' % CRIMSON)
for k in range(3):
    a('<line transform="rotate(%d 60 56)" x1="60" y1="56" x2="60" y2="12"/>' % (k * 120))
a('</g>')

# miner's cage: hanging ring, dome and bars
a('<g fill="none" stroke="%s" stroke-width="2" stroke-linecap="round">' % INK)
a('<path d="M60 4 v6"/><circle cx="60" cy="3.6" r="2.2"/>')
a('<path d="M34 54 C34 22 86 22 86 54"/>')
for x in (40, 50, 60, 70, 80):
    t = (x - 60) / 26
    ytop = 54 - 30 * math.sqrt(max(0, 1 - t * t))
    a('<path d="M%d %.1f V80" stroke-width="1.3" opacity=".55"/>' % (x, ytop + 4))
a('</g>')

# canary: body, head, wing, tail, beak, eye, legs
a('<g>')
a('<path d="M44 66 L34 76 L48 72 Z" fill="%s"/>' % DEEP)                                  # tail
a('<ellipse cx="60" cy="63" rx="17" ry="12" fill="%s"/>' % GOLD)                          # body
a('<circle cx="71" cy="53" r="9" fill="%s"/>' % GOLD)                                     # head
a('<path d="M79 52 L88 55 L79 58 Z" fill="#e8742a"/>')                                    # beak
a('<circle cx="73.5" cy="51.5" r="1.7" fill="#1b1410"/>')                                # eye
a('<path d="M50 62 C56 54 66 56 68 64 C62 70 54 70 50 62 Z" fill="%s"/>' % DEEP)          # wing
a('<path d="M56 74 v6 M64 74 v6" stroke="#e8742a" stroke-width="1.8" stroke-linecap="round"/>')
a('</g>')

# wampum belt (the perch): crimson and shell beads, with a three-fold diamond motif
bx0, by0, rows, cols, r, pitch = 27.0, 83.0, 3, 14, 2.4, 5.6
a('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="3" fill="#4a0f1a"/>' %
  (bx0 - 2.5, by0 - 2.8, cols * pitch + 5.2 - 0.4, rows * pitch + 3.6))
for j in range(rows):
    for i in range(cols):
        cx = bx0 + i * pitch + r
        cy = by0 + j * pitch + r
        # three-fold motif: diamonds every 3rd bead, offset by row (period 3 ~ cube root of unity)
        on = ((i + j) % 3 == 0) or (j == 1 and i % 3 == 1)
        a('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (cx, cy, r, CRIMSON if on else SHELL))
# fringe
a('<g stroke="%s" stroke-width="1.4" stroke-linecap="round">' % INK)
for i in range(0, cols, 2):
    x = bx0 + i * pitch + r
    a('<path d="M%.1f 101 v6"/>' % x)
a('</g>')
a('</svg>')
open(sys.argv[1], "w").write("\n".join(o) + "\n")
