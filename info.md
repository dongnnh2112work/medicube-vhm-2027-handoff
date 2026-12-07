# MEDICUBE VIETNAM RELAUNCH POP-UP (VẠN HẠNH MALL · 8m × 15m)
# Master Project Context & AI Agent Handoff (`info.md`)

> **Mục đích file này:** Khi load bất kỳ AI Agent mới nào (Claude Code, Antigravity, Cursor, Codex, Gemini...) vào dự án này, chỉ cần đọc hết `info.md` (và các file liên kết trong repo) là nắm trọn **100% bối cảnh, số liệu brief, link Google Slides, luật thiết kế 3D, gu copy/tagline của khách hàng/PM, trạng thái hoàn thành và danh sách việc còn lại** mà không cần hỏi lại từ đầu.

---

## 1. Hướng Dẫn Khởi Động Nhanh Cho Agent Mới

1. **Cách xưng hô & ngôn ngữ:** Trao đổi bằng **tiếng Việt tự nhiên**, xưng **`em`**, gọi người dùng là **`anh`**. Ngắn gọn, đi thẳng vào việc, không mở bài kiểu chatbot, không dùng văn dịch cứng.
2. **4 skill biên tập / làm slide đã cài trên máy local** *(nên đọc trước khi viết copy hoặc sửa slide)*:
   - `~/.gemini/config/skills/viet-nhu-nguoi/SKILL.md` (kèm `references/slides.md` và `scripts/scan.py`)
   - `~/.gemini/config/skills/viet-humanize/SKILL.md` (kèm `scripts/vi_scan.py`)
   - `~/.gemini/config/skills/humanizer/SKILL.md`
   - `~/.gemini/config/skills/humanize-presentations/SKILL.md`
   - Xem danh sách nguồn gốc ở `docs/ai_humanizer_slide_skills_list.md`.
3. **Thứ tự đọc nhanh trong repo:**
   - `info.md` (file này) -> `docs/deck_slide_ids.json` -> `docs/deck_snapshot_text.md` -> `docs/blueprint_concept_activation.md` -> `docs/gemini_relight_prompts.md`.
4. **Nguyên tắc an toàn bắt buộc:**
   - **KHÔNG BAO GIỜ xóa slide gốc của anh** trên Google Slides nếu anh chưa yêu cầu rõ.
   - **KHÔNG BAO GIỜ bịa chi tiết 3D mới hoặc chế thêm artwork/vật thể** khi relight ảnh render.
   - **KHÔNG BAO GIỜ sửa giờ hệ thống hoặc bypass TLS/bảo mật** (xem mục 8 về lỗi môi trường đã biết).
   - **Luôn kiểm tra bằng mắt (xuất thumbnail PNG) sau mỗi lần sửa slide hoặc render 3D** trước khi báo xong.

---

## 2. Thông Tin Dự Án & Dữ Kiện Client Brief

| Hạng mục | Thông tin chính thức (từ Brief Blue Ocean Global Partners) |
| :--- | :--- |
| **Thương hiệu** | **Medicube** (thuộc APR Corporation, Seoul, ra mắt 2016) — Dược mỹ phẩm Hàn Quốc cầu nối giữa *clinical skincare* và *mainstream beauty* (*Real results · Scientific credibility*). |
| **Nhà phân phối chính thức tại VN** | **Blue Ocean Global Partners (BLO)** — One-stop Shop Beauty Distributor (*Branding × Sale Performance*, mạng lưới **200+ điểm bán offline**, **100–500+ Beauty Creators**, đã đưa Skinfood #1 và Mediheal #2 ngành Toner Pad VN). |
| **Đối tác bán lẻ tại sự kiện** | **Hasaki** (quầy bán hàng, đổi quà Journey Card & GWP ngay trong pop-up). |
| **Địa điểm & Diện tích** | Sảnh trung tâm **Vạn Hạnh Mall (TP.HCM)** — Phương án flagship **8m × 15m (120m²)** *(mở rộng từ phương án cũ 8m × 12m)*. |
| **Thời gian** | Trước Tết Nguyên Đán — **Tuần 3 hoặc Tuần 4 tháng 01/2027**, **3 ngày**: Thứ 6 (*Press Day & Friends of BLO*) + Thứ 7 & Chủ Nhật (*Public Days*). |
| **Ngân sách dự kiến** | **~30,000 USD** *(chưa bao gồm thuê địa điểm và chi phí booking KOL)*. |
| **Màu sắc chủ đạo** | **Pastel / Baby Pink**, **White**, **Soft Pink Gradients** + điểm nhấn **Medicube Crimson Red (`#C30E2E`)**. |
| **Sản phẩm Hero (#1 Focus)** | **Glow Up Combo (PDRN Pink):**<br>1. `Medicube PDRN Pink Collagen Capsule Cream (55g)` — đoạt **Science Cream of the Year (L'Officiel Beauty Choice Awards 2026 Vietnam)**; thành phần: Salmon DNA (PDRN Cá Hồi), 5% Niacinamide, Collagen & Hyaluronic Acid, Ceramide & Peptide.<br>2. `Medicube PDRN Pink Peptide Serum (30ml)`. |
| **Sản phẩm trọng tâm #2** | **Zero Pore Pad 2.0** (Exfoliate + Pore Care, nhu cầu tự nhiên rất lớn trên thị trường xách tay). |
| **Thiết bị làm đẹp** | **AGE-R Booster Pro** (bắt buộc có phương án **Device Security Equipment** nếu trưng bày/dùng thử). |
| **Khách hàng mục tiêu** | • **Primary (22–30 tuổi):** Urban Gen Z & Young Millennials, rành thành phần (*skincare-literate*), hoạt động mạnh trên TikTok. Dữ liệu trong brief: **81%** Gen Z Việt thích trải nghiệm skincare *"fun & unique"* (Mintel), **74%** coi trọng trải nghiệm cảm giác ngang công dụng kỹ thuật (Mintel), **62%** xem làm đẹp là cách thể hiện cá tính riêng (Deloitte).<br>• **Secondary (30–45 tuổi):** Millennials bước vào giai đoạn chống lão hóa, đầu tư dài hạn vào dược mỹ phẩm chuẩn lâm sàng. |
| **Lợi thế cạnh tranh cốt lõi** | **SKIN TRANSFORMATION ECOSYSTEM:** Trong khi đối thủ đều khuyết một vế (**Foreo** chỉ có máy, **Halio** thiếu định vị lâm sàng, **Ya-Man** đắt & niche), **Medicube là thương hiệu duy nhất** kết hợp đồng thời **5 dòng dược mỹ phẩm chuẩn lâm sàng** và **thiết bị làm đẹp AGE-R** (*Real Result on Real Skin*). |
| **Bối cảnh & Mục tiêu kép** | Giai đoạn trước tại VN, Medicube chủ yếu bán qua hàng xách tay (*grey market*) và đẩy sale ngắn hạn nên dễ bị đóng khung ở mảng tẩy tế bào chết.<br>**Mục tiêu sự kiện:**<br>1. Cho người tiêu dùng trải nghiệm trực tiếp hệ sinh thái sản phẩm & máy làm đẹp Medicube.<br>2. Công bố chính thức **Blue Ocean (BLO)** là Nhà Phân Phối Chính Thức tại VN, khơi lại niềm tin và kết nối cộng đồng **Beauty Creators / Derma Squad** (ví dụ brief gợi ý: Lucie – Tuấn Dương, Dr. Bích Na, Dr. Khổng Hạnh Nguyên...) cùng đối tác bán lẻ Hasaki. |
| **Mốc tiến độ Brief** | Briefing: 27/11 · 1st Proposal: 09/12 *(3D Layout, Activities/Flow, Location Check, Quotation)* · Internal Discussion: 16/12 · Confirmation: muộn nhất 23/12 · Deposit & Paperwork: 25/12 · Execution: 28/12. |

---

## 3. Link Google Slides, Drive & Bản Đồ 34 Slide Hiện Tại

### 3.1. Đường dẫn trực tiếp
* **Deck Proposal chính (đang làm việc — 34 slide):**
  - URL: `https://docs.google.com/presentation/d/1HN1OJRNPOMiSDBI-D_NaIVQmOaFL7X1c9nawECij0DA/edit`
  - Presentation ID: `1HN1OJRNPOMiSDBI-D_NaIVQmOaFL7X1c9nawECij0DA`
* **Bản Backup tự động (tạo trước đợt humanize ngày 07/12):**
  - URL: `https://docs.google.com/presentation/d/1hFxo_sHGIYsTltmivTsZCN2z2GLmnXumal2UzuNYxwo/edit`
  - Presentation ID: `1hFxo_sHGIYsTltmivTsZCN2z2GLmnXumal2UzuNYxwo`
* **Công cụ thao tác:** Dùng CLI `gslides` (`gslides readonly read-all`, `gslides mutate batch`, `gslides mutate replace-image`, `gslides readonly export-thumbnail`).

### 3.2. Hệ thống thiết kế gốc của Deck (Design System Tokens)
* **Kích thước canvas:** `960 pt × 540 pt` (16:9 widescreen, `1 pt = 12,700 EMU`).
* **Font chữ:**
  - Tiêu đề / Display Serif: **`Fraunces`** (Bold / Bold Italic)
  - Nội dung / UI Sans: **`Inter`** (Regular / Bold)
* **Bảng màu chuẩn:**
  - Medicube Crimson: `#C30E2E` (thanh top bar `h=4.3pt`, vạch breadcrumb, số liệu nhấn, header bảng)
  - Hero Pastel Pink: `#FC9CB2` (nền Slide 18 `p9` và điểm nhấn trên nền tối)
  - Soft Blush Card: `#FDE7EA` · Very Soft Blush: `#FFF5F7` · Hairline Divider: `#F0CBD2`
  - Espresso Dark Ink: `#231815` (chữ tiêu đề, khối nền tối Press / An ninh thiết bị)
  - Muted Warm Gray: `#6B4E53` (chữ phụ, breadcrumb) · Pure White: `#FFFFFF`
* **Logo góc trên phải (`medicube_logo_dark.png`):** `x=806.4, y=12.9, w=113.8, h=22.1` (có file PNG trong suốt sẵn trong `assets/logos/medicube_logo_dark.png`).

### 3.3. Cấu trúc toàn bộ 34 Slide (khớp `docs/deck_slide_ids.json`)

| Slide # | Object ID | Nhóm / Nội dung | Trạng thái & Lưu ý |
| :---: | :--- | :--- | :--- |
| **1** | `p1` | Cover (`Glow Your Way.`) | Slide gốc — giữ nguyên |
| **2–13** | `hae5e183f97d339f_12_0`..`_88` | **12 slide 3D Gallery sạch (8m×15m):** Top View (Public/Press), Overview VHM, Check-In, **PTB 1**, **PTB 2 Mặt Trong**, **PTB 2 Mặt Ngoài**, PE Tổng thể & PDRN Pink, PE 4 Line, Game Hủ Kem Ø 1.80m, Hasaki & AV, Stage Livestream 5.0m, Mặt Sau Kho | Anh đã kéo lên đầu deck để sếp xem hình trước. **3 ảnh Hero trên Slide 5, 6, 7 đã thay bằng ảnh Cycles Rich-Color**; 31 ảnh còn lại đang là EEVEE (tạm dừng render theo lời anh). |
| **14** | `p2` | Agenda (`01 Insight` → `05 Hành trình và lịch`) | Slide gốc — giữ nguyên |
| **15** | `SLIDES_API1282782214_0` | Divider `01 THE INSIGHT` | Nhân bản chuẩn từ `p8` |
| **16** | `slide_1796644343008303000_44` | `01 THE INSIGHT` — Bố cục 2 cột số lớn `81% · #1 · 200+` + 3 đoạn phân tích | Đã humanize + có Speaker Notes |
| **17** | `p8` | Divider `02 THE CONCEPT` | Slide gốc — giữ nguyên |
| **18** | `p9` | `02 CONCEPT · BIG IDEA & TAGLINE` (`Glow Your Way.` + Option 1 chính) | Nâng cấp tại chỗ + Speaker Notes |
| **19** | `slide_1796644343008362000_65` | `02 CONCEPT / PHƯƠNG ÁN TAGLINE` (3 hàng ngang EN + VN) | Đã cập nhật 3 option mới (**VN Option 2 để trống** theo yêu cầu anh) + Speaker Notes |
| **20–27** | `p11`, `h68255067ecd46269_1_4`, `p21`, `h68255067ecd46269_1_0`, `s_area`, `s_ptb2`, `s_ptb1`, `s_cap2` | Các slide nháp Design / Activation cũ (*Cube Portal Tunnel, Capsule Box, Chữ L*) | **Đang giữ nguyên chưa xóa** để anh tự quyết định giữ/ẩn hoặc xóa sau |
| **28** | `slide_1796644343008427000_88` | `04 THE ACTIVATION / GAME HỦ KEM 1,8M` (ảnh 3D lớn trái + luật chơi 15s, bảng 3 mức bóng, Upsell Hasaki phải) | Đã humanize + Speaker Notes |
| **29** | `p23` | `05 HÀNH TRÌNH TRẢI NGHIỆM` (5 bước có **5 ảnh 3D thật** + 2 thanh lộ trình Press/Public) | Nâng cấp tại chỗ + Speaker Notes |
| **30** | `slide_1796644343008498000_117` | `05 KỊCH BẢN NGÀY PRESS (THỨ 6)` (`14:30 - 16:30 Friends of BLO` + bảng `18:00 - 20:50`) | Đã humanize + Speaker Notes |
| **31** | `slide_1796644343008576000_146` | `05 HAI NGÀY PUBLIC (THỨ 7 & CHỦ NHẬT)` (3 cột thời gian Early Bird / Cả ngày / Livestream & Minigame) | Đã humanize + Speaker Notes |
| **32** | `slide_1796644343008644000_168` | `05 VẬN HÀNH VIP & AN NINH THIẾT BỊ` (2 cột hồng/nâu: Luồng KOL 3 bước & Khóa 3 lớp máy AGE-R) | Đã humanize + Speaker Notes |
| **33** | `slide_1796644343008703000_193` | `05 PHÂN BỔ NHÂN SỰ THEO KHU VỰC` (Bảng 6 khu vực, tổng chuẩn **19 người ngày Press · 19 người/ca ngày Public**) | Đã humanize + Speaker Notes |
| **34** | `p25` | Closing `THANK YOU` | Slide gốc — giữ nguyên |

---

## 4. Trạng Thái Concept, Tagline & Gu Biên Tập Của Anh (Rất Quan Trọng)

### 4.1. Bộ Concept & 3 Option Tagline đã cập nhật lên Slide 18 & 19
* **Umbrella (từ brief):** `The Future of Personalized Skincare`
* **Event Title / Big Idea:** **`Glow Your Way.`** *(gọn 3 chữ, dễ đọc trên booth & mở đầu clip KOL)*
* **3 Phương án Tagline (đều giữ cấu trúc 2 vế đối xứng tiếng Anh):**
  1. **Option 01 (Đang đặt làm chính trên Slide 18):**
     - EN: **`True to your skin. True to your glow.`**
     - VN: **`Đúng điệu làn da, tỏa rạng chất riêng.`**
  2. **Option 02 (Trải nghiệm Pop-up):**
     - EN: **`Meet your skin. Find your glow.`**
     - VN: **Đang để trống** trên Slide 19 *(anh thích cụm đầu **`Lắng nghe làn da,`**, chưa ưng vế 2 các bản đã gợi ý, để trống chờ điền sau)*.
  3. **Option 03 (Khí chất & Phong cách):**
     - EN: **`Hear your skin. Wear your glow.`**
     - VN: **`Chăm da chuẩn ý, khí chất rạng ngời.`**

### 4.2. Luật & Gu Copywriting / Slide bắt buộc tuân thủ
* **Gu Tagline của anh:**
  - Tiếng Anh bắt buộc **2 vế đối xứng**, đúng ngôn ngữ **Beauty Event** — **CẤM** các từ công nghệ/AI như *decode, unlock, backed by science, tailored, ecosystem* trong tagline.
  - Tiếng Việt chuộng nhịp **4 - 4** chuẩn từ beauty có thật, thanh lịch và có lực (kiểu `Đúng điệu làn da, tỏa rạng chất riêng` hoặc `Chăm da chuẩn ý, khí chất rạng ngời`): **KHÔNG** dùng cụm phổ thông nhạt (*đẹp theo cách bạn, cách đẹp riêng*), **KHÔNG** tự bịa từ ghép lạ tai (*sắc rạng, ánh riêng, khơi nét rạng*), **KHÔNG** dịch sát từng chữ (*nghe / diện / khoác*).
* **Luật trình bày slide (đã áp dụng từ 4 skill humanizer):**
  - Không lặp cùng một bố cục quá 2 slide liền; bỏ pill đỏ góc phải thừa và bỏ các nhãn lộ khung tư duy AI (`Consumer Truth`, `Brand Truth`, `Relaunch Imperative`).
  - Giữ cỡ chữ body tối thiểu `10 - 12pt`, mỗi slide 1 thông điệp rõ, tiêu đề là câu kết luận; dồn phần giải trình dài xuống **Speaker Notes** bằng giọng nói tự nhiên.
  - Khử sạch dấu bề mặt: **0 dấu gạch ngang dài (`—` / `–`)** (dùng `-` cho khoảng giờ/số), **0 dấu ngoặc kép cong (`“...”`)**, **0 mũi tên `→`**, **0 dấu chấm phẩy `;`**, hạn chế lặp từ AI (*hệ sinh thái, đậm chất, tâm điểm, sứ mệnh, bứt phá, gói trọn*).
  - Với slide trưng bày 3D Gallery (Slides 2–13): **mỗi hạng mục 1 slide riêng**, không gộp chung, **chỉ ghi tên khu vực ở đầu slide**, không nhồi chú thích dài.

---

## 5. Luật Thiết Kế 3D, Tọa Độ 8m × 15m & Quy Trình Render

### 5.1. Hệ tọa độ Mặt bằng 8m × 15m (`X ∈ [-7.5, +7.5]`, `Y ∈ [-4.0, +4.0]`, sàn `Z = 0.10m`)
Mặt bằng bố trí 1 chiều từ Tây sang Đông (giảm giao cắt và giữ sạch tầm nhìn trước Stage):
1. **Quầy Check-In (`MC_02_CheckIn`):** Cổng Tây `X = -6.75`.
2. **Photobooth 1 (`MC_03_PTB1_PhotoZone`):** Tây-Nam `X = -5.10`.
   - **Rule cứng của anh:** Cụm logo `medicube+` phải là **die-cut hộp đèn độc lập, KHÔNG có bảng nền phía sau**. Mặt chữ màu đỏ crimson mờ-satin (`MC_DieCut_FaceLit`, `Coat=0`) có viền hông đỏ đậm và **hào quang hắt sáng trắng phía sau (`MC_DieCut_HaloLit`)** để logo KHÔNG bị bệt/chìm vào nền khi lên màu rich-color.
3. **Product Experience 5 Line (`MC_05_Product_Experience_5Lines`):** Dọc biên Bắc `X ∈ [-6.85, -4.25]`.
   - **Rule cứng của anh:** Bàn cong ốp nan dọc tinh tế (không thô), **cụm PDRN Pink đặt ở trung tâm phải là highlight nổi bật nhất** (*PDRN Pink Peptide Serum 30ml* + *PDRN Pink Collagen Capsule Cream 55g*, nền vòm hồng + 2 vòng hoạt chất `10,000 PPM SALMON PDRN` & `5-PEPTIDE COMPLEX`).
   - 4 line vệ tinh 2 bên theo bảng màu riêng: **Whitening** (*Deep Vita C*, vàng nhạt), **Pore Care** (*Zero Pore*, xanh mint), **Anti-Aging** (*Triple Collagen × AGE-R Booster Pro*, tím pastel), **Hydrating** (*Hyaluronic Lab*, xanh dương nhạt).
4. **Game Hủ Kem Khổng Lồ Ø 1.80m (`MC_06_Game_PDRN_1m8`):** Trung tâm quảng trường `X = -1.65, Y = +0.20` *(đã xích lên gần Stage hơn theo yêu cầu anh, vẫn cách 50 ghế VIP ngày Press một khoảng thoáng 0.98m)*.
5. **Photobooth 2 Mặt (`MC_04_PTB2_UnifiedTwoSided`):** Biên Nam `X = +0.75` *(đã dời lên gần Stage để phía trước không bị vướng Hủ Kem Game khi nhìn Top View)*.
   - **Rule cứng của anh:** **Mặt trong** là gương tạo hình chai Serum PDRN phát sáng; **Mặt ngoài** hướng ra hành lang mall **chỉ đặt ĐÚNG 1 logo** (không đặt 2 logo).
6. **Quầy Hasaki & Bàn AV (`MC_07_Hasaki_AV`):** Quầy Hasaki tại `X = -0.35` (biên Bắc), Bàn AV tại `X = +2.65` (sát cánh gà Bắc gần Stage).
7. **Stage Livestream 5.0m + Quảng Trường 50 Ghế VIP (`MC_08_Stage_Livestream_6x2m`):** Đầu Đông `X ∈ [+4.45, +6.45]`.
   - **Layout Press Day:** 5 hàng = **50 ghế banquet VIP** (`11 + 11 + 11 + 9 + 8`), lối đi giữa `0.70m`, hoàn toàn không đụng PTB 2 hay Hủ Kem.
   - **Layout Public Day:** Dọn toàn bộ ghế thành quảng trường mở (sàn có logo `medicube+` đỏ lớn chính giữa tại `X = +1.85, Y = +0.20`).
8. **Kho 5.0m (`MC_09_KHO_Storage`):** Sau lưng Stage `X ∈ [+6.45, +7.30]`, mặt sau bọc Hiflex brand visual kín.

### 5.2. Quy tắc Render Rich-Color Cycles & Prompt Relight Gemini
* **Cycles Rich-Color (đã demo thành công cho 3 góc PTB1, PTB2 Mặt Trong, PTB2 Mặt Ngoài):**
  - Chạy **Blender Cycles (Apple Metal GPU)** với `AgX - Punchy`, bỏ sương xanh xám lạnh của mall, bật phản chiếu gương thật trên PTB2.
  - **Fix chống lóa logo PTB1:** Bắt buộc tắt `visible_glossy = False` trên các đèn area softbox chiếu chính diện và đặt `Coat Weight = 0` trên mặt chữ acrylic đỏ để tránh phản xạ trắng làm logo bị bạc/hồng nhạt.
* **Strict Rule khi dùng Gemini Relight (`docs/gemini_relight_prompts.md`):**
  - **Chỉ nâng màu sắc, độ tương phản vật liệu và ánh sáng đèn LED/halo từ ảnh 3D gốc.**
  - **TUYỆT ĐỐI KHÔNG** chế thêm vật thể, không đổi hình dáng booth, không đẻ thêm artwork/chữ mới.

---

## 6. Activation, Hành Trình 5 Điểm Chạm & Vận Hành

* **Hành trình 5 bước khép kín (Tây → Bắc → Nam → Trung tâm → Hasaki, không quay ngược đầu):**
  1. **Nhận thẻ (Quầy Check-in):** Nhận Journey Card, chọn 1 trong 5 nhu cầu da.
  2. **Thử 5 dòng da (Product Experience):** Test dòng hợp da, thử Hero PDRN Pink và máy AGE-R.
  3. **Chụp ảnh (PTB1 & PTB2 Gương Serum):** Chụp hình đăng Story/TikTok kèm hashtag sự kiện.
  4. **Chơi hủ kem (Game Hủ Kem Ø 1.80m):** Đủ 3 dấu mở 1 lượt xúc bóng viên nang hồng trong 15 giây (30–45s/lượt, 60–80 khách/giờ, 100% có quà: **Đỏ đậm 5%** Fullsize/Travel/Voucher lớn · **Hồng đậm 35%** Sachet PDRN + Zero Pore + Voucher · **Hồng phấn 60%** Gương/Sticker/Cài tóc + Voucher). **Upsell:** Mua *Glow Up Combo* tại Hasaki được tặng thêm **+1 lượt xúc bóng VIP** (chỉ tính 2 giải lớn).
  5. **Đổi quà & mua (Quầy Hasaki):** Đổi quà game, mua *Glow Up Combo / Zero Pore Pad 2.0* ưu đãi sự kiện + GWP Pre-Tết.
* **Kịch bản Press Day (Thứ 6 · 50 ghế VIP):**
  - `14:30 - 16:30`: Phiên riêng **Friends of Blue Ocean** (2 tiếng) cho Hasaki, top sellers, VIP BLO. (`16:30 - 18:00`: thay tester & xếp 50 ghế).
  - `18:00 - 19:00`: Check-in VIP/KOL, PR Runner dẫn quay đủ 4 góc.
  - `19:00 - 19:10`: MC khai mạc & đại diện Medicube / BLO phát biểu (Anh - Việt).
  - `19:10 - 19:30`: **Unveil Moments** công bố BLO Nhà Phân Phối Chính Thức & ra mắt Glow Up Combo.
  - `19:30 - 20:00`: Bác sĩ da liễu + KOL demo sản phẩm & máy AGE-R, livestream tại Stage 5m.
  - `20:00 - 20:30`: Minigame sân khấu.
  - `20:30 - 20:40`: Tặng hoa & Group Photo.
  - `20:40 - 20:50`: Trả thẻ & nhận Door Gift phân sẵn tại cổng Tây *(đã chỉnh lại lỗi typo 11:40 trong brief gốc)*.
* **Kịch bản Public Days (Thứ 7 & Chủ Nhật · 10:00 - 21:30 · Sảnh mở):**
  - `10:00 - 12:00`: **Early Bird** 50–100 suất/ngày kéo traffic mở cửa mall.
  - `10:00 - 21:30`: Hành trình 5 bước & bán hàng tại Hasaki.
  - `14:00 - 16:00` & `18:30 - 20:30`: **Livestream TikTok/Shopee** trên Stage 5m & Flash Minigame 15 phút hút khách từ 2 tầng mall.
* **An ninh thiết bị AGE-R Booster Pro (3 lớp):** (1) Dây cáp thu rút *Retractable Security Tether* (80–100cm) bắt âm dưới bàn acrylic; (2) Đế cảm biến báo động *Anti-theft Alarm Stand*; (3) BA trực 1:1 lau cồn sau mỗi lượt, cuối ngày đếm theo seri khóa tủ sắt trong Kho 5m bàn giao bảo vệ đêm.
* **Phân bổ nhân sự (HR) — 19 người/ca (đã đối chiếu khớp tổng):**
  - **Ngày Press (19 người):** Check-in/out 4 (2 lễ tân + 2 PR Runner) · PE 4 BA · Game 1 PB/PG · PTB 2 (1 hỗ trợ + 1 media) · Hasaki 2 · Stage/AV/Kho/BV 6 (1 quản lý, 1 AV, 2 kho, 2 bảo vệ).
  - **Ngày Public (19 người/ca):** Check-in/out 2 PG · PE 4 BA · Game 2 PB/PG · PTB 2 PG · Hasaki 4 (3 Hasaki + 1 PG quà) · Stage/AV/Kho/BV 5 (1 quản lý, 1 AV, 1 kho, 2 bảo vệ).

---

## 7. Bản Đồ File Local (Trên Máy Mac) & File Trong Repo Này

### 7.1. File nặng chỉ nằm trên máy Local (không push lên GitHub do dung lượng lớn / bảo mật brief)
* **Client Brief PDF gốc (17 MB — Confidential):** `/Users/elyx/Downloads/BlueOcean_Medicube Proposal_2026_Brief Agency 0212.pdf`
* **3D Master `.blend` 8m×15m (55 MB):** `/Users/elyx/Downloads/Medicube/01_WF/VHM_Medicube_Final_8x15m.blend`
* **3D Rich-Color Cycles `.blend` 8m×15m (55 MB):** `/Users/elyx/Downloads/Medicube/01_WF/VHM_Medicube_Final_8x15m_RichLook.blend`
* **Toàn bộ Textures 3D FA:** `/Users/elyx/Downloads/Medicube/04_FA/3D_Textures/`
* **Ảnh Render full-res PNG:** `/Users/elyx/Downloads/Medicube/02_Render/Option_8x15m_FullBooths_EEVEE/` và `/Users/elyx/Downloads/Medicube/02_Render/Cycles_RichColor_Demo_Photobooths/`

### 7.2. Cấu trúc các file đã đóng gói sẵn trong Repo này
```text
├── info.md                                 # File ngữ cảnh tổng hợp cho Agent (file này)
├── README.md                               # Mục lục nhanh của repo
├── docs/
│   ├── blueprint_concept_activation.md     # Toàn văn đề xuất Concept, Activation, Operation Flow
│   ├── deck_snapshot_text.md               # Toàn bộ chữ mới nhất của 34 slide trên Google Slides
│   ├── deck_slide_ids.json                 # Map chính xác số thứ tự + objectId của cả 34 slide
│   ├── humanized_slide_ids.json            # Map objectId các slide nội dung mới dựng
│   ├── gemini_relight_prompts.md           # Bộ prompt Relight giữ cứng hình khối & artwork 3D
│   └── ai_humanizer_slide_skills_list.md   # Danh sách repo skill humanizer & slide
├── scripts/
│   ├── blender/                            # Script dựng layout 8x15m, texture PE v5, Cycles RichLook, fix logo PTB1
│   └── gslides/                            # Script dựng gallery sạch, rebuild slide humanized, batch update tagline
├── assets/logos/                           # Logo medicube+ dark PNG, mask logo, logo Hasaki
├── renders/
│   ├── rich_color_demo/                    # 3 ảnh demo Cycles Rich-Color (PTB1, PTB2 Mặt Trong, PTB2 Mặt Ngoài)
│   └── 8x15m_booths/                       # 34 góc chụp sạch toàn bộ khu vực 8m×15m
└── slides_preview/                         # 10 ảnh thumbnail xác thực trực quan các slide nội dung mới nhất
```

---

## 8. Lỗi Môi Trường & Kinh Nghiệm Kỹ Thuật Đã Biết (Tránh Mất Thời Gian)

1. **`gemini-api` CLI lỗi TLS (`x509: certificate is not trusted`):** Đồng hồ cục bộ máy Mac đang ở `2026-12-07` vượt quá hạn chứng chỉ trực tuyến của Google endpoint — không bypass TLS hay đổi giờ máy; dùng Cycles Metal GPU trong Blender hoặc anh tự chạy prompt trong `docs/gemini_relight_prompts.md` trên Gemini Web.
2. **Blender MCP (`localhost:9876`) không kết nối:** Chạy Blender trực tiếp qua CLI headless (`blender -b <file.blend> -P <script.py>`) ổn định và nhanh hơn.
3. **Lỗi `gslides mutate batch` `resize-element` & `move-element`:**
   - Gọi `resize-element` với `x/y/width/height` dễ làm lệch transform của shape hoặc báo lỗi 400 với Table. Khi cần đổi kích thước/vị trí khung mới, nên `delete-element` và `add-textbox`/`add-shape` lại tại tọa độ chính xác.
   - `gslides readonly list-elements` nhận **0-based slide index**, còn `--slide` trên `export-thumbnail` / `get-page` / `reorder-slide` nhận **slide objectId**.
   - Upload nhiều ảnh liên tiếp hay dính `Error 403: Quota exceeded / rateLimitExceeded` từ Drive API — luôn nén ảnh JPEG ~92% và thêm delay `1–1.5s` kèm retry backoff.

---

## 9. Việc Đã Xong & Backlog Còn Lại Cho Bước Tiếp Theo

### Đã hoàn tất
- Chốt thiết kế 3D flagship **8m × 15m** đủ 7 khu vực + 50 ghế VIP Press Day (`VHM_Medicube_Final_8x15m.blend`).
- Xây dựng chuẩn ánh sáng **Cycles Rich-Color (`VHM_Medicube_Final_8x15m_RichLook.blend`)**, xử lý triệt để lỗi logo PTB1 bị chìm và thay 3 ảnh Hero lên Slide 5, 6, 7.
- Hoàn thiện và **humanize** toàn bộ phần nội dung từ Insight, Concept, 3 Option Tagline (đã bỏ từ công nghệ, chốt Option 1 & Option 3), Game Hủ Kem Ø 1.80m, Hành trình 5 điểm chạm (thay đủ 5 ảnh 3D thật), Press Day, Public Days, Vận hành KOL & An ninh máy AGE-R, Bảng HR 19 người/ca kèm Speaker Notes tự nhiên trên Google Slides.

### Backlog chờ anh quyết định / làm tiếp
1. **Điền câu tiếng Việt cho Option 02 Tagline** trên Slide 19 *(hiện đang để trống ngay dưới `Meet your skin. Find your glow.`)*.
2. **Dọn các slide nháp cũ (Slide 20–27):** Quyết định giữ, ẩn (`skip-slide`) hay xóa các slide cũ (*Cube Portal Tunnel, Capsule Box, Chữ L*) sau khi sếp duyệt.
3. **Render nâng cấp Rich-Color cho 31 ảnh EEVEE còn lại** trên Slides 2–13 *(đang tạm dừng theo lời anh: "tạm thời mặt hình ảnh vậy đi")* rồi xuất file `.blend` / PDF gửi duyệt chính thức.
4. **Hạng mục còn thiếu theo checklist 1st Proposal (Brief trang 45):** Nếu anh cần, bổ sung thêm slide **Location Check (Vạn Hạnh Mall)** và **Detail Quotation (Dự toán trong trần 30,000 USD)**.
