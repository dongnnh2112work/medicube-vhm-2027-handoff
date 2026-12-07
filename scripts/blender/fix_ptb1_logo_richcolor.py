import bpy, os, shutil

BLEND_PATH = "/Users/elyx/Downloads/Medicube/01_WF/VHM_Medicube_Final_8x15m_RichLook.blend"
OUT_DIR    = "/Users/elyx/Downloads/Medicube/02_Render/Cycles_RichColor_Demo_Photobooths"
ART_DIR    = "/Users/elyx/.gemini/antigravity/brain/6a82f418-e04b-4329-b1db-026644f56fbd/demo_relight_photobooths"

bpy.ops.wm.open_mainfile(filepath=BLEND_PATH)
scene = bpy.context.scene

# 1. KILL THE GIANT WHITE AREA LIGHT MIRROR-GLARE ON PTB1 LOGO FACE!
lgt_acc = bpy.data.objects.get("LGT_MC_PTB1_Accent")
if lgt_acc:
    lgt_acc.visible_glossy = False
    lgt_acc.data.energy = 65.0

lgt_key = bpy.data.objects.get("LGT_RICH_PTB1_Key")
if lgt_key:
    lgt_key.visible_glossy = False
    lgt_key.data.energy = 240.0

lgt_rim = bpy.data.objects.get("LGT_RICH_PTB1_Rim")
if lgt_rim:
    lgt_rim.data.energy = 140.0

# Also prevent overhead softbox from washing out flat glossy logos anywhere in scene
for lname in ["LGT_MC_Overhead_Soft", "LGT_MC_PTB2_Back", "LGT_MC_Stage_Accent", "LGT_MC_PE_Fill"]:
    lo = bpy.data.objects.get(lname)
    if lo:
        lo.visible_glossy = False

# 2. MAKE PTB1 DIE-CUT LIGHTBOX LOGO DEEP GLOWING MEDICUBE CRIMSON + CRISP WHITE BACK-HALO!
def set_mat(name, base_rgb=None, rough=None, spec=None, coat=None, emit_rgb=None, emit_str=None):
    m = bpy.data.materials.get(name)
    if not m or not m.use_nodes:
        return
    for n in m.node_tree.nodes:
        if n.type == 'BSDF_PRINCIPLED':
            if base_rgb is not None and not n.inputs['Base Color'].is_linked:
                n.inputs['Base Color'].default_value = (*base_rgb, 1.0)
            if rough is not None and not n.inputs['Roughness'].is_linked:
                n.inputs['Roughness'].default_value = rough
            if spec is not None and 'Specular IOR Level' in n.inputs:
                n.inputs['Specular IOR Level'].default_value = spec
            if coat is not None and 'Coat Weight' in n.inputs:
                n.inputs['Coat Weight'].default_value = coat
            if emit_rgb is not None and 'Emission Color' in n.inputs and not n.inputs['Emission Color'].is_linked:
                n.inputs['Emission Color'].default_value = (*emit_rgb, 1.0)
            if emit_str is not None and 'Emission Strength' in n.inputs:
                n.inputs['Emission Strength'].default_value = emit_str

set_mat(
    'MC_DieCut_FaceLit',
    base_rgb=(0.45, 0.001, 0.015),
    rough=0.26,
    spec=0.18,
    coat=0.0,
    emit_rgb=(0.78, 0.001, 0.018),
    emit_str=1.25,
)
set_mat(
    'MC_DieCut_SideReturn',
    base_rgb=(0.24, 0.002, 0.012),
    rough=0.22,
    spec=0.35,
    coat=0.3,
)
set_mat(
    'MC_DieCut_HaloLit',
    base_rgb=(1.0, 0.98, 0.99),
    rough=0.15,
    emit_rgb=(1.0, 0.97, 0.99),
    emit_str=8.5,
)

# Deepen MC_Pink_Soft arch slightly so pink reads lush & crisp against white LEDs & deep crimson logo
set_mat('MC_Pink_Soft', base_rgb=(0.93, 0.34, 0.52), rough=0.36, coat=0.12)

# Keep badges crisp & legible
for mname in ['MC_Badge_PDRN', 'MC_Badge_Peptide', 'MC_Badge_Niacin', 'MC_Badge_Glass']:
    set_mat(mname, emit_str=0.10, rough=0.28, coat=0.0, spec=0.18)

bpy.ops.wm.save_as_mainfile(filepath=BLEND_PATH)
print("SAVED FIXED PTB1 LOGO BLEND:", BLEND_PATH, flush=True)

scene.camera = bpy.data.objects["08_PTB1_Front"]
out_p = os.path.join(OUT_DIR, "08_PTB1_Front_RichCycles.png")
scene.render.filepath = out_p
bpy.ops.render.render(write_still=True)
shutil.copy2(out_p, os.path.join(ART_DIR, "08_PTB1_Front_RichCycles.png"))
print("RE-RENDERED PTB1 CRISP CRIMSON LOGO:", out_p, flush=True)
