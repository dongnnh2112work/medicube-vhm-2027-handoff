import json, os, subprocess, sys, time

PRES_ID   = "1HN1OJRNPOMiSDBI-D_NaIVQmOaFL7X1c9nawECij0DA"
ASSET_DIR = "/Users/elyx/.gemini/antigravity/brain/6a82f418-e04b-4329-b1db-026644f56fbd/scratch/gslides_content_assets"
WORK_DIR  = "/Users/elyx/.gemini/antigravity/brain/6a82f418-e04b-4329-b1db-026644f56fbd/scratch/humanize"
BATCH_FN  = os.path.join(WORK_DIR, "humanized_batch.json")
IDS_FN    = os.path.join(WORK_DIR, "humanized_ids.json")
os.makedirs(WORK_DIR, exist_ok=True)

# Native deck tokens (matched to p1, p2, p8, p9, p23)
CRIMSON    = "#C30E2E"
HERO_PINK  = "#FC9CB2"
BLUSH_BG   = "#FDE7EA"
SOFT_BLUSH = "#FFF5F7"
PINK_LINE  = "#F0CBD2"
INK        = "#231815"
MUTED      = "#6B4E53"
WHITE      = "#FFFFFF"

F_DISP = "Fraunces"
F_BODY = "Inter"

# 1. Remove ONLY the 5 overstuffed AI-templated slides WE created in the prior turn (NEVER touch user slides!)
our_old_slides = [
    "slide_1796641049813778000_46",
    "slide_1796641049813832000_79",
    "slide_1796641049813887000_119",
    "slide_1796641049813952000_169",
    "slide_1796641049814179000_216",
]
cur_slides = [s["objectId"] for s in json.loads(
    subprocess.run(["gslides", "readonly", "list-slides", PRES_ID, "--json"], capture_output=True, text=True, check=True).stdout
)]
for sid in our_old_slides:
    if sid in cur_slides:
        r = subprocess.run(["gslides", "mutate", "delete-slide", PRES_ID, sid], capture_output=True, text=True)
        print(f"Removed prior generated slide {sid}: rc={r.returncode}", flush=True)

ops = []

def add_clean_header(sid, breadcrumb, headline, hl_size=22):
    """Minimal native header: top crimson stripe, single breadcrumb, editorial conclusion title. ZERO redundant right pills."""
    ops.append({"op": "add-slide", "layout": "BLANK", "id": sid})
    ops.append({"op": "set-background", "slide": sid, "color": WHITE})
    ops.append({"op": "add-shape", "slide": sid, "shape_type": "RECTANGLE",
                "x": 0, "y": 0, "width": 960, "height": 4.3, "background_color": CRIMSON})
    ops.append({"op": "add-shape", "slide": sid, "shape_type": "RECTANGLE",
                "x": 39.6, "y": 20.2, "width": 17.3, "height": 2.9, "background_color": CRIMSON})
    ops.append({"op": "add-textbox", "slide": sid, "text": breadcrumb,
                "x": 63.4, "y": 11.5, "width": 660, "height": 21.6,
                "font_family": F_BODY, "font_size": 9.5, "bold": True, "color": MUTED,
                "content_alignment": "MIDDLE"})
    ops.append({"op": "add-textbox", "slide": sid, "text": headline,
                "x": 39.6, "y": 46.0, "width": 880, "height": 46.0,
                "font_family": F_DISP, "font_size": hl_size, "bold": True, "color": INK,
                "line_spacing": 112, "content_alignment": "MIDDLE"})

# ==============================================================================
# A. UPDATE p9 (02 CONCEPT · BIG IDEA & TAGLINE) IN-PLACE (Natural Vietnamese, 11pt!)
# ==============================================================================
ops.append({"op": "update-text", "element": "p9_tagvi",
            "text": "Hiểu da mình, rạng ngời theo cách riêng."})
ops.append({"op": "style-text", "element": "p9_tagvi",
            "font_family": F_BODY, "font_size": 13, "bold": False, "color": INK})

ops.append({"op": "update-text", "element": "p9_i18",
            "text": "Cùng Blue Ocean trở lại chính hãng, Medicube đưa trọn Skin Transformation Ecosystem đến Việt Nam: 5 dòng dược mỹ phẩm (PDRN Pink, Zero Pore) cùng máy làm đẹp AGE-R."})
ops.append({"op": "style-text", "element": "p9_i18",
            "font_family": F_BODY, "font_size": 10.5, "bold": False, "color": INK})

ops.append({"op": "update-text", "element": "p9_i21",
            "text": "Glow Your Way nói rõ quyền chọn routine riêng chỉ trong ba chữ, đủ gọn để đọc từ xa trên booth và mở đầu clip của KOL."})
ops.append({"op": "style-text", "element": "p9_i21",
            "font_family": F_BODY, "font_size": 10.5, "bold": False, "color": INK})

ops.append({"op": "update-text", "element": "p9_body3",
            "text": "Hiểu da qua 5 nhóm nhu cầu, thử trực tiếp PDRN Pink và máy AGE-R, rồi tự tin với vẻ rạng rỡ của riêng mình."})
ops.append({"op": "style-text", "element": "p9_body3",
            "font_family": F_BODY, "font_size": 10.5, "bold": False, "color": INK})

ops.append({"op": "set-notes", "slide": "p9",
            "text": "Slide này giữ nguyên tên sự kiện Glow Your Way vì ngắn, đọc rõ từ xa và dễ lên clip TikTok. Điểm mới so với giai đoạn trước là nhấn mạnh Blue Ocean phân phối chính hãng cùng bộ 5 dòng sản phẩm đi kèm máy AGE-R, thay vì chỉ nói chung chung về skincare."})

# ==============================================================================
# B. UPDATE p23 (05 HÀNH TRÌNH TRẢI NGHIỆM) IN-PLACE (Plain Vietnamese, zero '>'/'—')
# ==============================================================================
p23_cards = [
    ("p23_i14", "Nhận thẻ",        "p23_i16", "Check-in",          "p23_i17", "Nhận Journey Card, chọn 1 trong 5 nhu cầu da."),
    ("p23_i22", "Thử 5 dòng da",   "p23_i24", "Đóng dấu Thử da",   "p23_i25", "Test dòng hợp da, PDRN Pink và máy AGE-R."),
    ("p23_i30", "Chụp ảnh",        "p23_i32", "Đóng dấu Chụp ảnh", "p23_i33", "Chụp PTB1 hoặc gương Serum, đăng kèm hashtag."),
    ("p23_i38", "Chơi hủ kem",     "p23_i40", "Đóng dấu Game",     "p23_i41", "Đủ 3 dấu mở lượt xúc bóng trong hủ kem 1,8m."),
    ("p23_i46", "Đổi quà & mua",   "p23_i48", "Hoàn tất thẻ",      "p23_i49", "Đổi quà game và mua Glow Up Combo tại Hasaki."),
]
for id_t, txt_t, id_b, txt_b, id_d, txt_d in p23_cards:
    ops.append({"op": "update-text", "element": id_t, "text": txt_t})
    ops.append({"op": "style-text", "element": id_t, "font_family": F_DISP, "font_size": 13.5, "bold": True, "color": INK})
    ops.append({"op": "update-text", "element": id_b, "text": txt_b})
    ops.append({"op": "style-text", "element": id_b, "font_family": F_BODY, "font_size": 9.5, "bold": True, "color": CRIMSON})
    ops.append({"op": "update-text", "element": id_d, "text": txt_d})
    ops.append({"op": "style-text", "element": id_d, "font_family": F_BODY, "font_size": 9.5, "bold": False, "color": MUTED})

ops.append({"op": "update-text", "element": "p23_i52",
            "text": "14:30 Friends of BLO (2 tiếng riêng). 18:00 KOL check-in, quay booth và hủ kem. 19:00 khai mạc, công bố BLO. 19:30 demo sản phẩm và livestream sân khấu. 20:00 minigame. 20:40 nhận door gift."})
ops.append({"op": "style-text", "element": "p23_i52", "font_family": F_BODY, "font_size": 10, "bold": False, "color": WHITE})

ops.append({"op": "update-text", "element": "p23_i55",
            "text": "10:00 - 12:00 Early Bird cho 50 - 100 khách đầu ngày. Đi đủ 5 bước và chơi hủ kem 1,8m. 14:00 và 18:30 livestream, minigame sân khấu 5m. Đổi quà và nhận GWP Tết tại Hasaki."})
ops.append({"op": "style-text", "element": "p23_i55", "font_family": F_BODY, "font_size": 10, "bold": False, "color": INK})

ops.append({"op": "set-notes", "slide": "p23",
            "text": "Luồng 5 bước này đi một chiều từ cổng Tây qua bàn thử 5 dòng phía Bắc, vòng sang gương Serum phía Nam, vào hủ kem 1,8m ở giữa rồi kết thúc tại quầy Hasaki. Khách không bị quay ngược đầu nên giờ cao điểm cuối tuần đỡ nghẽn."})

# ==============================================================================
# 1. S_INS — 01 THE INSIGHT (Asymmetric Editorial: Big Numbers Left + Clean Prose Right, ZERO cards!)
# ==============================================================================
add_clean_header(
    "S_INS",
    "01 THE INSIGHT / BỐI CẢNH THỊ TRƯỜNG",
    "Khách Việt tìm routine riêng cho da, còn Medicube có đủ cả sản phẩm lẫn máy làm đẹp.",
    hl_size=19.5
)
# Horizontal rule under headline
ops.append({"op": "add-shape", "slide": "S_INS", "shape_type": "RECTANGLE",
            "x": 39.6, "y": 102, "width": 880.8, "height": 1.2, "background_color": PINK_LINE})
# Vertical rule separating Big Numbers (left 305pt) and Editorial Points (right 545pt)
ops.append({"op": "add-shape", "slide": "S_INS", "shape_type": "RECTANGLE",
            "x": 350, "y": 120, "width": 1.2, "height": 384, "background_color": PINK_LINE})

left_stats = [
    (124, "81%",  "Gen Z Việt chuộng trải nghiệm skincare vui và khác biệt (Mintel)."),
    (258, "#1",   "Thương hiệu ghép dược mỹ phẩm lâm sàng với máy làm đẹp AGE-R."),
    (392, "200+", "Điểm bán lẻ và 500+ Creators trong mạng lưới Blue Ocean 2027."),
]
for sy, num, cap in left_stats:
    ops.append({"op": "add-textbox", "slide": "S_INS", "text": num,
                "x": 39.6, "y": sy, "width": 290, "height": 48,
                "font_family": F_DISP, "font_size": 38, "bold": True, "color": CRIMSON,
                "content_alignment": "MIDDLE"})
    ops.append({"op": "add-textbox", "slide": "S_INS", "text": cap,
                "x": 39.6, "y": sy + 50, "width": 290, "height": 46,
                "font_family": F_BODY, "font_size": 10.5, "bold": False, "color": MUTED,
                "line_spacing": 128, "content_alignment": "TOP"})

right_pts = [
    (124, "Khách 22 đến 30 tuổi",
     "Chọn sản phẩm theo bảng thành phần và nhu cầu da riêng (74% coi trọng cảm giác dùng, Mintel và 62% xem làm đẹp là cá tính, Deloitte). Nhóm 30 đến 45 tuổi ưu tiên dược mỹ phẩm chống lão hóa."),
    (258, "Khoảng trống thị trường",
     "Hàng xách tay từng khiến Medicube chỉ gắn với Zero Pore Pad. Đối thủ đều thiếu một vế (Foreo chỉ có máy, Halio thiếu nền tảng lâm sàng), còn Medicube có đủ 5 dòng sản phẩm (PDRN Pink đoạt Science Cream 2026) đi cùng AGE-R."),
    (392, "Vai trò của Blue Ocean",
     "Blue Ocean phân phối chính hãng tại Việt Nam. Pop-up 8x15m tại Vạn Hạnh Mall cho khách tự thử sản phẩm và kết nối giới Beauty Creators, bác sĩ da liễu, Hasaki."),
]
for py, ptitle, pbody in right_pts:
    ops.append({"op": "add-textbox", "slide": "S_INS", "text": ptitle,
                "x": 380, "y": py, "width": 540, "height": 26,
                "font_family": F_DISP, "font_size": 15, "bold": True, "color": INK,
                "content_alignment": "MIDDLE"})
    ops.append({"op": "add-textbox", "slide": "S_INS", "text": pbody,
                "x": 380, "y": py + 29, "width": 540, "height": 84,
                "font_family": F_BODY, "font_size": 11.2, "bold": False, "color": INK,
                "line_spacing": 132, "content_alignment": "TOP"})

ops.append({"op": "set-notes", "slide": "S_INS",
            "text": "Ở slide mở đầu này, mình chốt ba lý do phải làm pop-up quy mô 8x15m ngay dịp trước Tết. Thứ nhất, tệp chính 22 đến 30 tuổi bây giờ rất rành thành phần và thích trải nghiệm thật chứ không nghe quảng cáo một chiều, số liệu Mintel và Deloitte trong brief đã chứng minh rõ. Thứ hai, giai đoạn trước Medicube bán qua xách tay và giảm giá nên khách chỉ biết Zero Pore Pad, trong khi các đối thủ như Foreo, Halio hay Ya-Man đều chỉ mạnh một mảnh. Thứ ba, Blue Ocean vào làm nhà phân phối chính hãng nên pop-up phải làm trọn cả hai việc: cho khách trải nghiệm và kéo lại niềm tin từ giới Beauty Creators, bác sĩ da liễu và hệ thống bán lẻ như Hasaki."})

# ==============================================================================
# 2. S_CON_OPTS — 02 CONCEPT · TAGLINE OPTIONS (3 Clean Horizontal Typographic Specimen Rows!)
# ==============================================================================
add_clean_header(
    "S_CON_OPTS",
    "02 CONCEPT / PHƯƠNG ÁN TAGLINE",
    "Chọn cặp tagline song ngữ đi cùng Glow Your Way.",
    hl_size=21
)

rows_tag = [
    (112, True,  "OPTION 01 (ĐỀ XUẤT CHÍNH)",
     "Know your skin, own your glow.",
     "Hiểu da mình, rạng ngời theo cách riêng.",
     "Gần gũi khách 22 đến 30 tuổi, khớp 5 bước tại sự kiện.\nBản trang trọng cho báo chí: Thấu hiểu làn da, rạng ngời bản sắc."),
    (248, False, "OPTION 02 (CÔNG NGHỆ & GAME)",
     "Decode your skin. Unlock your glow.",
     "Giải mã làn da, mở khóa vẻ rạng ngời.",
     "Hợp nhịp clip TikTok của KOL. Decode gắn với bước chọn nhu cầu da,\ncòn Unlock gắn với máy AGE-R và mở quà hủ kem 1,8m."),
    (384, False, "OPTION 03 (DƯỢC MỸ PHẨM LÂM SÀNG)",
     "Backed by science. Tailored to your glow.",
     "Chuẩn khoa học làn da, rạng rỡ theo cách riêng.",
     "Đưa bảo chứng khoa học (Science Cream 2026, bác sĩ da liễu)\nlên trước để tách Medicube khỏi nhóm skincare phổ thông."),
]

for ry, is_main, lbl, en_t, vi_t, why in rows_tag:
    # Subtle soft highlight strip ONLY on Option 01, pure white with hairline on Options 02 & 03
    if is_main:
        ops.append({"op": "add-shape", "slide": "S_CON_OPTS", "shape_type": "ROUND_RECTANGLE",
                    "x": 39.6, "y": ry, "width": 880.8, "height": 120, "background_color": SOFT_BLUSH})
        ops.append({"op": "add-shape", "slide": "S_CON_OPTS", "shape_type": "RECTANGLE",
                    "x": 39.6, "y": ry + 14, "width": 4, "height": 92, "background_color": CRIMSON})
    else:
        ops.append({"op": "add-shape", "slide": "S_CON_OPTS", "shape_type": "RECTANGLE",
                    "x": 39.6, "y": ry, "width": 880.8, "height": 1.2, "background_color": PINK_LINE})

    ops.append({"op": "add-textbox", "slide": "S_CON_OPTS", "text": lbl,
                "x": 58, "y": ry + 12, "width": 440, "height": 18,
                "font_family": F_BODY, "font_size": 8.8, "bold": True,
                "color": CRIMSON if is_main else MUTED, "content_alignment": "MIDDLE"})
    ops.append({"op": "add-textbox", "slide": "S_CON_OPTS", "text": en_t,
                "x": 58, "y": ry + 32, "width": 460, "height": 42,
                "font_family": F_DISP, "font_size": 20.5, "bold": True, "italic": True,
                "color": CRIMSON if is_main else INK, "content_alignment": "MIDDLE"})
    ops.append({"op": "add-textbox", "slide": "S_CON_OPTS", "text": vi_t,
                "x": 58, "y": ry + 76, "width": 460, "height": 28,
                "font_family": F_BODY, "font_size": 11.5, "bold": True, "color": INK,
                "content_alignment": "MIDDLE"})
    ops.append({"op": "add-textbox", "slide": "S_CON_OPTS", "text": why,
                "x": 544, "y": ry + 32, "width": 360, "height": 74,
                "font_family": F_BODY, "font_size": 10.5, "bold": False, "color": MUTED,
                "line_spacing": 132, "content_alignment": "MIDDLE"})

ops.append({"op": "set-notes", "slide": "S_CON_OPTS",
            "text": "Ở đây mình đưa ba phương án tagline để sếp và client chọn một hướng chốt in lên booth. Option 1 giữ bản gốc nhưng sửa câu tiếng Việt mềm hơn để khớp giới trẻ. Option 2 nghiêng về không khí công nghệ và trò chơi mở khóa tại sự kiện. Option 3 nhấn mạnh chất dược mỹ phẩm lâm sàng nếu phía Medicube muốn tách hẳn khỏi các hãng skincare phổ thông."})

# ==============================================================================
# 3. S_GAME — 04 THE ACTIVATION · GAME HỦ KEM 1,8M (Visual-First 55% Photo Left + Compact Right)
# ==============================================================================
add_clean_header(
    "S_GAME",
    "04 THE ACTIVATION / GAME HỦ KEM 1,8M",
    "Hủ kem PDRN giữa sảnh kéo khách từ cả hai tầng mall.",
    hl_size=21
)
# Real 3D Game Jar photo (act_game_hero.jpg) will be inserted left at x=39.6, y=108, w=495, h=302
# Caption bar directly under the 3D photo
ops.append({"op": "add-shape", "slide": "S_GAME", "shape_type": "ROUND_RECTANGLE",
            "x": 39.6, "y": 424, "width": 495, "height": 76, "background_color": INK})
ops.append({"op": "add-textbox", "slide": "S_GAME",
            "text": "ĐẨY ĐƠN TRỰC TIẾP TẠI QUẦY HASAKI",
            "x": 58, "y": 433, "width": 458, "height": 18,
            "font_family": F_BODY, "font_size": 8.8, "bold": True, "color": HERO_PINK,
            "content_alignment": "MIDDLE"})
ops.append({"op": "add-textbox", "slide": "S_GAME",
            "text": "Khách mua Glow Up Combo được tặng thêm 1 lượt xúc bóng VIP (chỉ tính hai mức giải lớn).",
            "x": 58, "y": 453, "width": 458, "height": 38,
            "font_family": F_BODY, "font_size": 10.8, "bold": False, "color": WHITE,
            "line_spacing": 124, "content_alignment": "MIDDLE"})

# Right column: How to play + clean 4x3 prize table
ops.append({"op": "add-textbox", "slide": "S_GAME",
            "text": "Cách chơi (30 đến 45 giây mỗi lượt)",
            "x": 560, "y": 108, "width": 360, "height": 26,
            "font_family": F_DISP, "font_size": 15, "bold": True, "color": INK,
            "content_alignment": "MIDDLE"})
ops.append({"op": "add-textbox", "slide": "S_GAME",
            "text": "Tích đủ 3 dấu trên thẻ để nhận 1 lượt dùng vợt xúc bóng viên nang hồng trong 15 giây. Mỗi giờ phục vụ 60 đến 80 khách, lượt nào cũng có quà.",
            "x": 560, "y": 138, "width": 360, "height": 84,
            "font_family": F_BODY, "font_size": 11.2, "bold": False, "color": INK,
            "line_spacing": 132, "content_alignment": "TOP"})

ops.append({"op": "add-textbox", "slide": "S_GAME",
            "text": "Cơ cấu 3 mức bóng trong hủ",
            "x": 560, "y": 236, "width": 360, "height": 24,
            "font_family": F_DISP, "font_size": 14.5, "bold": True, "color": INK,
            "content_alignment": "MIDDLE"})

ops.append({"op": "add-table", "slide": "S_GAME", "id": "TBL_GAME",
            "rows": 4, "cols": 3, "x": 560, "y": 266, "width": 360, "height": 234})
ops.append({"op": "updateTableColumnProperties", "table": "TBL_GAME",
            "columnIndices": [0], "tableColumnProperties": {"columnWidth": {"magnitude": 1180000, "unit": "EMU"}}})
ops.append({"op": "updateTableColumnProperties", "table": "TBL_GAME",
            "columnIndices": [1], "tableColumnProperties": {"columnWidth": {"magnitude": 720000, "unit": "EMU"}}})
ops.append({"op": "updateTableColumnProperties", "table": "TBL_GAME",
            "columnIndices": [2], "tableColumnProperties": {"columnWidth": {"magnitude": 2672000, "unit": "EMU"}}})

game_rows = [
    ("LOẠI BÓNG", "TỶ LỆ", "QUÀ TẶNG"),
    ("Đỏ đậm",    "5%",    "Fullsize, bộ travel PDRN hoặc voucher lớn Hasaki"),
    ("Hồng đậm",  "35%",   "Bộ dùng thử PDRN Pink, Zero Pore Pad và voucher combo"),
    ("Hồng phấn", "60%",   "Gương bỏ túi, sticker hoặc cài tóc kèm voucher Hasaki"),
]
for ri, row in enumerate(game_rows):
    is_h = (ri == 0)
    bg = CRIMSON if is_h else (SOFT_BLUSH if ri % 2 == 1 else WHITE)
    for ci, val in enumerate(row):
        ops.append({"op": "set-table-cell", "table": "TBL_GAME", "row": ri, "col": ci,
                    "text": val, "font_family": F_BODY, "font_size": 9.8,
                    "bold": (is_h or ci < 2),
                    "color": WHITE if is_h else (CRIMSON if (ri == 1 and ci < 2) else INK),
                    "background_color": bg})

ops.append({"op": "set-notes", "slide": "S_GAME",
            "text": "Hủ kem đường kính 1,8m đặt ngay tâm sảnh để khách đi tầng hai Vạn Hạnh Mall nhìn xuống thấy ngay. Luật xúc bóng 15 giây vừa gợi nhớ viên nang hồng trong lọ PDRN Pink vừa xử lý nhanh 60 đến 80 khách mỗi giờ, không bị ùn trước sân khấu. Điểm ăn tiền nằm ở lượt xúc VIP khi mua Glow Up Combo để kéo khách sang chốt đơn tại quầy Hasaki."})

# ==============================================================================
# 4. S_PRESS — 05 KỊCH BẢN NGÀY PRESS (THỨ 6) — Spacious Full-Width Table (10.2pt!)
# ==============================================================================
add_clean_header(
    "S_PRESS",
    "05 HÀNH TRÌNH VÀ LỊCH / KỊCH BẢN NGÀY PRESS (THỨ 6)",
    "Thứ 6 dành riêng cho đối tác Blue Ocean, báo chí và Beauty Creators.",
    hl_size=20.5
)

# Top Espresso Strip: Private session
ops.append({"op": "add-shape", "slide": "S_PRESS", "shape_type": "ROUND_RECTANGLE",
            "x": 39.6, "y": 104, "width": 880.8, "height": 68, "background_color": INK})
ops.append({"op": "add-textbox", "slide": "S_PRESS",
            "text": "14:30 - 16:30  /  PHIÊN RIÊNG FRIENDS OF BLUE OCEAN (2 TIẾNG)",
            "x": 58, "y": 112, "width": 844, "height": 20,
            "font_family": F_BODY, "font_size": 9.5, "bold": True, "color": HERO_PINK,
            "content_alignment": "MIDDLE"})
ops.append({"op": "add-textbox", "slide": "S_PRESS",
            "text": "Đón đối tác Hasaki, top sellers và khách VIP BLO tham quan 5 dòng sản phẩm, trao đổi kế hoạch 2027 và nhận quà VIP. Từ 16:30 đến 18:00 thay tester mới và xếp 50 ghế VIP.",
            "x": 58, "y": 134, "width": 844, "height": 32,
            "font_family": F_BODY, "font_size": 10.2, "bold": False, "color": WHITE,
            "line_spacing": 122, "content_alignment": "MIDDLE"})

# Full-width clean 8x2 table
ops.append({"op": "add-table", "slide": "S_PRESS", "id": "TBL_PRESS2",
            "rows": 8, "cols": 2, "x": 39.6, "y": 184, "width": 880.8, "height": 320})
ops.append({"op": "updateTableColumnProperties", "table": "TBL_PRESS2",
            "columnIndices": [0], "tableColumnProperties": {"columnWidth": {"magnitude": 1880000, "unit": "EMU"}}})
ops.append({"op": "updateTableColumnProperties", "table": "TBL_PRESS2",
            "columnIndices": [1], "tableColumnProperties": {"columnWidth": {"magnitude": 9306160, "unit": "EMU"}}})

press2_rows = [
    ("KHUNG GIỜ", "PHIÊN TỐI (OFFICIAL RELAUNCH & CREATORS NIGHT)"),
    ("18:00 - 19:00", "Đón VIP và KOL, quay clip tại PTB1, bàn thử 5 dòng, gương Serum và hủ kem."),
    ("19:00 - 19:10", "MC mở màn, đại diện Medicube và Blue Ocean phát biểu (Anh - Việt)."),
    ("19:10 - 19:30", "Nghi thức công bố Blue Ocean phân phối chính hãng và ra mắt Glow Up Combo."),
    ("19:30 - 20:00", "Bác sĩ da liễu và KOL demo PDRN Pink, Zero Pore, máy AGE-R và livestream sân khấu 5m."),
    ("20:00 - 20:30", "Minigame hỏi đáp trên sân khấu, tặng Glow Up Combo và máy AGE-R."),
    ("20:30 - 20:40", "Tặng hoa và chụp ảnh tập thể cùng đối tác, bác sĩ và KOL."),
    ("20:40 - 20:50", "Trả thẻ và nhận Door Gift phân sẵn theo nhóm tại cổng Tây."),
]
for ri, (c0, c1) in enumerate(press2_rows):
    is_h = (ri == 0)
    is_hi = ri in (3, 4)
    bg = CRIMSON if is_h else (BLUSH_BG if is_hi else (SOFT_BLUSH if ri % 2 == 1 else WHITE))
    ops.append({"op": "set-table-cell", "table": "TBL_PRESS2", "row": ri, "col": 0,
                "text": c0, "font_family": F_BODY, "font_size": 10.2, "bold": True,
                "color": WHITE if is_h else (CRIMSON if is_hi else INK), "background_color": bg})
    ops.append({"op": "set-table-cell", "table": "TBL_PRESS2", "row": ri, "col": 1,
                "text": c1, "font_family": F_BODY, "font_size": 10.2, "bold": (is_h or is_hi),
                "color": WHITE if is_h else INK, "background_color": bg})

ops.append({"op": "set-notes", "slide": "S_PRESS",
            "text": "Ngày Thứ 6 chia hai phiên để phục vụ hai nhóm khách khác nhau. Buổi chiều 2 tiếng dành riêng cho Friends of Blue Ocean và đối tác bán lẻ trao đổi công việc yên tĩnh trước khi mall đông. Buổi tối từ 18 giờ bám sát khung giờ trong brief (chỉnh lại giờ kết thúc 20:40 cho liền mạch), trọng tâm là nghi thức công bố BLO lúc 19:10 và phần demo kết hợp livestream lúc 19:30."})

# ==============================================================================
# 5. S_PUBLIC — 05 HAI NGÀY PUBLIC (THỨ 7 & CHỦ NHẬT) — 3 Vertical Time Columns!
# ==============================================================================
add_clean_header(
    "S_PUBLIC",
    "05 HÀNH TRÌNH VÀ LỊCH / HAI NGÀY PUBLIC (THỨ 7 & CHỦ NHẬT)",
    "Cuối tuần dọn sạch 50 ghế để mở rộng sảnh, kéo khách từ sáng tới tối.",
    hl_size=20.5
)
ops.append({"op": "add-shape", "slide": "S_PUBLIC", "shape_type": "RECTANGLE",
            "x": 39.6, "y": 104, "width": 880.8, "height": 1.2, "background_color": PINK_LINE})

pub_cols = [
    (39.6,  "10:00 - 12:00", "Early Bird sáng sớm",
     "Tặng 50 đến 100 suất đầu ngày (sample PDRN Pink, Zero Pore Pad và voucher Hasaki) kèm ưu tiên lượt chơi hủ kem.\n\nMục tiêu là tạo đám đông phủ sảnh ngay giờ Vạn Hạnh Mall mở cửa."),
    (340.0, "10:00 - 21:30", "Trải nghiệm và bán hàng",
     "Khách tự do thử 5 dòng sản phẩm, chụp hai photobooth và xúc bóng tại hủ kem 1,8m suốt cả ngày.\n\nQuầy Hasaki trả quà game, bán Glow Up Combo, Zero Pore Pad 2.0 với ưu đãi sự kiện và quà Tết theo hóa đơn."),
    (640.4, "14:00 & 18:30", "Livestream và minigame",
     "Sân khấu 5m chạy phiên livestream TikTok và Shopee cùng Beauty Creators (nối sóng Marathon Live của BLO).\n\nXen kẽ minigame 15 phút hút khách từ tầng 1 và tầng 2 xuống đổi voucher tại Hasaki."),
]

for ci, (cx, t_big, t_sub, body) in enumerate(pub_cols):
    if ci > 0:
        ops.append({"op": "add-shape", "slide": "S_PUBLIC", "shape_type": "RECTANGLE",
                    "x": cx - 18, "y": 128, "width": 1.2, "height": 356, "background_color": PINK_LINE})
    ops.append({"op": "add-textbox", "slide": "S_PUBLIC", "text": t_big,
                "x": cx, "y": 132, "width": 270, "height": 44,
                "font_family": F_DISP, "font_size": 25, "bold": True, "color": CRIMSON,
                "content_alignment": "MIDDLE"})
    ops.append({"op": "add-textbox", "slide": "S_PUBLIC", "text": t_sub,
                "x": cx, "y": 182, "width": 270, "height": 28,
                "font_family": F_DISP, "font_size": 15.5, "bold": True, "color": INK,
                "content_alignment": "MIDDLE"})
    ops.append({"op": "add-shape", "slide": "S_PUBLIC", "shape_type": "RECTANGLE",
                "x": cx, "y": 218, "width": 44, "height": 2.5, "background_color": CRIMSON})
    ops.append({"op": "add-textbox", "slide": "S_PUBLIC", "text": body,
                "x": cx, "y": 236, "width": 270, "height": 248,
                "font_family": F_BODY, "font_size": 11.4, "bold": False, "color": INK,
                "line_spacing": 136, "content_alignment": "TOP"})

ops.append({"op": "set-notes", "slide": "S_PUBLIC",
            "text": "Sang Thứ 7 và Chủ Nhật, toàn bộ 50 ghế VIP được dọn vào kho để sảnh giữa thoáng hẳn, đón lưu lượng khách đi mua sắm cuối tuần trước Tết. Buổi sáng dùng 50 đến 100 suất Early Bird làm mồi kéo khách từ 10 giờ, còn hai khung giờ đông nhất 14 giờ và 18 giờ 30 dùng sân khấu 5m để vừa bán hàng qua livestream vừa gọi khách hai tầng mall xuống chơi minigame."})

# ==============================================================================
# 6. S_OPS_VIP — 05 VẬN HÀNH KHÁCH VIP & AN NINH MÁY AGE-R (Contrast Split 50/50)
# ==============================================================================
add_clean_header(
    "S_OPS_VIP",
    "05 HÀNH TRÌNH VÀ LỊCH / VẬN HÀNH VIP & AN NINH THIẾT BỊ",
    "Tách luồng đón KOL để quay gọn trong 1 tiếng, khóa 3 lớp cho máy AGE-R.",
    hl_size=20
)

# Left panel: Soft Blush
ops.append({"op": "add-shape", "slide": "S_OPS_VIP", "shape_type": "ROUND_RECTANGLE",
            "x": 39.6, "y": 106, "width": 426, "height": 396, "background_color": SOFT_BLUSH})
ops.append({"op": "add-textbox", "slide": "S_OPS_VIP",
            "text": "Phục vụ KOL, KOC và Friends of BLO",
            "x": 64, "y": 128, "width": 378, "height": 30,
            "font_family": F_DISP, "font_size": 16, "bold": True, "color": CRIMSON,
            "content_alignment": "MIDDLE"})
ops.append({"op": "add-shape", "slide": "S_OPS_VIP", "shape_type": "RECTANGLE",
            "x": 64, "y": 166, "width": 378, "height": 1.2, "background_color": PINK_LINE})

vip_steps = [
    (184, "Check-in dưới 30 giây",
     "Chia sẵn 3 nhóm trên iPad cổng Tây (Friends of BLO, Top Creators và bác sĩ, KOC và báo chí) để soát tên nhanh."),
    (282, "PR Runner dẫn quay (18:00 - 19:00)",
     "Mỗi bạn đi kèm 3 đến 5 KOL, giữ góc máy trống ở PTB1, quầy PDRN, gương Serum và hủ kem, rồi dẫn về đúng ghế có tên."),
    (386, "Door Gift dưới 20 giây",
     "Từ 20:25, kho 5m chuyển sẵn túi quà xếp theo chữ cái ra cổng Tây để khách nhận nhanh, không ùn cửa ra."),
]
for vy, vt, vb in vip_steps:
    ops.append({"op": "add-textbox", "slide": "S_OPS_VIP", "text": vt,
                "x": 64, "y": vy, "width": 378, "height": 24,
                "font_family": F_BODY, "font_size": 11.2, "bold": True, "color": INK,
                "content_alignment": "MIDDLE"})
    ops.append({"op": "add-textbox", "slide": "S_OPS_VIP", "text": vb,
                "x": 64, "y": vy + 25, "width": 378, "height": 64,
                "font_family": F_BODY, "font_size": 10.6, "bold": False, "color": MUTED,
                "line_spacing": 128, "content_alignment": "TOP"})

# Right panel: Dark Espresso
ops.append({"op": "add-shape", "slide": "S_OPS_VIP", "shape_type": "ROUND_RECTANGLE",
            "x": 494, "y": 106, "width": 426.4, "height": 396, "background_color": INK})
ops.append({"op": "add-textbox", "slide": "S_OPS_VIP",
            "text": "An ninh máy làm đẹp AGE-R Booster Pro",
            "x": 518, "y": 128, "width": 378, "height": 30,
            "font_family": F_DISP, "font_size": 16, "bold": True, "color": HERO_PINK,
            "content_alignment": "MIDDLE"})
ops.append({"op": "add-shape", "slide": "S_OPS_VIP", "shape_type": "RECTANGLE",
            "x": 518, "y": 166, "width": 378, "height": 1.2, "background_color": "#4A3A36"})

sec_steps = [
    (184, "Lớp 1: Dây cáp thu rút bắt âm bàn",
     "Gắn dây Retractable Security Tether (dài 80 đến 100cm) âm dưới mặt bàn acrylic để khách thử thoải mái nhưng không tách được máy."),
    (282, "Lớp 2: Đế cảm biến báo động",
     "Lắp đế Anti-theft Alarm Stand cho máy trưng bày chính, tự kêu còi nếu dây bị cắt hoặc máy bị nhấc bất thường."),
    (386, "Lớp 3: Kèm 1:1 và khóa tủ qua đêm",
     "BA trực 1:1, lau cồn đầu máy sau mỗi lượt. Cuối ngày đếm theo số seri, khóa tủ sắt trong kho 5m và bàn giao bảo vệ đêm."),
]
for sy, st, sb in sec_steps:
    ops.append({"op": "add-textbox", "slide": "S_OPS_VIP", "text": st,
                "x": 518, "y": sy, "width": 378, "height": 24,
                "font_family": F_BODY, "font_size": 11.2, "bold": True, "color": WHITE,
                "content_alignment": "MIDDLE"})
    ops.append({"op": "add-textbox", "slide": "S_OPS_VIP", "text": sb,
                "x": 518, "y": sy + 25, "width": 378, "height": 64,
                "font_family": F_BODY, "font_size": 10.6, "bold": False, "color": "#E6D8DA",
                "line_spacing": 128, "content_alignment": "TOP"})

ops.append({"op": "set-notes", "slide": "S_OPS_VIP",
            "text": "Brief yêu cầu làm rõ hai khâu hay gặp rủi ro nhất là chăm sóc KOL và bảo vệ thiết bị AGE-R. Với KOL, bố trí riêng PR Runner dẫn từng nhóm nhỏ sẽ giúp họ quay xong đủ 4 góc đẹp trước 19 giờ mà không phải tự tìm chỗ. Với máy AGE-R có giá trị cao, mình kết hợp khóa vật lý dưới mặt bàn, đế báo động và quy trình kiểm đếm số seri khi đóng kho mỗi tối."})

# ==============================================================================
# 7. S_HR — 05 PHÂN BỔ NHÂN SỰ (HR) — Single Clean Executive Table (10.5pt!)
# ==============================================================================
add_clean_header(
    "S_HR",
    "05 HÀNH TRÌNH VÀ LỊCH / PHÂN BỔ NHÂN SỰ THEO KHU VỰC",
    "Mỗi ca cần 16 nhân sự ngày Press và 15 nhân sự hai ngày cuối tuần.",
    hl_size=20.5
)

ops.append({"op": "add-table", "slide": "S_HR", "id": "TBL_HR2",
            "rows": 7, "cols": 4, "x": 39.6, "y": 108, "width": 880.8, "height": 334})
ops.append({"op": "updateTableColumnProperties", "table": "TBL_HR2",
            "columnIndices": [0], "tableColumnProperties": {"columnWidth": {"magnitude": 2220000, "unit": "EMU"}}})
ops.append({"op": "updateTableColumnProperties", "table": "TBL_HR2",
            "columnIndices": [1], "tableColumnProperties": {"columnWidth": {"magnitude": 2120000, "unit": "EMU"}}})
ops.append({"op": "updateTableColumnProperties", "table": "TBL_HR2",
            "columnIndices": [2], "tableColumnProperties": {"columnWidth": {"magnitude": 2050000, "unit": "EMU"}}})
ops.append({"op": "updateTableColumnProperties", "table": "TBL_HR2",
            "columnIndices": [3], "tableColumnProperties": {"columnWidth": {"magnitude": 4796160, "unit": "EMU"}}})

hr2_rows = [
    ("KHU VỰC", "NGÀY PRESS (THỨ 6)", "NGÀY PUBLIC (T7 - CN)", "CÔNG VIỆC CHÍNH"),
    ("Quầy Check-in & Out",   "2 lễ tân, 2 PR Runner",             "2 PG",                            "Đón khách, phát thẻ, soát VIP, trả Door Gift và Early Bird."),
    ("Bàn thử 5 dòng da",     "4 BA",                              "4 BA",                            "Tư vấn 5 nhóm da, trực PDRN Pink, kèm 1:1 máy AGE-R."),
    ("Game Hủ Kem 1,8m",      "1 PB/PG",                           "2 PB/PG",                         "Xếp hàng, bấm 15 giây, kiểm bóng và đóng dấu thẻ."),
    ("Photobooth 1 & 2 mặt",  "1 hỗ trợ, 1 media",                 "1 đến 2 PG",                      "Hỗ trợ chụp, nhắc hashtag, giữ thoáng lối biên Nam."),
    ("Quầy Hasaki",           "2 nhân sự Hasaki",                  "3 Hasaki, 1 PG quà",              "Bán Combo, thu ngân, trả quà game và quà Tết theo đơn."),
    ("Sân khấu, AV, Kho, BV", "1 quản lý, 1 AV, 2 kho, 2 bảo vệ",  "1 quản lý, 1 AV, 1 kho, 2 bảo vệ","Chạy sân khấu 5m, âm thanh ánh sáng, tiếp hàng kho, trực đêm."),
]
for ri, row in enumerate(hr2_rows):
    is_h = (ri == 0)
    bg = CRIMSON if is_h else (SOFT_BLUSH if ri % 2 == 1 else WHITE)
    for ci, val in enumerate(row):
        ops.append({"op": "set-table-cell", "table": "TBL_HR2", "row": ri, "col": ci,
                    "text": val, "font_family": F_BODY, "font_size": 9.8,
                    "bold": (is_h or ci == 0),
                    "color": WHITE if is_h else (INK if ci < 3 else MUTED),
                    "background_color": bg})

# Clean bottom total summary bar
ops.append({"op": "add-shape", "slide": "S_HR", "shape_type": "ROUND_RECTANGLE",
            "x": 39.6, "y": 462, "width": 880.8, "height": 42, "background_color": BLUSH_BG})
ops.append({"op": "add-textbox", "slide": "S_HR",
            "text": "Tổng nhân sự dự kiến:  16 người ngày Press (bao gồm 2 nhân sự Hasaki)  |  15 người/ca ngày Public (bao gồm 3 nhân sự Hasaki).",
            "x": 58, "y": 462, "width": 844, "height": 42,
            "font_family": F_BODY, "font_size": 10.5, "bold": True, "color": INK,
            "alignment": "CENTER", "content_alignment": "MIDDLE"})

ops.append({"op": "set-notes", "slide": "S_HR",
            "text": "Bảng nhân sự tách rõ hai ngày để tiện lên báo giá. Ngày Press tăng thêm PR Runner đón KOL và nhân sự kho chuẩn bị Door Gift. Hai ngày cuối tuần dồn người sang Hủ Kem 1,8m và quầy Hasaki để giải tỏa hàng chờ và tăng tốc chốt đơn."})

with open(BATCH_FN, "w") as f:
    json.dump(ops, f, ensure_ascii=False, indent=2)
print(f"Wrote {len(ops)} humanized batch ops to {BATCH_FN}", flush=True)

rb = subprocess.run(["gslides", "mutate", "batch", PRES_ID, "-f", BATCH_FN, "--json"],
                    capture_output=True, text=True)
if rb.returncode != 0:
    print("BATCH ERROR:", rb.stdout, rb.stderr)
    sys.exit(rb.returncode)

rid = json.loads(rb.stdout)["resolved_ids"]
with open(IDS_FN, "w") as f:
    json.dump(rid, f, indent=2)
print("BATCH OK! Created slides:", {k: v for k, v in rid.items() if k.startswith("S_")}, flush=True)

def run_retry(cmd, desc, retries=4):
    for attempt in range(retries):
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0:
            print(f"OK: {desc}", flush=True)
            return True
        print(f"Retry {attempt+1} ({desc}): {r.stderr.strip()[:140]}", flush=True)
        time.sleep(4 * (attempt + 1))
    print(f"FAILED: {desc}", flush=True)
    return False

# 2. Insert crisp official medicube+ dark logo into all 7 new slides + large 3D Game photo on S_GAME
logo_file = os.path.join(ASSET_DIR, "medicube_logo_dark.png")
for key in ["S_INS", "S_CON_OPTS", "S_GAME", "S_PRESS", "S_PUBLIC", "S_OPS_VIP", "S_HR"]:
    run_retry([
        "gslides", "mutate", "insert-image-from-file", PRES_ID,
        "--slide", rid[key], "--file", logo_file,
        "--x", "806.4", "--y", "12.9", "--width", "113.8", "--height", "22.1"
    ], f"Logo -> {key}")
    time.sleep(1.5)

run_retry([
    "gslides", "mutate", "insert-image-from-file", PRES_ID,
    "--slide", rid["S_GAME"], "--file", os.path.join(ASSET_DIR, "act_game_hero.jpg"),
    "--x", "39.6", "--y", "108", "--width", "495", "--height", "302"
], "Large Game Jar Photo -> S_GAME")
time.sleep(1.0)

# 3. Reorder all 7 new slides cleanly into exact narrative order
def get_ids():
    r = subprocess.run(["gslides", "readonly", "list-slides", PRES_ID, "--json"], capture_output=True, text=True, check=True)
    return [s["objectId"] for s in json.loads(r.stdout)]

def move_before(slide_id, anchor_id):
    ids = get_ids()
    src = ids.index(slide_id)
    tgt = ids.index(anchor_id)
    if src == tgt - 1:
        return
    r = subprocess.run(["gslides", "mutate", "reorder-slide", PRES_ID, "--slide", slide_id, "--position", str(tgt)],
                       capture_output=True, text=True)
    print(f"Reorder {slide_id} ({src}) -> before {anchor_id} (pos={tgt}): rc={r.returncode}", flush=True)

move_before(rid["S_INS"],      "p8")
move_before(rid["S_CON_OPTS"], "p11")
move_before(rid["S_GAME"],     "p23")
move_before(rid["S_PRESS"],    "p25")
move_before(rid["S_PUBLIC"],   "p25")
move_before(rid["S_OPS_VIP"],  "p25")
move_before(rid["S_HR"],       "p25")

final_ids = get_ids()
print(f"=== FINAL HUMANIZED DECK ORDER (count={len(final_ids)}) ===", flush=True)
for i, s in enumerate(final_ids, 1):
    print(f"{i:2d}: {s}", flush=True)

# 4. Export thumbnails for ALL 9 modified/created slides!
tdir = os.path.join(WORK_DIR, "thumbs_after")
os.makedirs(tdir, exist_ok=True)
targets = [
    ("01_INS.png",      rid["S_INS"]),
    ("02_CON_P9.png",   "p9"),
    ("03_CON_OPTS.png", rid["S_CON_OPTS"]),
    ("04_GAME.png",     rid["S_GAME"]),
    ("05_JOURNEY.png",  "p23"),
    ("06_PRESS.png",    rid["S_PRESS"]),
    ("07_PUBLIC.png",   rid["S_PUBLIC"]),
    ("08_OPS_VIP.png",  rid["S_OPS_VIP"]),
    ("09_HR.png",       rid["S_HR"]),
]
for fn, sid in targets:
    run_retry(["gslides", "readonly", "export-thumbnail", PRES_ID, os.path.join(tdir, fn), "--slide", sid], f"Thumb {fn}")
    time.sleep(0.5)

print("ALL HUMANIZED SLIDES BUILT, ORDERED, AND THUMBNAILED!", flush=True)
