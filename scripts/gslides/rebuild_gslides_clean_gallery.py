import json, os, subprocess, sys, time
from PIL import Image

PRES_ID  = "1HN1OJRNPOMiSDBI-D_NaIVQmOaFL7X1c9nawECij0DA"
DIR_15   = "/Users/elyx/Downloads/Medicube/02_Render/Option_8x15m_EEVEE"
DIR_FULL = "/Users/elyx/Downloads/Medicube/02_Render/Option_8x15m_FullBooths_EEVEE"
DIR_PE5  = "/Users/elyx/Downloads/Medicube/02_Render/Final_3D_v4_Preview_EEVEE"
JPG_DIR  = "/Users/elyx/.gemini/antigravity/brain/6a82f418-e04b-4329-b1db-026644f56fbd/scratch/gslides_jpg_clean"
BATCH_FN = "/Users/elyx/.gemini/antigravity/brain/6a82f418-e04b-4329-b1db-026644f56fbd/scratch/gslides_clean_batch.json"
os.makedirs(JPG_DIR, exist_ok=True)

# 1. Remove ONLY the 9 previous combined 3D draft slides WE created (NEVER touch original slides p1..p25!)
old_3d_slides = [
    "slide_1796631634166724000_0",
    "slide_1796631634166843000_15",
    "slide_1796631634166863000_23",
    "slide_1796631634166890000_31",
    "slide_1796631634166911000_39",
    "slide_1796631634166922000_45",
    "slide_1796631634166940000_53",
    "slide_1796631634166961000_62",
    "slide_1796631634166980000_70",
]
for sid in old_3d_slides:
    r = subprocess.run(["gslides", "mutate", "delete-slide", PRES_ID, sid], capture_output=True, text=True)
    print(f"Removed old 3D draft slide {sid}: rc={r.returncode}", flush=True)

# 2. Create 12 ULTRA-CLEAN MINIMAL GALLERY SLIDES (1 zone per slide, ONLY zone name at top, ZERO clutter!)
slides_spec = [
    ("G01_TOP",   "MẶT BẰNG 8m × 15m (TOP VIEW)"),
    ("G02_OVR",   "PHỐI CẢNH TỔNG THỂ VẠN HẠNH MALL"),
    ("G03_CI",    "QUẦY CHECK-IN"),
    ("G04_PTB1",  "PHOTOBOOTH 1"),
    ("G05_PTB2A", "PHOTOBOOTH 2 MẶT — MẶT TRONG"),
    ("G06_PTB2B", "PHOTOBOOTH 2 MẶT — MẶT NGOÀI"),
    ("G07_PE",    "PRODUCT EXPERIENCE — TỔNG THỂ & PDRN PINK"),
    ("G08_PE4",   "PRODUCT EXPERIENCE — 4 LINE SẢN PHẨM"),
    ("G09_GAME",  "GAME HỦ KEM Ø 1.80M"),
    ("G10_HSK",   "QUẦY HASAKI × MEDICUBE & BÀN AV"),
    ("G11_STG",   "STAGE LIVESTREAM 5.0M"),
    ("G12_KHO",   "MẶT SAU KHO"),
]

ops = []
for sid, title in slides_spec:
    ops.append({"op": "add-slide", "layout": "BLANK", "id": sid})
    ops.append({"op": "set-background", "slide": sid, "color": "#FFF8FA"})
    ops.append({"op": "add-textbox", "slide": sid, "text": title,
                "x": 32, "y": 16, "width": 896, "height": 34,
                "font_size": 21, "bold": True, "color": "#C30E2E", "font_family": "Montserrat"})
    ops.append({"op": "add-shape", "slide": sid, "shape_type": "RECTANGLE",
                "x": 32, "y": 54, "width": 896, "height": 2, "background_color": "#F2B6CA"})

with open(BATCH_FN, "w") as f:
    json.dump(ops, f, ensure_ascii=False, indent=2)

rb = subprocess.run(["gslides", "mutate", "batch", PRES_ID, "-f", BATCH_FN, "--json"], capture_output=True, text=True)
if rb.returncode != 0:
    print("BATCH_ERR:", rb.stdout, rb.stderr)
    sys.exit(rb.returncode)
rid = json.loads(rb.stdout)["resolved_ids"]
print("Created 12 clean minimal slides:", rid, flush=True)

# 3. Exact massive 16:9 gallery image placements (960 x 540 PT canvas, zero text clutter!):
#   - 2-up layout:  Left (32, 140, 440, 248), Right (488, 140, 440, 248)
#   - 3-up layout:  Left Hero (32, 134, 520, 293), Right Top (566, 70, 362, 204), Right Bot (566, 288, 362, 204)
#   - 4-up 2x2:     (68, 68, 396, 223), (496, 68, 396, 223), (68, 303, 396, 223), (496, 303, 396, 223)
#   - 1-up Hero:    (104, 76, 752, 423)

def three_up(sid, f_main, f_r1, f_r2):
    return [
        (sid, f_main, 32,  134, 520, 293),
        (sid, f_r1,   566, 70,  362, 204),
        (sid, f_r2,   566, 288, 362, 204),
    ]

images = []
# Slide 1: Top View 8x15m (2 big shots)
images += [
    (rid["G01_TOP"], os.path.join(DIR_15, "01_8x15m_TopPlan_Clean.png"),       32,  140, 440, 248),
    (rid["G01_TOP"], os.path.join(DIR_15, "02_8x15m_TopPlan_50ChairsVIP.png"), 488, 140, 440, 248),
]
# Slide 2: Overview (3 shots)
images += three_up(rid["G02_OVR"],
    os.path.join(DIR_FULL, "03_8x15m_Hero_SW_1F.png"),
    os.path.join(DIR_15,   "04_8x15m_Overview_2F_SW.png"),
    os.path.join(DIR_15,   "05_8x15m_Overview_2F_NE.png"))
# Slide 3: Check-In (3 shots)
images += three_up(rid["G03_CI"],
    os.path.join(DIR_FULL, "05_CheckIn_Front.png"),
    os.path.join(DIR_FULL, "06_CheckIn_SideL.png"),
    os.path.join(DIR_FULL, "07_CheckIn_SideR.png"))
# Slide 4: Photobooth 1 (3 shots — requested more photos!)
images += three_up(rid["G04_PTB1"],
    os.path.join(DIR_FULL, "08_PTB1_Front.png"),
    os.path.join(DIR_FULL, "09_PTB1_SideL.png"),
    os.path.join(DIR_FULL, "10_PTB1_SideR.png"))
# Slide 5: PTB 2 Mặt A (3 shots)
images += three_up(rid["G05_PTB2A"],
    os.path.join(DIR_FULL, "11_PTB2_MatA_Front.png"),
    os.path.join(DIR_FULL, "12_PTB2_MatA_SideL.png"),
    os.path.join(DIR_FULL, "13_PTB2_MatA_SideR.png"))
# Slide 6: PTB 2 Mặt B (3 shots)
images += three_up(rid["G06_PTB2B"],
    os.path.join(DIR_FULL, "14_PTB2_MatB_Front.png"),
    os.path.join(DIR_FULL, "15_PTB2_MatB_SideL.png"),
    os.path.join(DIR_FULL, "16_PTB2_MatB_SideR.png"))
# Slide 7: Product Experience Overview + Hero PDRN (3 shots)
images += three_up(rid["G07_PE"],
    os.path.join(DIR_FULL, "17_ProductExp_Front.png"),
    os.path.join(DIR_PE5,  "20_ProductExp_Line1_Glow.png"),
    os.path.join(DIR_FULL, "18_ProductExp_SideL.png"))
# Slide 8: Product Experience 4 Flanking Lines (4 big shots!)
images += [
    (rid["G08_PE4"], os.path.join(DIR_PE5, "21_ProductExp_Line2_Whitening.png"), 68,  68,  396, 223),
    (rid["G08_PE4"], os.path.join(DIR_PE5, "22_ProductExp_Line3_PoreCare.png"),  496, 68,  396, 223),
    (rid["G08_PE4"], os.path.join(DIR_PE5, "23_ProductExp_Line4_AntiAging.png"), 68,  303, 396, 223),
    (rid["G08_PE4"], os.path.join(DIR_PE5, "24_ProductExp_Line5_Hydrating.png"), 496, 303, 396, 223),
]
# Slide 9: Game Hủ Kem (3 shots)
images += three_up(rid["G09_GAME"],
    os.path.join(DIR_FULL, "25_Game_Front.png"),
    os.path.join(DIR_FULL, "26_Game_SideL.png"),
    os.path.join(DIR_FULL, "27_Game_SideR.png"))
# Slide 10: Hasaki & AV (3 shots)
images += three_up(rid["G10_HSK"],
    os.path.join(DIR_FULL, "28_HasakiAV_Front.png"),
    os.path.join(DIR_FULL, "29_HasakiAV_SideL.png"),
    os.path.join(DIR_FULL, "30_HasakiAV_SideR.png"))
# Slide 11: Stage 5.0m (3 shots)
images += three_up(rid["G11_STG"],
    os.path.join(DIR_FULL, "31_Stage_Front.png"),
    os.path.join(DIR_FULL, "32_Stage_SideL.png"),
    os.path.join(DIR_FULL, "33_Stage_SideR.png"))
# Slide 12: Mặt sau KHO (1 giant crisp hero shot!)
images += [
    (rid["G12_KHO"], os.path.join(DIR_FULL, "34_Stage_Rear_Kho.png"), 104, 76, 752, 423),
]

for idx, (sid, png_path, x, y, w, h) in enumerate(images, 1):
    jpath = os.path.join(JPG_DIR, f"{idx:02d}_" + os.path.splitext(os.path.basename(png_path))[0] + ".jpg")
    Image.open(png_path).convert("RGB").save(jpath, quality=92)
    cmd = ["gslides", "mutate", "insert-image-from-file", PRES_ID,
           "--slide", sid, "--file", jpath,
           "--x", str(x), "--y", str(y), "--width", str(w), "--height", str(h)]
    ok = False
    for att in range(1, 7):
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0:
            print(f"[{idx:02d}/{len(images)}] Inserted {os.path.basename(png_path)} -> {sid}", flush=True)
            ok = True
            break
        wait_s = 6 * att
        print(f"  Retry {att}/6 for {os.path.basename(png_path)} after {wait_s}s", flush=True)
        time.sleep(wait_s)
    if not ok:
        print(f"FAILED permanently on {png_path}: {r.stdout} {r.stderr}")
        sys.exit(1)
    time.sleep(1.5)

# Keep THANK YOU (p25) as the final closing slide (total slides = 14 original + 12 new = 26 -> position 26!)
rr = subprocess.run(["gslides", "mutate", "reorder-slide", PRES_ID, "--slide", "p25", "--position", "26"], capture_output=True, text=True)
print("Reordered THANK YOU (p25) to end:", rr.returncode, rr.stdout.strip(), rr.stderr.strip(), flush=True)

# Export 3 thumbnails (PTB1, PTB2A, Stage) to verify clean minimal gallery look!
thumb_dir = "/Users/elyx/.gemini/antigravity/brain/6a82f418-e04b-4329-b1db-026644f56fbd/scratch/gslides_thumbs"
for tag, sid in [("Clean_PTB1", rid["G04_PTB1"]), ("Clean_PTB2A", rid["G05_PTB2A"]), ("Clean_STG", rid["G11_STG"])]:
    out_t = os.path.join(thumb_dir, f"thumb_{tag}.png")
    subprocess.run(["gslides", "readonly", "export-thumbnail", PRES_ID, out_t, "--slide", sid], check=True)
    print("Thumbnail exported:", out_t, flush=True)
with open("/Users/elyx/.gemini/antigravity/brain/6a82f418-e04b-4329-b1db-026644f56fbd/scratch/gslides_clean_ids.json", "w") as f:
    json.dump(rid, f, indent=2)
print("ALL 12 CLEAN MINIMAL SLIDES + 34 IMAGES UPLOADED SUCCESSFULLY!")
