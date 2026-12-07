# Danh sách Repo: AI Writing Humanizer & Presentation/Slide Skills

> **Hướng dẫn dành cho AI Agent:**
> File này tổng hợp 2 nhóm repo/skill: (1) Viết nội dung tự nhiên giống con người và (2) Dựng & khử "mùi AI" cho slide thuyết trình.
> Khi cài đặt, hãy kiểm tra file `README.md` của từng repo trước để xác nhận câu lệnh cài đặt mới nhất, biến môi trường (nếu có) và vị trí thư mục skill phù hợp với môi trường hiện tại (Claude Code, Cursor, Codex, Antigravity, v.v.).

---

## Phần 1: Skill & Công cụ giúp AI viết giống con người hơn

### 1.1. Agent Skills (Ưu tiên cài cho Claude Code / Cursor / Codex)

| Repo | URL | Ngôn ngữ | Mô tả & Điểm nổi bật | Gợi ý cài đặt |
| :--- | :--- | :--- | :--- | :--- |
| `anhnx000/viet-nhu-nguoi` | https://github.com/anhnx000/viet-nhu-nguoi | Tiếng Việt | Bỏ câu sáo, lời chatbot; giữ nguyên số liệu/tên/ngày tháng; xử lý đúng vai vế xưng hô. Hỗ trợ lưu quy tắc xưng hô vào memory/`CLAUDE.md`, kèm bộ benchmark tiếng Việt. | Clone repo hoặc cài theo hướng dẫn trong `README.md` |
| `cuongducle/viet-humanize` | https://github.com/cuongducle/viet-humanize | Tiếng Việt | Mô phỏng `blader/humanizer` cho tiếng Việt, xét theo ngữ cảnh (không dùng danh sách từ cấm cứng nhắc). Kèm script `vi_scan.py` (Python 3 thuần) để rà bài dài và đối chiếu số liệu. | Clone repo / copy skill + script `vi_scan.py` theo `README.md` |
| `blader/humanizer` | https://github.com/blader/humanizer | Tiếng Anh | Tổng hợp từ *Wikipedia: Signs of AI writing* (35 mẫu dấu hiệu viết bằng AI). Hỗ trợ học theo văn phong mẫu. | `npx skills add blader/humanizer` |

### 1.2. Pipeline & Tự động hóa (n8n, Docker, API)

| Repo | URL | Mô tả & Điểm nổi bật | Yêu cầu / Triển khai |
| :--- | :--- | :--- | :--- |
| `lynote-ai/humanize-text` | https://github.com/lynote-ai/humanize-text | Kết hợp viết lại bằng LLM (high-temperature rewrite) và dịch đa công cụ để phá vỡ mẫu câu thống kê đặc trưng của AI; có step-by-step traces. *(Lưu ý: cần rà lại thuật ngữ chuyên ngành sau khi chạy).* | Python CLI, workflow n8n, hoặc Docker. Hỗ trợ BYOK (DeepSeek, OpenRouter, LiteLLM, OpenAI-compatible endpoints). |

### 1.3. Chạy Offline / Local (Bảo mật, không tốn phí API)

| Repo / Công cụ | URL | Mô tả & Điểm nổi bật | Yêu cầu / Triển khai |
| :--- | :--- | :--- | :--- |
| `DadaNanjesha/AI-Text-Humanizer-App` | https://github.com/DadaNanjesha/AI-Text-Humanizer-App | Xử lý theo luật (rule-based) để làm mượt câu chữ, thêm từ nối và thay từ đồng nghĩa (thiên về tiếng Anh học thuật/trang trọng). | Python (`spaCy`, `NLTK`) + Streamlit web UI. |
| `Firdavs-coder/ai_humanizer` | https://github.com/Firdavs-coder/ai_humanizer | Chạy LLM hoàn toàn cục bộ, không gửi dữ liệu ra ngoài. | Ollama (`phi3`). |
| `llmstrip` | *(Tìm trên GitHub / Crates.io)* | 34 quy tắc xóa mẫu câu AI theo kiểu deterministic (không cần mạng, không cần model), gọn nhẹ để gắn vào CI hook. | Rust / Cargo. |

---

## Phần 2: Skill & Công cụ làm Slide giống người / chuyên nghiệp

### 2.1. Khử "mùi AI" cho dàn ý & file `.pptx` có sẵn

| Repo | URL | Vai trò chính | Mô tả & Điểm nổi bật | Gợi ý cài đặt |
| :--- | :--- | :--- | :--- | :--- |
| `dmmdea/humanize-presentations` | https://github.com/dmmdea/humanize-presentations | Sửa file `.pptx` có sẵn | Quét và loại bỏ dấu hiệu AI: cảnh báo slide >80–120 từ, xóa tiêu đề/nhãn lặp, phát hiện template rập khuôn. Tách biệt văn phong chữ trên slide (cô đọng) và *speaker notes* (văn nói tự nhiên). | `npx skills add dmmdea/humanize-presentations` |
| `LearnPrompt/humanize-ppt` | https://github.com/LearnPrompt/humanize-ppt | Lên dàn ý & điều phối | Hoạt động như "đạo diễn dàn ý" (dựa trên cấu trúc AST) để chia nhịp slide hợp lý rồi đẩy sang các skill render (`ppt-master`, `frontend-slides`). | `npx skills add LearnPrompt/humanize-ppt -g` |
| `Marvisatron/ppt-master-humanizer` | https://github.com/Marvisatron/ppt-master-humanizer | Biên tập câu chữ & script | Chuyển văn bản cứng nhắc thành câu ngắn theo nhịp thở khi thuyết trình; tự động tô đậm & nhấn màu 1–3 từ khóa chính mà không làm hỏng font/layout gốc của `.pptx`. | Clone repo hoặc cài theo hướng dẫn trong `README.md` |

### 2.2. Dựng PowerPoint (`.pptx`) chuyên nghiệp, chỉnh sửa được từng object

| Repo | URL | Mô tả & Điểm nổi bật | Gợi ý cài đặt |
| :--- | :--- | :--- | :--- |
| `hugohe3/ppt-master` | https://github.com/hugohe3/ppt-master | Xuất file `.pptx` native (DrawingML) — sửa trực tiếp mọi chữ, hình khối, biểu đồ, icon trong PowerPoint. Hỗ trợ import template `.pptx` của brand (tự trích xuất màu, font, logo, nền) + hơn 50 mẫu biểu đồ/sơ đồ. | Clone repo hoặc cài theo `README.md` |
| `luonghaianh1208/2anh-studio` | https://github.com/luonghaianh1208/2anh-studio | Bản Việt hóa và mở rộng từ `ppt-master`, tối ưu tiếng Việt. AI hỏi ngược thông tin còn thiếu trước khi dựng, không tự bịa số liệu, có bộ tự kiểm tra hiệu ứng. | Dùng trực tiếp trong Claude Code, Cursor hoặc Antigravity theo `README.md` |

### 2.3. Dựng Slide HTML/Web hiện đại

| Repo | URL | Mô tả & Điểm nổi bật | Gợi ý cài đặt |
| :--- | :--- | :--- | :--- |
| `zarazhangrui/frontend-slides` | https://github.com/zarazhangrui/frontend-slides | Dựng slide web trong **1 file HTML duy nhất** (16:9, xuất PDF 1920×1080 qua Playwright hoặc deploy Vercel). Tự dựng **3 bản preview phong cách** để chọn trước. Hỗ trợ convert từ `.pptx` cũ sang slide web. | Clone repo hoặc cài theo `README.md` |

---

## Phần 3: Lệnh cài nhanh (Skills CLI) & Checklist cho AI Agent

### Lệnh `npx skills` có sẵn
```bash
# 1. Humanizer tiếng Anh
npx skills add blader/humanizer

# 2. Khử mùi AI cho file .pptx
npx skills add dmmdea/humanize-presentations

# 3. Lên dàn ý & điều phối nhịp slide
npx skills add LearnPrompt/humanize-ppt -g
```

### Danh sách URL cần fetch `README.md` và cài thủ công
```text
https://github.com/anhnx000/viet-nhu-nguoi
https://github.com/cuongducle/viet-humanize
https://github.com/lynote-ai/humanize-text
https://github.com/DadaNanjesha/AI-Text-Humanizer-App
https://github.com/Firdavs-coder/ai_humanizer
https://github.com/Marvisatron/ppt-master-humanizer
https://github.com/hugohe3/ppt-master
https://github.com/luonghaianh1208/2anh-studio
https://github.com/zarazhangrui/frontend-slides
```

---

## Phần 4: Gợi ý combo sử dụng sau khi cài

* **Viết nội dung tiếng Việt:** `anhnx000/viet-nhu-nguoi` hoặc `cuongducle/viet-humanize`
* **Viết nội dung tiếng Anh:** `blader/humanizer`
* **Xử lý bài viết hàng loạt (n8n/Docker):** `lynote-ai/humanize-text`
* **Làm PowerPoint gửi khách/team sửa tiếp:**
  `LearnPrompt/humanize-ppt` (lên khung) → `hugohe3/ppt-master` hoặc `luonghaianh1208/2anh-studio` (dựng deck) → `dmmdea/humanize-presentations` (rà lỗi & khử mùi AI)
* **Làm Pitch deck / giới thiệu sản phẩm gửi link web:** `zarazhangrui/frontend-slides`