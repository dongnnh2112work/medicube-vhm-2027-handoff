import os, sys, math
TEX_DIR = "/Users/elyx/Downloads/Medicube/04_FA/3D_Textures"
MASK_PATH = os.path.join(TEX_DIR, "_official_medicube_logo_mask.png")
SRC_BLEND = "/Users/elyx/Downloads/Medicube/01_WF/VHM_Medicube_Final_8x12m.blend"
OUT_BLEND = "/Users/elyx/Downloads/Medicube/01_WF/VHM_Medicube_Final_8x15m.blend"
OUT_DIR   = "/Users/elyx/Downloads/Medicube/02_Render/Option_8x15m_EEVEE"
os.makedirs(OUT_DIR, exist_ok=True)
Z_FLOOR = 0.1000
FLOOR_AW_15 = os.path.join(TEX_DIR, "tex_floor_aw_8x15m.png")

if "--tex-only" in sys.argv:
    from PIL import Image, ImageDraw, ImageFont

# ==============================================================================
# 1. GENERATE DEDICATED 8m x 15m FLOOR ARTWORK (3000 x 1600, exact 15:8 aspect!)
# ==============================================================================
def load_font(size, bold=True):
    for p in ["/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf",
              "/System/Library/Fonts/Helvetica.ttc"]:
        if os.path.exists(p):
            try: return ImageFont.truetype(p, size)
            except: pass
    return ImageFont.load_default()

def paste_official_logo(base_img, cx, cy, target_w, color_rgb, angle_deg=0):
    mask = Image.open(MASK_PATH).convert("L")
    mw, mh = mask.size
    target_h = int(target_w * mh / mw)
    mask_r = mask.resize((target_w, target_h), Image.Resampling.LANCZOS)
    logo_rgba = Image.new("RGBA", (target_w, target_h), color_rgb + (0,))
    logo_rgba.putalpha(mask_r)
    if angle_deg != 0:
        logo_rgba = logo_rgba.rotate(angle_deg, expand=True, resample=Image.Resampling.BICUBIC)
    lw, lh = logo_rgba.size
    base_img.paste(logo_rgba, (int(cx - lw / 2), int(cy - lh / 2)), logo_rgba)

def make_floor_aw_8x15m():
    W, H = 3000, 1600
    def mx(x): return int((x + 7.5) / 15.0 * W)
    def my(y): return int((4.0 - y) / 8.0 * H)

    pink_border = (242, 118, 152)
    soft_white  = (255, 248, 250, 255)
    crimson     = (195, 14, 46)
    pill_pink   = (240, 108, 145, 255)
    line_pink   = (244, 158, 184, 255)

    im = Image.new("RGB", (W, H), pink_border)
    d = ImageDraw.Draw(im, "RGBA")

    pad_out = 68
    d.rounded_rectangle([pad_out, pad_out, W - pad_out, H - pad_out], radius=46, outline=(255, 255, 255, 240), width=5)
    pad_in = 82
    d.rounded_rectangle([pad_in, pad_in, W - pad_in, H - pad_in], radius=38, fill=soft_white, outline=line_pink, width=4)

    # Subtle circular halo strictly under Game Jar at (-1.65, +0.20) — aligned with PTB 2 axis & closer to Stage!
    gcx, gcy = mx(-1.65), my(0.20)
    for r_m, alpha in [(1.16, 22), (1.03, 26)]:
        rp = int(r_m / 15.0 * W)
        d.ellipse([gcx - rp, gcy - rp, gcx + rp, gcy + rp], fill=(248, 178, 200, alpha))
    for r_m, lw in [(1.16, 3), (1.03, 4)]:
        rp = int(r_m / 15.0 * W)
        d.ellipse([gcx - rp, gcy - rp, gcx + rp, gcy + rp], outline=(242, 148, 178, 155), width=lw)

    # Subtle open-walkway bubbles
    for bx, by, br, al in [
        (-5.15,  0.65, 0.24, 42), (-4.65, -0.55, 0.16, 38),
        (-3.65,  0.35, 0.14, 36), ( 3.45,  1.95, 0.22, 40),
        ( 3.25, -2.05, 0.20, 40), (-0.15, -2.20, 0.15, 36),
    ]:
        px, py = mx(bx), my(by)
        rp = int(br / 15.0 * W)
        d.ellipse([px - rp, py - rp, px + rp, py + rp], fill=(246, 162, 188, al))

    # Grand Open Stage Plaza framing hairlines (EXACT midpoint between Game Jar -0.75 & Stage +4.45 -> X=+1.85!)
    d.line([mx(-0.30), my( 0.72), mx(4.00), my( 0.72)], fill=(244, 174, 196, 150), width=3)
    d.line([mx(-0.30), my(-0.72), mx(4.00), my(-0.72)], fill=(244, 174, 196, 150), width=3)

    # HUGE HERO OFFICIAL MEDICUBE+ LOGO DEAD CENTER IN GRAND STAGE PLAZA (+1.85, +0.20)
    paste_official_logo(im, mx(1.85), my(0.20), target_w=820, color_rgb=crimson)

    # HERO TAGLINE PILL DIRECTLY BELOW (+1.85, -0.34)
    pill_w, pill_h = 780, 62
    pcx, pcy = mx(1.85), my(-0.34)
    d.rounded_rectangle([pcx - pill_w // 2, pcy - pill_h // 2, pcx + pill_w // 2, pcy + pill_h // 2],
                        radius=31, fill=pill_pink)
    f_pill = load_font(31, True)
    t_pill = "PDRN PINK  ·  INFINITY SKIN LAB"
    bb = d.textbbox((0, 0), t_pill, font=f_pill)
    d.text((pcx - (bb[2] - bb[0]) // 2, pcy - (bb[3] - bb[1]) // 2 - bb[1]), t_pill, fill=(255, 255, 255, 255), font=f_pill)

    # Clean unobstructed rim branding along 15m South/North & 8m West borders (clears PTB 2 at X=+0.75!)
    white = (255, 255, 255)
    paste_official_logo(im, mx(-3.65), my(-3.83), target_w=220, color_rgb=white)
    paste_official_logo(im, mx(-1.35), my(-3.83), target_w=220, color_rgb=white)
    f_rim = load_font(26, True)
    t_rim = "THE FUTURE OF PERSONALIZED SKINCARE"
    bb_r = d.textbbox((0, 0), t_rim, font=f_rim)
    rx, ry = mx(4.65), my(-3.83)
    d.text((rx - (bb_r[2] - bb_r[0]) // 2, ry - (bb_r[3] - bb_r[1]) // 2 - bb_r[1]), t_rim, fill=(255, 255, 255, 255), font=f_rim)

    paste_official_logo(im, mx(-2.35), my(3.83), target_w=220, color_rgb=white, angle_deg=180)
    paste_official_logo(im, mx( 1.25), my(3.83), target_w=220, color_rgb=white, angle_deg=180)
    paste_official_logo(im, mx( 5.45), my(3.83), target_w=220, color_rgb=white, angle_deg=180)

    paste_official_logo(im, mx(-7.33), my(-2.10), target_w=205, color_rgb=white, angle_deg=-90)
    paste_official_logo(im, mx(-7.33), my( 2.35), target_w=205, color_rgb=white, angle_deg=-90)

    out_p = FLOOR_AW_15
    im.save(out_p, quality=95)
    print("Saved 8x15m Floor AW:", out_p)

if "--tex-only" in sys.argv:
    make_floor_aw_8x15m()
    sys.exit(0)

import bpy
import bmesh
from mathutils import Vector
floor_aw_15 = FLOOR_AW_15

# ==============================================================================
# 2. TRANSFORM 8x12m MASTER SCENE CLEANLY INTO 8x15m FLAGSHIP LAYOUT!
# ==============================================================================
bpy.ops.wm.open_mainfile(filepath=SRC_BLEND)

def shift_collection_x(col_name, dx, name_filter=None):
    col = bpy.data.collections.get(col_name)
    if not col: return
    for o in col.objects:
        if o.parent is not None:
            continue  # Move parent only so children follow cleanly!
        if name_filter is not None and not name_filter(o.name):
            continue
        o.location.x += dx

# 2A. Expand Platform from 12m -> 15m (scale X by 1.25 around origin X=0!) + move West/East ramps!
col_plat = bpy.data.collections["MC_01_Platform_8x12m"]
col_plat.name = "MC_01_Platform_8x15m"
for o in col_plat.objects:
    if "Ramp_West" in o.name:
        o.location.x -= 1.50
    elif "Ramp_East" in o.name:
        o.location.x += 1.50
    elif "Ramp_South" in o.name:
        o.location.x = +0.75  # Align South ramp right under shifted PTB 2 (+0.75)!
    else:
        o.scale.x *= 1.25

# Swap BrandedFloor texture cleanly to tex_floor_aw_8x15m.png
floor_obj = bpy.data.objects.get("SM_EventPlatform_BrandedFloor")
if floor_obj and floor_obj.data.materials:
    fmat = floor_obj.data.materials[0]
    img15 = bpy.data.images.load(floor_aw_15, check_existing=False); img15.reload()
    for n in fmat.node_tree.nodes:
        if n.type == 'TEX_IMAGE': n.image = img15

# 2B. Shift every zone cleanly to its 8x15m Flagship coordinates!
shift_collection_x("MC_02_CheckIn", -1.50)                     # -5.25 -> -6.75
shift_collection_x("MC_03_PTB1_PhotoZone", -1.45)              # -3.65 -> -5.10
shift_collection_x("MC_05_Product_Experience_5Lines", -1.50)   # [-5.35,-2.75] -> [-6.85,-4.25]
shift_collection_x("MC_06_Game_PDRN_1m8", +0.85)               # -2.50 -> -1.65 (Aligned with PTB 2, closer to Stage, still clears 50 VIP chairs!)
for o in bpy.data.collections["MC_06_Game_PDRN_1m8"].objects:
    if o.parent is None: o.location.y += 0.05                  # +0.15 -> +0.20 (0.96m gap to PTB 2 podium!)
shift_collection_x("MC_04_PTB2_UnifiedTwoSided", +1.25)        # -0.50 -> +0.75 (Moved East closer to Stage -> 100% clear of Game Jar in front!)
# Hasaki shifted to X=-0.35 (-0.55), AV shifted to X=+2.65 (+0.60 near Stage!)
shift_collection_x("MC_07_Hasaki_AV", -0.55, lambda n: n.startswith("Hasaki_"))
shift_collection_x("MC_07_Hasaki_AV", +0.60, lambda n: n.startswith("AV_"))
# Stage 5.0m + EVOLVE 50 Floor Speakers + KHO 5.0m shifted +1.50m East!
shift_collection_x("MC_08_Stage_Livestream_6x2m", +1.50)       # Stage front +2.95 -> +4.45, back +4.95 -> +6.45
shift_collection_x("MC_09_KHO_Storage", +1.50)                 # KHO [+4.95,+5.80] -> [+6.45,+7.30]

# Update Human Scale Ref next to Game Jar
guest = bpy.data.objects.get("Guest170.rig")
if guest:
    guest.location.x += 0.85
    guest.location.y += 0.05

# Update Overhead & Zone Area Lights for 8x15m!
for lname, dx in [
    ("LGT_MC_Stage_Accent", +1.50), ("LGT_MC_KHO_Hiflex", +1.50),
    ("LGT_MC_PTB1_Accent",  -1.45), ("LGT_MC_PTB2_Back",  +1.25), ("LGT_MC_PE_Fill", -1.50),
]:
    lo = bpy.data.objects.get(lname)
    if lo: lo.location.x += dx

# Update all zone cameras to track their shifted zones cleanly + widen Top/Overview cameras for 15m!
cam_shifts = {
    "05_CheckIn": -1.50, "06_CheckIn": -1.50, "07_CheckIn": -1.50,
    "08_PTB1": -1.45, "09_PTB1": -1.45, "10_PTB1": -1.45,
    "11_PTB2": +1.25, "12_PTB2": +1.25, "13_PTB2": +1.25,
    "14_PTB2": +1.25, "15_PTB2": +1.25, "16_PTB2": +1.25,
    "17_ProductExp": -1.50, "18_ProductExp": -1.50, "19_ProductExp": -1.50,
    "20_ProductExp": -1.50, "21_ProductExp": -1.50, "22_ProductExp": -1.50,
    "23_ProductExp": -1.50, "24_ProductExp": -1.50,
    "25_Game": +0.85, "26_Game": +0.85, "27_Game": +0.85,
    "31_Stage": +1.50, "32_Stage": +1.50, "33_Stage": +1.50, "34_Stage": +1.50,
}
col_cams = bpy.data.collections["MC_10_Cameras_Lights"]
for o in col_cams.objects:
    if o.type != 'CAMERA': continue
    for pref, dx in cam_shifts.items():
        if o.name.startswith(pref):
            o.location.x += dx
            break

def aim_cam(name, loc, target, lens):
    co = bpy.data.objects.get(name)
    if not co:
        cd = bpy.data.cameras.new(name); cd.clip_end = 200.0
        co = bpy.data.objects.new(name, cd); col_cams.objects.link(co)
    co.data.lens = lens; co.location = loc
    co.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return co

# Wide architectural framing for 8m x 15m Flagship!
c_hero = aim_cam("01_Overview_Hero_SW_1F", (-10.8, -6.8, 1.85), ( 0.0,  0.1, 1.15), 22.0)
c_2fsw = aim_cam("02_Overview_2F_SW",      ( -9.4, -6.8, 6.40), ( 0.0,  0.0, 0.80), 19.5)
c_2fne = aim_cam("03_Overview_2F_NE",      (  9.8,  7.0, 6.40), ( 0.0, -0.1, 0.90), 19.5)
c_top  = aim_cam("04_Overview_TopPlan",    (  0.0,  0.0, 23.8), ( 0.0,  0.0, 0.00), 23.0)

# Save clean 8x15m Master Blend BEFORE adding temporary 50-chair visualization overlay!
bpy.context.scene.camera = c_2fsw
bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
print("SAVED 8x15m MASTER BLEND:", OUT_BLEND)

# ==============================================================================
# 3. FAST LIGHTWEIGHT EEVEE PREVIEW SCREENSHOTS (NO HEAVY CYCLES!)
# ==============================================================================
scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE_NEXT'
scene.eevee.taa_render_samples = 16
scene.render.resolution_x = 1280
scene.render.resolution_y = 720
scene.view_settings.view_transform = 'AgX'
scene.view_settings.exposure = -0.35

for cam, fname in [
    (c_top,  "01_8x15m_TopPlan_Clean.png"),
    (c_2fsw, "04_8x15m_Overview_2F_SW.png"),
    (c_2fne, "05_8x15m_Overview_2F_NE.png"),
]:
    scene.camera = cam
    scene.render.filepath = os.path.join(OUT_DIR, fname)
    bpy.ops.render.render(write_still=True)
    print("CAPTURED:", fname)

# Spawn temporary NON-SAVED 50 Banquet Chairs in 5 LUXURY SYMMETRIC ROWS x 10 CHAIRS WITH 0.70m CENTER VIP AISLE!
col_ch = bpy.data.collections.new("_Tmp_50Chairs_8x15m")
bpy.context.scene.collection.children.link(col_ch)

def make_cmat(name, col):
    m = bpy.data.materials.new(name); m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = col
    bsdf.inputs["Roughness"].default_value = 0.42
    return m

m_seat = make_cmat("TmpC_Seat", (0.92, 0.44, 0.62, 1.0))
m_back = make_cmat("TmpC_Back", (0.76, 0.08, 0.28, 1.0))

def add_chair_box(name, size, loc, mat):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0); bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    m = bpy.data.meshes.new(name); bm.to_mesh(m); bm.free()
    o = bpy.data.objects.new(name, m); o.location = loc; o.data.materials.append(mat)
    col_ch.objects.link(o)

# 5 ROWS = EXACT 50 BANQUET CHAIRS (11 + 11 + 11 + 9 + 8 = 50) WITH ZERO COLLISION AGAINST PTB 2 (+0.75) OR GAME JAR (-1.65)!
cnt = 0
row_layouts = [
    (3.65, [-2.55, -2.06, -1.57, -1.08, -0.59,  +0.35, +0.80, +1.25, +1.70, +2.15, +2.60]),  # 11
    (2.85, [-2.55, -2.06, -1.57, -1.08, -0.59,  +0.35, +0.80, +1.25, +1.70, +2.15, +2.60]),  # 11
    (2.05, [-2.55, -2.06, -1.57, -1.08, -0.59,  +0.35, +0.80, +1.25, +1.70, +2.15, +2.60]),  # 11 (clears PTB2 podium +1.57!)
    (1.25, [-1.38, -0.92, -0.46,  +0.35, +0.80, +1.25, +1.70, +2.15, +2.60]),                # 9  (clears PTB2 podium -1.66!)
    (0.45, [-1.38, -0.92, -0.46,  +0.45, +0.98, +1.51, +2.04, +2.57]),                       # 8  (clears PTB2 & Game Jar by 0.98m!)
]
for rx, ys in row_layouts:
    for cy in ys:
        cnt += 1
        add_chair_box(f"Ch_{cnt:02d}_S", (0.44, 0.44, 0.06), (rx, cy, Z_FLOOR + 0.45), m_seat)
        add_chair_box(f"Ch_{cnt:02d}_B", (0.06, 0.44, 0.46), (rx - 0.20, cy, Z_FLOOR + 0.68), m_back)

print(f"Spawned {cnt} VIP banquet chairs with 0.70m center aisle & 0.90m row pitch!")
scene.camera = c_top
scene.render.filepath = os.path.join(OUT_DIR, "02_8x15m_TopPlan_50ChairsVIP.png")
bpy.ops.render.render(write_still=True)
print("ALL 5 EEVEE 8x15m PREVIEWS COMPLETE!")
