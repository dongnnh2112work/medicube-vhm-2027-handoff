import bpy, os
from mathutils import Vector

SRC_BLEND = "/Users/elyx/Downloads/Medicube/01_WF/VHM_Medicube_Final_8x15m.blend"
OUT_DIR   = "/Users/elyx/Downloads/Medicube/02_Render/Option_8x15m_FullBooths_EEVEE"
os.makedirs(OUT_DIR, exist_ok=True)

bpy.ops.wm.open_mainfile(filepath=SRC_BLEND)
scene = bpy.context.scene
col_cams = bpy.data.collections["MC_10_Cameras_Lights"]

# Also apply our quick Hero Backdrop Gfx corner tuck on 8x15m if needed & save!
g_hero = bpy.data.objects.get("PE_Hero_BackdropGfx")
if g_hero:
    g_hero.scale = (0.93, 1.0, 0.92)

scene.render.engine = 'BLENDER_EEVEE_NEXT'
scene.eevee.taa_render_samples = 12
scene.render.resolution_x = 1280
scene.render.resolution_y = 720
scene.view_settings.view_transform = 'AgX'
scene.view_settings.exposure = -0.35

# Exact 8m x 15m zone centers:
# CheckIn: (-6.75, +0.25)
# PTB1:    (-5.10, +2.74)
# PTB2:    (+0.75, -3.23) [Front A at -2.92, Front B at -3.54]
# PE:      X in [-6.70, -4.32], Y in [-3.26, -1.68] -> mid (-5.70, -2.75)
# Game:    (-1.65, +0.20)
# Hasaki:  (-0.35, +3.06), AV: (+2.65, +3.16) -> mid (+1.15, +3.10)
# Stage:   X in [+4.45, +6.45], Y in [-2.50, +2.50] (cy=0.0)
# KHO:     East face X=+7.35, cy=0.0

shots = [
    # 1. Hero 1F Overview (refreshed with fluted PE & shifted PTB2!)
    ("03_8x15m_Hero_SW_1F", (-10.8, -6.8, 1.85), ( 0.0,  0.1, 1.15), 22.0),

    # 2. Check-In (3 views)
    ("05_CheckIn_Front", (-9.35,  0.25, 1.25), (-6.75,  0.25, 0.72), 34.0),
    ("06_CheckIn_SideL", (-8.55, -1.55, 1.35), (-6.75,  0.25, 0.72), 32.0),
    ("07_CheckIn_SideR", (-8.55,  2.05, 1.35), (-6.75,  0.25, 0.72), 32.0),

    # 3. PTB 1 (3 crisp unobstructed views showing die-cut glowing logo + giant Serum/Jar!)
    ("08_PTB1_Front", (-5.10, -0.45, 1.48), (-5.10, 2.89, 1.42), 23.0),
    ("09_PTB1_SideL", (-7.95,  0.55, 1.52), (-5.10, 2.85, 1.38), 24.0),
    ("10_PTB1_SideR", (-2.45,  0.65, 1.52), (-5.10, 2.85, 1.40), 22.0),

    # 4. PTB 2 Mặt A (3 views at X=+0.75 -> 4.42m wide-open unobstructed plaza!)
    ("11_PTB2_MatA_Front", ( 0.75,  0.08, 1.48), ( 0.75, -2.55, 1.38), 18.0),
    ("12_PTB2_MatA_SideL", (-1.85, -0.25, 1.52), ( 0.80, -2.65, 1.42), 22.0),
    ("13_PTB2_MatA_SideR", ( 3.35, -0.25, 1.52), ( 0.70, -2.65, 1.42), 22.0),

    # 5. PTB 2 Mặt B (3 views — single bold logo in circular niche!)
    ("14_PTB2_MatB_Front", ( 0.75, -7.05, 1.48), ( 0.75, -3.54, 1.48), 24.0),
    ("15_PTB2_MatB_SideL", (-2.35, -6.25, 1.52), ( 0.75, -3.23, 1.46), 24.0),
    ("16_PTB2_MatB_SideR", ( 3.85, -6.25, 1.52), ( 0.75, -3.23, 1.46), 24.0),

    # 6. Product Experience (Front + SideL + SideR)
    ("17_ProductExp_Front", (-3.55, -0.55, 1.52), (-5.85, -2.85, 0.96), 28.0),
    ("18_ProductExp_SideL", (-3.35, -2.45, 1.45), (-5.85, -2.85, 0.96), 27.0),
    ("19_ProductExp_SideR", (-5.55, -0.35, 1.45), (-5.85, -2.85, 0.96), 27.0),

    # 7. Game Jar Ø 1.80m (3 views at X=-1.65, Y=+0.20)
    ("25_Game_Front", (-1.65, -2.35, 1.48), (-1.65, 0.20, 0.85), 25.0),
    ("26_Game_SideL", (-4.10, -1.35, 1.50), (-1.65, 0.20, 0.85), 26.0),
    ("27_Game_SideR", ( 0.90, -1.35, 1.50), (-1.65, 0.20, 0.85), 26.0),

    # 8. Hasaki × Medicube & AV (3 views spanning X=-0.35..+2.65)
    ("28_HasakiAV_Front", ( 1.15, -0.25, 1.42), ( 1.15, 3.10, 0.82), 20.5),
    ("29_HasakiAV_SideL", (-1.85,  1.25, 1.45), ( 0.95, 3.10, 0.82), 23.0),
    ("30_HasakiAV_SideR", ( 4.10,  1.05, 1.45), ( 1.15, 3.10, 0.82), 23.0),

    # 9. Stage 5.0m + EVOLVE 50 Floor Speakers + KHO Rear (4 views)
    ("31_Stage_Front",    ( 0.95,  0.00, 1.68), ( 6.15, 0.00, 1.56), 20.0),
    ("32_Stage_SideL",    ( 2.65,  2.45, 1.68), ( 5.85,-0.15, 1.55), 22.0),
    ("33_Stage_SideR",    ( 2.65, -2.45, 1.68), ( 5.85, 0.15, 1.55), 22.0),
    ("34_Stage_Rear_Kho", (12.10, -0.60, 1.92), ( 7.35, 0.00, 1.58), 26.0),
]

for cname, loc, tgt, lens in shots:
    co = bpy.data.objects.get(cname)
    if not co:
        cd = bpy.data.cameras.new(cname); cd.clip_end = 200.0
        co = bpy.data.objects.new(cname, cd); col_cams.objects.link(co)
    co.data.lens = lens; co.location = loc
    co.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()

# Save updated cameras back into 8x15m master blend so Full HD Cycles will also use these exact perfected angles!
bpy.ops.wm.save_as_mainfile(filepath=SRC_BLEND)
print("SAVED UPDATED 8x15m CAMERAS TO:", SRC_BLEND, flush=True)

for cname, _, _, _ in shots:
    scene.camera = bpy.data.objects[cname]
    out_p = os.path.join(OUT_DIR, f"{cname}.png")
    scene.render.filepath = out_p
    bpy.ops.render.render(write_still=True)
    print("CAPTURED:", cname, flush=True)

print("ALL 26 BOOTH EEVEE SHOTS COMPLETE!")
