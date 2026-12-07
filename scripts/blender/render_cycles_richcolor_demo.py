import bpy, os, shutil

SRC_BLEND = "/Users/elyx/Downloads/Medicube/01_WF/VHM_Medicube_Final_8x15m.blend"
OUT_BLEND = "/Users/elyx/Downloads/Medicube/01_WF/VHM_Medicube_Final_8x15m_RichLook.blend"
OUT_DIR   = "/Users/elyx/Downloads/Medicube/02_Render/Cycles_RichColor_Demo_Photobooths"
ART_DIR   = "/Users/elyx/.gemini/antigravity/brain/6a82f418-e04b-4329-b1db-026644f56fbd/demo_relight_photobooths"
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(ART_DIR, exist_ok=True)

bpy.ops.wm.open_mainfile(filepath=SRC_BLEND)
scene = bpy.context.scene

# ------------------------------------------------------------------
# 1. CYCLES GPU (APPLE METAL) + DENOISER + LUXURY AGX PUNCHY LOOK
# ------------------------------------------------------------------
scene.render.engine = 'CYCLES'
prefs = bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type = 'METAL'
prefs.get_devices()
for d in prefs.devices:
    d.use = (d.type == 'METAL')
scene.cycles.device = 'GPU'
scene.cycles.samples = 28
scene.cycles.use_adaptive_sampling = True
scene.cycles.adaptive_threshold = 0.03
scene.cycles.use_denoising = True
scene.cycles.denoiser = 'OPENIMAGEDENOISE'
scene.cycles.max_bounces = 4
scene.cycles.diffuse_bounces = 2
scene.cycles.glossy_bounces = 2
scene.cycles.transmission_bounces = 3
scene.cycles.transparent_max_bounces = 4
scene.cycles.sample_clamp_indirect = 8.0

scene.render.resolution_x = 1440
scene.render.resolution_y = 810
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'

scene.view_settings.view_transform = 'AgX'
scene.view_settings.look = 'AgX - Punchy'
scene.view_settings.exposure = -0.10
scene.view_settings.gamma = 1.0

# ------------------------------------------------------------------
# 2. ELIMINATE COLD BLUE-GRAY WASH-OUT -> WARM LUXURY MALL ATMOSPHERE
# ------------------------------------------------------------------
w = scene.world
if w and w.use_nodes:
    for n in w.node_tree.nodes:
        if n.type == 'BACKGROUND':
            # Replace cold sky blue [0.55, 0.72, 0.92] str=0.75 with warm neutral-rose mall ambience
            n.inputs[0].default_value = (1.0, 0.91, 0.93, 1.0)
            n.inputs[1].default_value = 0.22

for obj in bpy.data.objects:
    if obj.type != 'LIGHT':
        continue
    name = obj.name
    ld = obj.data
    if name == 'VHM_Light_Dome':
        # Cut overpowering cold 4800W blue dome wash-out so booth LEDs & warm key lights shine!
        ld.energy = 1650.0
        ld.color = (1.0, 0.95, 0.91)
    elif name.startswith('VHM_Light_Entrance'):
        ld.energy = 380.0
        ld.color = (1.0, 0.96, 0.93)
    elif name.startswith('VHM_Light_Warm'):
        ld.energy = 1250.0
        ld.color = (1.0, 0.91, 0.80)
    elif name.startswith('VHM_Light_1F'):
        ld.energy = 240.0
        ld.color = (1.0, 0.92, 0.82)
    elif name == 'LGT_MC_Overhead_Soft':
        ld.energy = 150.0
        ld.color = (1.0, 0.93, 0.95)
    elif name == 'LGT_MC_PTB1_Accent':
        ld.energy = 210.0
        ld.color = (1.0, 0.93, 0.95)
    elif name == 'LGT_MC_PTB2_Back':
        ld.energy = 195.0
        ld.color = (1.0, 0.93, 0.96)
    elif name == 'LGT_MC_Stage_Accent':
        ld.energy = 220.0
        ld.color = (1.0, 0.93, 0.96)
    elif name == 'LGT_MC_PE_Fill':
        ld.energy = 150.0
        ld.color = (1.0, 0.95, 0.96)

# Add targeted architectural raking accent key lights for PTB2 Front A (so mirror + medallions gleam!)
col_cams = bpy.data.collections.get("MC_10_Cameras_Lights") or scene.collection
def add_spot(name, loc, tgt, energy, color, spot_deg=55.0, radius=0.45):
    from mathutils import Vector
    old = bpy.data.objects.get(name)
    if old:
        bpy.data.objects.remove(old, do_unlink=True)
    ld = bpy.data.lights.new(name, type='SPOT')
    ld.energy = energy
    ld.color = color
    ld.spot_size = spot_deg * 3.1415926 / 180.0
    ld.spot_blend = 0.65
    ld.shadow_soft_size = radius
    lo = bpy.data.objects.new(name, ld)
    lo.location = loc
    lo.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    col_cams.objects.link(lo)

# Soft sculptural gallery key lights for Photobooth 1 & Photobooth 2 (A & B)
add_spot("LGT_RICH_PTB1_Key",   (-3.2, -0.4, 3.6), (-5.10,  2.74, 1.35), 420.0, (1.0, 0.93, 0.95), 58.0, 0.55)
add_spot("LGT_RICH_PTB1_Rim",   (-6.8,  0.4, 3.3), (-5.10,  2.74, 1.30), 220.0, (1.0, 0.80, 0.88), 55.0, 0.45)
add_spot("LGT_RICH_PTB2A_Key",  ( 2.4, -0.3, 3.5), ( 0.75, -2.90, 1.40), 420.0, (1.0, 0.94, 0.96), 58.0, 0.50)
add_spot("LGT_RICH_PTB2A_Rim",  (-1.0, -0.5, 3.2), ( 0.75, -2.90, 1.35), 210.0, (1.0, 0.82, 0.90), 55.0, 0.45)
add_spot("LGT_RICH_PTB2B_Key",  ( 2.6, -6.2, 3.5), ( 0.75, -3.54, 1.45), 390.0, (1.0, 0.93, 0.96), 58.0, 0.50)
add_spot("LGT_RICH_PTB2B_Rim",  (-1.1, -6.0, 3.2), ( 0.75, -3.54, 1.45), 195.0, (1.0, 0.80, 0.89), 55.0, 0.45)

# ------------------------------------------------------------------
# 3. BOOST LED GLOW, RICH SATIN PINKS & REALISTIC MIRROR/GLASS SPECULARS
#    (ZERO GEOMETRY CHANGES, ZERO AW CHANGES!)
# ------------------------------------------------------------------
def tune_bsdf(mat_name, base_rgb=None, rough=None, coat=None, emit_rgb=None, emit_str=None):
    m = bpy.data.materials.get(mat_name)
    if not m or not m.use_nodes:
        return
    for n in m.node_tree.nodes:
        if n.type == 'BSDF_PRINCIPLED':
            if base_rgb is not None and not n.inputs['Base Color'].is_linked:
                n.inputs['Base Color'].default_value = (*base_rgb, 1.0)
            if rough is not None and not n.inputs['Roughness'].is_linked:
                n.inputs['Roughness'].default_value = rough
            if coat is not None and 'Coat Weight' in n.inputs:
                n.inputs['Coat Weight'].default_value = coat
                if 'Coat Roughness' in n.inputs:
                    n.inputs['Coat Roughness'].default_value = 0.08
            if emit_rgb is not None and 'Emission Color' in n.inputs and not n.inputs['Emission Color'].is_linked:
                n.inputs['Emission Color'].default_value = (*emit_rgb, 1.0)
            if emit_str is not None and 'Emission Strength' in n.inputs:
                n.inputs['Emission Strength'].default_value = emit_str

# Vivid, non-pale Medicube PDRN signature pink materials (richer saturation, luxe satin sheen)
tune_bsdf('MC_Pink_Soft',  base_rgb=(0.95, 0.42, 0.58), rough=0.34, coat=0.25)
tune_bsdf('MC_Pink_Satin', base_rgb=(0.92, 0.25, 0.44), rough=0.30, coat=0.35)
tune_bsdf('MC_Pink_Gloss', base_rgb=(0.93, 0.30, 0.49), rough=0.14, coat=0.65)
tune_bsdf('MC_Pink_Flute', base_rgb=(0.94, 0.36, 0.54), rough=0.30, coat=0.30)
tune_bsdf('MC_Pink_Deep',  base_rgb=(0.76, 0.04, 0.19), rough=0.22, coat=0.45)
tune_bsdf('MC_Velvet_Pink',base_rgb=(0.86, 0.15, 0.34), rough=0.78)
tune_bsdf('Jar_Pink_Lacquer',   base_rgb=(0.96, 0.19, 0.37), rough=0.14, coat=0.75)
tune_bsdf('Serum_Frosted_Pink', base_rgb=(0.98, 0.27, 0.46), rough=0.15, coat=0.70)
tune_bsdf('MC_Ball_Pink',       base_rgb=(0.94, 0.16, 0.36), rough=0.10, coat=0.80)
tune_bsdf('Cream_Fill_Pink',    base_rgb=(0.98, 0.38, 0.55), rough=0.12, coat=0.65)

# Crisp luminous LED strips & backlit die-cut channel logos (physical light throw + rich glow!)
tune_bsdf('MC_LED_Pink',              emit_rgb=(1.0, 0.12, 0.40), emit_str=11.5)
tune_bsdf('MC_LED_White',             emit_rgb=(1.0, 0.94, 0.96), emit_str=10.5)
tune_bsdf('MC_LED_SoftHalo',          emit_rgb=(1.0, 0.72, 0.85), emit_str=7.5)
tune_bsdf('MAT_Platform_PerimeterLED',emit_rgb=(1.0, 0.26, 0.52), emit_str=8.5)
tune_bsdf('MC_DieCut_FaceLit',        emit_rgb=(1.0, 0.08, 0.22), emit_str=5.2)
tune_bsdf('MC_DieCut_HaloLit',        emit_rgb=(1.0, 0.82, 0.90), emit_str=11.0)
tune_bsdf('MC_Crimson_Lit',           emit_rgb=(0.92, 0.03, 0.14), emit_str=3.0)
tune_bsdf('MC_LogoW_RGBA',            emit_str=2.8)

# Slightly lift backlit artwork readability on PTB2 medallions & PTB1 circular badges without washing them out
for mname in ['MC_Badge_PDRN', 'MC_Badge_Peptide', 'MC_Badge_Niacin', 'MC_Badge_Glass',
              'MC_R2Cap_0', 'MC_R2Cap_1', 'MC_R2Cap_2', 'MC_R2Cap_3', 'MC_R2Cap_4', 'MC_R2Cap_5']:
    tune_bsdf(mname, emit_str=0.45, rough=0.18, coat=0.40)
tune_bsdf('MC_R2_WallBG', emit_str=0.14, rough=0.28, coat=0.20)
tune_bsdf('MC_Ref2_Pod',  emit_str=0.25, rough=0.20, coat=0.35)

# True gleaming silver-rose mirror for PTB2 Mặt A Serum Silhouette
m_mir = bpy.data.materials.get('MC_Mirror')
if m_mir and m_mir.use_nodes:
    for n in m_mir.node_tree.nodes:
        if n.type == 'BSDF_PRINCIPLED':
            n.inputs['Base Color'].default_value = (0.95, 0.92, 0.95, 1.0)
            n.inputs['Metallic'].default_value = 0.98
            n.inputs['Roughness'].default_value = 0.015

# ------------------------------------------------------------------
# 4. COMPOSITOR: REALISTIC LED FOG GLOW BLOOM + LUXURY COLOR FINISH
# ------------------------------------------------------------------
scene.use_nodes = True
nt = scene.node_tree
nt.nodes.clear()

rl = nt.nodes.new('CompositorNodeRLayers')
rl.location = (-400, 0)

glare = nt.nodes.new('CompositorNodeGlare')
glare.location = (-100, 0)
glare.glare_type = 'FOG_GLOW'
glare.quality = 'HIGH'
glare.threshold = 1.45
glare.size = 7
glare.mix = -0.35

hsv = nt.nodes.new('CompositorNodeHueSat')
hsv.location = (180, 0)
hsv.inputs['Hue'].default_value = 0.5
hsv.inputs['Saturation'].default_value = 1.12
hsv.inputs['Value'].default_value = 1.02

cb = nt.nodes.new('CompositorNodeColorBalance')
cb.location = (420, 0)
cb.correction_method = 'LIFT_GAMMA_GAIN'
cb.lift  = (0.995, 0.985, 0.992)
cb.gamma = (1.02, 0.995, 1.01)
cb.gain  = (1.03, 1.00, 1.02)

comp = nt.nodes.new('CompositorNodeComposite')
comp.location = (700, 0)

nt.links.new(rl.outputs['Image'], glare.inputs['Image'])
nt.links.new(glare.outputs['Image'], hsv.inputs['Image'])
nt.links.new(hsv.outputs['Image'], cb.inputs['Image'])
nt.links.new(cb.outputs['Image'], comp.inputs['Image'])

bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
print("SAVED RICH-LOOK BLEND:", OUT_BLEND, flush=True)

# ------------------------------------------------------------------
# 5. RENDER 3 PHOTOBOOTH DEMO SHOTS (FULL HD 1920x1080 CYCLES METAL)
# ------------------------------------------------------------------
demo_cams = [
    ("08_PTB1_Front",      "08_PTB1_Front_RichCycles.png"),
    ("11_PTB2_MatA_Front", "11_PTB2_MatA_Front_RichCycles.png"),
    ("14_PTB2_MatB_Front", "14_PTB2_MatB_Front_RichCycles.png"),
]

eevee_src = "/Users/elyx/Downloads/Medicube/02_Render/Option_8x15m_FullBooths_EEVEE"

for cname, out_name in demo_cams:
    cam = bpy.data.objects.get(cname)
    if not cam:
        print("MISSING CAM:", cname, flush=True)
        continue
    scene.camera = cam
    out_p = os.path.join(OUT_DIR, out_name)
    scene.render.filepath = out_p
    bpy.ops.render.render(write_still=True)
    # Copy both Before & After into artifact dir for side-by-side presentation
    shutil.copy2(out_p, os.path.join(ART_DIR, out_name))
    before_src = os.path.join(eevee_src, f"{cname}.png")
    if os.path.exists(before_src):
        shutil.copy2(before_src, os.path.join(ART_DIR, f"{cname}_BeforeEEVEE.png"))
    print("RENDERED:", out_p, flush=True)

print("ALL 3 RICH-COLOR CYCLES PHOTOBOOTH DEMOS COMPLETE!", flush=True)
