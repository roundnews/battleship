from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.lib import colors
from math import cos, sin, radians

CELL = 5 * mm
W, H = landscape(A4)

MARGIN = 3 * CELL
GUTTER = 3 * CELL
PLAYER_W_CELLS = 25
PLAYER_W = PLAYER_W_CELLS * CELL

CONTENT_SHIFT_Y = 2 * CELL

BOARD_N = 9
BOARD_SIZE = BOARD_N * CELL

INNER_GAP_CELLS = 1
LEGEND_W_CELLS = 6
CONTENT_W_CELLS = BOARD_N + INNER_GAP_CELLS + LEGEND_W_CELLS

TITLE_C = 2
GAP_A  = 1
LABEL1_C = 3
GAP_B  = 1
BOARD1_C = 9
GAP_C  = 1
LABEL2_C = 3
GAP_D  = 1
BOARD2_C = 9

BLOCK_CELLS = TITLE_C + GAP_A + LABEL1_C + GAP_B + BOARD1_C + GAP_C + LABEL2_C + GAP_D + BOARD2_C
USABLE_H = H - 2 * MARGIN
USABLE_H_CELLS = int(round(USABLE_H / CELL))
FREE_CELLS = USABLE_H_CELLS - BLOCK_CELLS
TOP_OFF = FREE_CELLS // 2
BOT_OFF = FREE_CELLS - TOP_OFF
assert TOP_OFF == BOT_OFF

LEGEND_H_CELLS = BOARD1_C + GAP_C + LABEL2_C + GAP_D + BOARD2_C

SHIFT_RIGHT_CELLS = 1
LEFT_PAD_CELLS = (PLAYER_W_CELLS - CONTENT_W_CELLS) // 2 + SHIFT_RIGHT_CELLS

OUT_PATH = "battleship_ro.pdf"

def draw_notebook_grid(c):
    c.saveState()
    c.setStrokeColor(colors.Color(0.9, 0.9, 0.9))
    c.setLineWidth(0.3)
    x = 0.0
    while x <= W + 0.01:
        c.line(x, 0, x, H)
        x += CELL
    y = 0.0
    while y <= H + 0.01:
        c.line(0, y, W, y)
        y += CELL
    c.restoreState()

def draw_cut_guide(c):
    c.saveState()
    c.setStrokeColor(colors.Color(0.87, 0.87, 0.87))
    c.setLineWidth(0.5)
    c.setDash(1, 4)
    c.line(W/2, MARGIN, W/2, H - MARGIN)
    c.restoreState()

def draw_board(c, x0, y0):
    c.saveState()
    c.setStrokeColor(colors.Color(0.15, 0.15, 0.15))
    c.setLineWidth(0.85)
    c.rect(x0, y0, BOARD_SIZE, BOARD_SIZE, stroke=1, fill=0)
    for i in range(1, BOARD_N):
        c.line(x0 + i*CELL, y0, x0 + i*CELL, y0 + BOARD_SIZE)
        c.line(x0, y0 + i*CELL, x0 + BOARD_SIZE, y0 + i*CELL)
    c.restoreState()

    c.saveState()
    c.setFillColor(colors.Color(0.15, 0.15, 0.15))
    c.setFont("Helvetica", 9)
    for i, ch in enumerate("ABCDEFGH", start=1):
        c.drawCentredString(x0 + (i + 0.5)*CELL, y0 + (BOARD_N - 0.5)*CELL - 3, ch)
    for i in range(1, 9):
        c.drawCentredString(x0 + 0.5*CELL, y0 + (BOARD_N - 1 - i + 0.5)*CELL - 3, str(i))
    c.restoreState()

def draw_ship_cells(c, x, y, n):
    c.saveState()
    c.setStrokeColor(colors.Color(0.15, 0.15, 0.15))
    c.setLineWidth(0.85)
    c.setFillColor(colors.Color(0.7, 0.7, 0.7))
    for i in range(n):
        c.rect(x + i*CELL, y, CELL, CELL, stroke=1, fill=1)
    c.restoreState()

def draw_shot_cell(c, x, y, hit):
    c.saveState()
    c.setStrokeColor(colors.Color(0.15, 0.15, 0.15))
    c.setLineWidth(0.85)
    c.rect(x, y, CELL, CELL, stroke=1, fill=0)
    if hit:
        pad = 0.18 * CELL
        c.setLineWidth(1.5)
        c.line(x + pad, y + pad, x + CELL - pad, y + CELL - pad)
        c.line(x + pad, y + CELL - pad, x + CELL - pad, y + pad)
    else:
        r = 0.17 * CELL
        c.setFillColor(colors.Color(0.15, 0.15, 0.15))
        c.circle(x + CELL/2, y + CELL/2, r, stroke=0, fill=1)
    c.restoreState()

def draw_player(c, player_x0, player_y0, label):
    x_content = player_x0 + LEFT_PAD_CELLS * CELL
    y_top = player_y0 + USABLE_H - TOP_OFF * CELL

    c.saveState()
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(x_content, y_top - 1*CELL, f"JUCATOR {label}")
    c.restoreState()

    label1_bottom = y_top - (TITLE_C + GAP_A + LABEL1_C) * CELL
    label1_text_y = label1_bottom + 1*CELL
    c.saveState()
    c.setFillColor(colors.black)
    c.setFont("Helvetica-BoldOblique", 11)
    c.drawString(x_content, label1_text_y, "Flota ta")
    c.restoreState()

    board1_bottom = y_top - (TITLE_C + GAP_A + LABEL1_C + GAP_B + BOARD1_C) * CELL
    draw_board(c, x_content, board1_bottom)

    label2_bottom = y_top - (TITLE_C + GAP_A + LABEL1_C + GAP_B + BOARD1_C + GAP_C + LABEL2_C) * CELL
    label2_text_y = label2_bottom + 1*CELL
    c.saveState()
    c.setFillColor(colors.black)
    c.setFont("Helvetica-BoldOblique", 11)
    c.drawString(x_content, label2_text_y, "Lovituri trase")
    c.restoreState()

    board2_bottom = y_top - (TITLE_C + GAP_A + LABEL1_C + GAP_B + BOARD1_C + GAP_C + LABEL2_C + GAP_D + BOARD2_C) * CELL
    draw_board(c, x_content, board2_bottom)

    legend_x = x_content + BOARD_SIZE + INNER_GAP_CELLS * CELL
    legend_top = board1_bottom + BOARD_SIZE
    legend_bottom = board2_bottom

    c.saveState()
    c.setStrokeColor(colors.Color(0.15, 0.15, 0.15))
    c.setLineWidth(0.85)
    c.rect(legend_x, legend_bottom, LEGEND_W_CELLS * CELL, LEGEND_H_CELLS * CELL, stroke=1, fill=0)
    c.restoreState()

    lx = legend_x + 1*CELL
    y = legend_top - 1*CELL

    c.saveState()
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(lx, y, "Legenda")
    c.restoreState()
    y -= 2*CELL

    c.saveState()
    c.setFillColor(colors.black)
    c.setFont("Helvetica", 10)
    ships = [("Cuirasat (4)", 4), ("Crucisator (3)", 3), ("Distrugator (2)", 2), ("Submarin (1)", 1)]
    for name, n in ships:
        c.drawString(lx, y, name)
        draw_ship_cells(c, lx, y - 2*CELL, n)
        y -= 3*CELL

    y -= 1*CELL  # shift miss/hit block down

    c.drawString(lx, y, "Ratat")
    draw_shot_cell(c, lx, y - 2*CELL, hit=False)
    y -= 3*CELL
    c.drawString(lx, y, "Lovit")
    draw_shot_cell(c, lx, y - 2*CELL, hit=True)
    c.restoreState()

def _poly(c, pts, stroke=1, fill=1):
    p = c.beginPath()
    p.moveTo(pts[0][0], pts[0][1])
    for x, y in pts[1:]:
        p.lineTo(x, y)
    p.close()
    c.drawPath(p, stroke=stroke, fill=fill)

def draw_pencil(c, tip_x, tip_y, angle_deg=135):
    ang = radians(angle_deg)
    dx, dy = cos(ang), sin(ang)
    px, py = cos(ang + radians(90)), sin(ang + radians(90))
    length = 2.6 * CELL
    half_w = 0.09 * CELL
    tip = (tip_x, tip_y)
    wood_end = (tip_x - 0.48*CELL*dx, tip_y - 0.48*CELL*dy)
    body_end = (tip_x - (length - 0.65*CELL)*dx, tip_y - (length - 0.65*CELL)*dy)
    eraser_end = (tip_x - length*dx, tip_y - length*dy)

    c.saveState()
    c.setStrokeColor(colors.Color(0.55, 0.55, 0.55))
    c.setLineWidth(0.45)

    b1 = (body_end[0] + half_w*px, body_end[1] + half_w*py)
    b2 = (wood_end[0] + half_w*px, wood_end[1] + half_w*py)
    b3 = (wood_end[0] - half_w*px, wood_end[1] - half_w*py)
    b4 = (body_end[0] - half_w*px, body_end[1] - half_w*py)
    c.setFillColor(colors.Color(0.72, 0.72, 0.72))
    _poly(c, [b1, b2, b3, b4], stroke=1, fill=1)

    ferrule_len = 0.28 * CELL
    f_start = (eraser_end[0], eraser_end[1])
    f_end   = (eraser_end[0] + ferrule_len*dx, eraser_end[1] + ferrule_len*dy)
    f1 = (f_start[0] + half_w*px, f_start[1] + half_w*py)
    f2 = (f_end[0] + half_w*px, f_end[1] + half_w*py)
    f3 = (f_end[0] - half_w*px, f_end[1] - half_w*py)
    f4 = (f_start[0] - half_w*px, f_start[1] - half_w*py)
    c.setFillColor(colors.Color(0.82, 0.82, 0.82))
    _poly(c, [f1, f2, f3, f4], stroke=1, fill=1)

    eraser_len = 0.28 * CELL
    e_start = (eraser_end[0] - eraser_len*dx, eraser_end[1] - eraser_len*dy)
    e_end   = (eraser_end[0], eraser_end[1])
    e1 = (e_start[0] + half_w*px, e_start[1] + half_w*py)
    e2 = (e_end[0] + half_w*px, e_end[1] + half_w*py)
    e3 = (e_end[0] - half_w*px, e_end[1] - half_w*py)
    e4 = (e_start[0] - half_w*px, e_start[1] - half_w*py)
    c.setFillColor(colors.Color(0.80, 0.80, 0.80))
    _poly(c, [e1, e2, e3, e4], stroke=1, fill=1)

    tip_w = half_w * 1.10
    w1 = (wood_end[0] + tip_w*px, wood_end[1] + tip_w*py)
    w2 = (wood_end[0] - tip_w*px, wood_end[1] - tip_w*py)
    c.setFillColor(colors.Color(0.84, 0.84, 0.84))
    _poly(c, [w1, tip, w2], stroke=1, fill=1)

    g_tip = (tip_x + 0.10*CELL*dx, tip_y + 0.10*CELL*dy)
    g_w = half_w * 0.55
    g1 = (tip_x - 0.08*CELL*dx + g_w*px, tip_y - 0.08*CELL*dy + g_w*py)
    g2 = (tip_x - 0.08*CELL*dx - g_w*px, tip_y - 0.08*CELL*dy - g_w*py)
    c.setFillColor(colors.Color(0.35, 0.35, 0.35))
    _poly(c, [g1, g_tip, g2], stroke=1, fill=1)

    c.restoreState()

def draw_footer_signature(c):
    c.saveState()
    c.setFillColor(colors.Color(0.45, 0.45, 0.45))
    c.setFont("Helvetica-Oblique", 8)
    text = "https://github.com/roundnews/battleship/"
    text_w = c.stringWidth(text, "Helvetica-Oblique", 8)
    ty = 3 * CELL
    tx = W - MARGIN - (text_w + 4.0*CELL)
    c.drawString(tx, ty, text)
    tip_x = tx + text_w - 0.2*CELL
    tip_y = ty - 0.75*CELL
    draw_pencil(c, tip_x, tip_y, angle_deg=135)
    c.restoreState()

def main():
    c = canvas.Canvas(OUT_PATH, pagesize=landscape(A4))
    draw_notebook_grid(c)
    draw_cut_guide(c)

    c.saveState()
    c.translate(0, CONTENT_SHIFT_Y)
    x_left = MARGIN
    x_right = MARGIN + PLAYER_W + GUTTER
    y_base = MARGIN
    draw_player(c, x_left, y_base, "1")
    draw_player(c, x_right, y_base, "2")
    c.restoreState()

    draw_footer_signature(c)
    c.showPage()
    c.save()

if __name__ == "__main__":
    main()
