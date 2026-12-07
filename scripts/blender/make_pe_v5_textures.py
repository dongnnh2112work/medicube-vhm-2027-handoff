import os, math
from PIL import Image, ImageDraw, ImageFont

TEX_DIR = "/Users/elyx/Downloads/Medicube/04_FA/3D_Textures"
MASK_PATH = os.path.join(TEX_DIR, "_official_medicube_logo_mask.png")

def load_font(size, bold=True):
    for p in ["/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf",
              "/System/Library/Fonts/Helvetica.ttc"]:
        if os.path.exists(p):
            try: return ImageFont.truetype(p, size)
            except: pass
    return ImageFont.load_default()

def draw_c(draw, text, cx, cy, font, fill):
    bb = draw.textbbox((0, 0), text, font=font)
    draw.text((cx - (bb[2]-bb[0])/2 - bb[0], cy - (bb[3]-bb[1])/2 - bb[1]), text, fill=fill, font=font)

def paste_logo(im, cx, cy, tw, col):
    m = Image.open(MASK_PATH).convert("L")
    th = int(tw * m.size[1] / m.size[0])
    mr = m.resize((tw, th), Image.Resampling.LANCZOS)
    lg = Image.new("RGBA", (tw, th), col + (0,)); lg.putalpha(mr)
    im.alpha_composite(lg, (int(cx - tw/2), int(cy - th/2)))

# ==============================================================================
# 1. HERO PDRN PINK ARCHED BACKDROP TEXTURE (1400 x 960 — Centerpiece Highlight!)
# ==============================================================================
W, H = 1400, 960
im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
# Soft pink radial gradient arch fill
bg = Image.new("RGB", (W, H), (246, 152, 186))
bpx = bg.load()
for y in range(H):
    t = y / float(H)
    for x in range(W):
        dx = abs(x - W/2) / (W/2)
        g_t = min(1.0, (dx*0.45 + (1 - t)*0.55))
        r = int(255 * (1 - g_t) + 232 * g_t)
        g = int(218 * (1 - g_t) + 104 * g_t)
        b = int(232 * (1 - g_t) + 150 * g_t)
        bpx[x, y] = (r, g, b)
d = ImageDraw.Draw(bg, "RGBA")
# Translucent PDRN glass bubbles in background (Laneige / L'Oreal style!)
for bx, by, br, al in [(260, 420, 145, 70), (1140, 390, 165, 65), (380, 620, 95, 55), (1020, 650, 110, 55), (700, 360, 210, 42)]:
    d.ellipse([bx-br, by-br, bx+br, by+br], fill=(255, 255, 255, al), outline=(255, 255, 255, 130), width=4)
# Crisp white arched border frame
d.rounded_rectangle([24, 24, W-24, H-24], radius=160, outline=(255, 255, 255, 230), width=8)
bg_rgba = bg.convert("RGBA")
d2 = ImageDraw.Draw(bg_rgba)

# Top hero badge pill: #1 HERO LINE (clean bullet dots, ZERO missing star glyphs!)
d2.rounded_rectangle([W//2 - 220, 68, W//2 + 220, 134], radius=33, fill=(195, 14, 46, 255))
draw_c(d2, "•  #1 HERO LINE  •", W//2, 101, load_font(34, True), (255, 255, 255, 255))

# Bold headline: PDRN PINK GLOW DUO
draw_c(d2, "PDRN PINK", W//2, 224, load_font(112, True), (255, 255, 255, 255))
draw_c(d2, "GLASS SKIN GLOW DUO", W//2, 326, load_font(52, True), (186, 16, 62, 255))

# Two translucent feature circles spaced widely so official medicube+ floats cleanly between them!
for cx_b, top_t, bot_t in [(355, "10,000 PPM", "SALMON PDRN"), (1045, "5-PEPTIDE", "COMPLEX")]:
    d2.ellipse([cx_b - 135, 395, cx_b + 135, 665], fill=(255, 255, 255, 228), outline=(228, 66, 122, 255), width=6)
    draw_c(d2, top_t, cx_b, 500, load_font(34, True), (218, 42, 98, 255))
    draw_c(d2, bot_t, cx_b, 558, load_font(30, True), (120, 24, 58, 255))

# Clean white official medicube+ mark floating with generous margin between circles
paste_logo(bg_rgba, W//2, 530, 310, (255, 255, 255))

bg_rgba.save(os.path.join(TEX_DIR, "tex_pe_v5_hero_pdrn_back.png"))
print("Saved tex_pe_v5_hero_pdrn_back.png")

# Hero Front Fascia Strip (1600 x 220 — L'Oreal style sleek front claim bar!)
im_hf = Image.new("RGB", (1600, 220), (255, 246, 250))
dhf = ImageDraw.Draw(im_hf)
dhf.rectangle([0, 0, 1600, 18], fill=(224, 58, 114))
dhf.rectangle([0, 202, 1600, 220], fill=(224, 58, 114))
draw_c(dhf, "PDRN PINK  ·  TÁI TẠO & CĂNG BÓNG DA TỨC THÌ", 800, 110, load_font(50, True), (186, 18, 66))
im_hf.save(os.path.join(TEX_DIR, "tex_pe_v5_hero_pdrn_front.png"))

# ==============================================================================
# 2. 4 FLANKING LINE BACKDROP CARDS & FRONT FASCIA STRIPS (Color-Matched Editorial!)
# ==============================================================================
flank_specs = [
    ("02_whitening", (255, 246, 208), (242, 186, 46),  (138, 86, 10),
     "WHITENING", "DEEP VITA C", ["• 14.5% Pure Vitamin C", "• Mờ thâm nám, đều màu", "• Sáng rạng rỡ 7 ngày"],
     "DEEP VITA C  ·  SÁNG DA MỜ THÂM"),
    ("03_porecare",  (218, 246, 242), (46, 172, 160),  (16, 98, 92),
     "PORE CARE", "ZERO PORE",   ["• AHA + BHA làm sạch sâu", "• Thu nhỏ lỗ chân lông", "• Kiềm dầu mịn mướt"],
     "ZERO PORE  ·  SE KHÍT LỖ CHÂN LÔNG"),
    ("04_antiaging", (236, 222, 252), (148, 94, 212),  (84, 38, 138),
     "ANTI-AGING", "TRIPLE COLLAGEN", ["• Collagen + Booster Pro", "• Nâng cơ, tăng đàn hồi", "• Giảm nếp nhăn rõ rệt"],
     "COLLAGEN × BOOSTER PRO  ·  SĂN CHẮC"),
    ("05_hydrating", (218, 238, 255), (62, 152, 232),  (20, 82, 148),
     "HYDRATING", "HYALURONIC LAB", ["• Multi-Hyaluronic Acid", "• Khóa ẩm sâu đa tầng", "• Dịu nhẹ phục hồi da"],
     "HYALURONIC  ·  CẤP ẨM CHUYÊN SÂU"),
]

for key, bg_c, acc_c, dark_c, title, sub, bullets, strip_txt in flank_specs:
    # Sleek rounded vertical/arch editorial card (900 x 800)
    card = Image.new("RGB", (900, 800), bg_c)
    dc = ImageDraw.Draw(card, "RGBA")
    # Decorative soft translucent bubble circles
    dc.ellipse([580, -60, 960, 320], fill=(255, 255, 255, 120))
    dc.ellipse([-80, 480, 260, 820], fill=(acc_c[0], acc_c[1], acc_c[2], 45))
    dc.rounded_rectangle([22, 22, 878, 778], radius=70, outline=acc_c + (235,), width=10)
    # Top accent pill
    dc.rounded_rectangle([220, 74, 680, 142], radius=34, fill=acc_c + (255,))
    draw_c(dc, sub, 450, 108, load_font(34, True), (255, 255, 255, 255))
    # Main line title
    draw_c(dc, title, 450, 222, load_font(76, True), dark_c + (255,))
    # Hairline
    dc.line([(180, 286), (720, 286)], fill=acc_c + (190,), width=4)
    # Clean large bullets (positioned upper-middle so bottles never cover text!)
    f_b = load_font(38, True)
    for bi, btxt in enumerate(bullets):
        draw_c(dc, btxt, 450, 355 + bi * 68, f_b, dark_c + (255,))
    card.save(os.path.join(TEX_DIR, f"tex_pe_v5_back_{key}.png"))

    # Sleek front fascia strip (1200 x 190)
    st = Image.new("RGB", (1200, 190), (255, 255, 255))
    ds = ImageDraw.Draw(st)
    ds.rectangle([0, 0, 1200, 16], fill=acc_c)
    ds.rectangle([0, 174, 1200, 190], fill=acc_c)
    draw_c(ds, strip_txt, 600, 95, load_font(44, True), dark_c)
    st.save(os.path.join(TEX_DIR, f"tex_pe_v5_front_{key}.png"))

print("Saved all PE v5 Hero PDRN + 4 Flanking Line textures!")
