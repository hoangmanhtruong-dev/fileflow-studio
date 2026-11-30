# Hồ sơ Partner Center tổng hợp — FileFlow Studio v3.3.0.0

> **Dùng nhanh (bản HTML có nút Copy từng ô):** mở `docs/store-submission/index.html` bằng trình duyệt.  
> **File này** gom toàn bộ thông tin nộp **Submission 5** cho **FileFlow Studio (`3.3.0.0`)** theo đúng thứ tự các mục bên trái Partner Center.

---

## 0. Thông tin gói & Checklist trước khi bấm Submit

| Hạng mục | Giá trị |
| :--- | :--- |
| **Tên hiển thị Store** | `FileFlow Studio` *(đã reserve trên Partner Center; giữ nguyên tên cũ `BFR - Batch File Renamer`, không xóa)* |
| **Identity Name** | `MTDStudio.BFR-BatchFileRenamer` *(không đổi để người dùng cũ nhận bản cập nhật)* |
| **Publisher** | `CN=F6CFEAEE-C755-4C7E-BDC5-FD89DA169656` |
| **Package Version** | `3.3.0.0` (`x64`) |
| **Capabilities** | Chỉ `runFullTrust` (như các bản trước) |
| **Gói MSIX tải lên** | `artifacts/BatchFileRenamer-3.3.0.msix` (`90,28 MB`) |
| **SHA-256 MSIX** | `3FDECCE3C70FB7CD29419EFB1C8E8494C86119064E3608C2DBA3360AEFC56A75` |
| **Gói Portable (GitHub Release)** | `artifacts/BatchFileRenamer-3.3.0-portable-win-x64.zip` (`88,66 MB`) |
| **Cert cài test nội bộ** | `artifacts/FileFlowStudio-3.3.0-Test.cer` (Thumbprint `04FEF8BFE287910D06712269E6DA57CB1038D40D`) — *không upload lên Store* |

### Checklist trước khi bấm **Submit to the Store**
- [x] Đã nâng đồng bộ version lên `3.3.0` (`3.3.0.0`), `VersionConsistencyTests` đạt `4/4`.
- [x] Đã bổ sung đầy đủ giấy phép bên thứ ba vào `docs/THIRD_PARTY_NOTICES.md`.
- [x] Đã chạy **Soak 20 phút** (PASS: 50 mẫu, 235 thao tác, 9 vòng Áp dụng/Hoàn tác toàn vẹn, UIA p50 `0 ms`, p95 `1 ms`).
- [ ] **Đẩy `docs/privacy.html` mới (ngày 26/11/2026)** lên `https://hoangmanhtruong-dev.github.io/fileflow-studio/privacy.html` và kiểm tra bằng tab ẩn danh.
- [ ] **Xoá hết 2 gói `BatchFileRenamer-3.2.0.msix` cũ** trong tab `Packages` của Submission 5 rồi upload `artifacts/BatchFileRenamer-3.3.0.msix`.
- [ ] *(Khuyên làm)* Cài thử MSIX + chạy Windows App Certification Kit (WACK) trên máy.

---

## 1. Pricing and availability & Age ratings
- **Giữ nguyên**, không thay đổi.

---

## 2. Properties

| Ô nhập | Nội dung |
| :--- | :--- |
| **Privacy policy URL** | `https://hoangmanhtruong-dev.github.io/fileflow-studio/privacy.html` |
| **Website (tuỳ chọn)** | `https://github.com/hoangmanhtruong-dev/fileflow-studio` *(hoặc repo public `fileflow-studio` mới)* |
| **Support contact info** | `https://github.com/hoangmanhtruong-dev/fileflow-studio/issues` *(hoặc email hỗ trợ)* |

---

## 3. Packages
1. Trong **Submission 5 → Packages**, bấm **Delete** xoá toàn bộ các gói `BatchFileRenamer-3.2.0.msix` cũ đang báo lỗi trùng version.
2. Kéo tệp **`artifacts/BatchFileRenamer-3.3.0.msix`** vào, chờ trạng thái chuyển sang **Validated**.
3. Cảnh báo màu vàng `runFullTrust` là bình thường cho ứng dụng WPF Desktop Bridge (đã giải trình ở mục **Submission Options**).
4. Nên bật **Gradual package rollout (20%)** vì đây là bản cập nhật đổi toàn bộ giao diện.

---

## 4. Store listings — English (`en-US`)

### Product name
```text
FileFlow Studio
```

### Short description (158 / 200 ký tự)
```text
On-device Windows hub for PDF, Office docs, OCR, images, and batch renaming — powered by a Context-Aware 2-Ring Radial Menu. Zero cloud uploads, 1-click Undo.
```

### What's new in this version (1.042 / 1.500 ký tự)
```text
BFR - Batch File Renamer is now FileFlow Studio.

FileFlow Studio 3.3 has a completely new, macOS-style interface. Your files, presets, history and Pro license stay as they are.

NEW LOOK
- Sidebar with every tool, one unified toolbar and a collapsible options panel
- New Start page, tool grid, Rename, PDF, Docs & OCR and library pages
- OCR runs on-device using Windows OCR
- Separate Settings window and a Spotlight-style command palette (Ctrl+K)
- Light, dark and high-contrast themes with 8 accent colours
- Gentle animations, with a Reduce motion switch

OUTSIDE THE MAIN WINDOW
- Stacked notification banners with Undo; swipe right to dismiss
- Redrawn radial menu, floating button and mascot

FIXES
- Undo stays available even if the app is closed in the middle of renaming
- Opening many files while the app is starting no longer drops some of them
- Watch folders: adding the first rule no longer closes the app, and new files are no longer missed during startup
- Better screen reader labels in the PDF, Docs & OCR and Media pages
```

### Description (3.885 / 10.000 ký tự)
```text
FileFlow Studio (formerly BFR - Batch File Renamer) is a File & Document Hub: an all-in-one Windows suite with on-device file processing for PDF editing, Office document conversion & privacy cleaning (DOCX, XLSX, PPTX), offline OCR, image processing, archives, and high-speed batch renaming. Contracts, bank statements, and internal documents never leave your PC — 0 bytes uploaded, no file-size limits, and every action is journaled with 1-click Undo.

NEW LOOK IN 3.3
- A sidebar with every tool, one unified toolbar and a collapsible options panel; a separate Settings window and a Ctrl+K command palette.
- Light, dark and high-contrast themes with 8 accent colours, plus a Reduce motion switch.

CONTEXT-AWARE 2-RING RADIAL MENU
- Summon anywhere on Windows with a global hotkey or Middle-Mouse Hold (220ms, non-blocking) — never breaks middle-click tab closing or scrolling.
- Automatically detects selected files in File Explorer/Desktop, active documents in Word/Excel/PowerPoint (via safe snapshots), or local PDFs open in Edge/Chrome/Reader.
- 8 primary wedges + Outer Sub-Arc presets adapt dynamically to PDFs, Office docs, Images, Text/MD/CSV, or mixed file batches.
- One-click background execution with an actionable notification banner showing live progress, compression savings, [Open file], [Folder], [Undo], and [Continue with ▸] chaining.

PDF STUDIO — 100% OFFLINE PDF WORKBENCH
- Virtualized thumbnail grid (<= 64 MB RAM cap) smoothly handles 1,000+ page PDFs with drag-and-drop reordering across files, per-page rotate/delete/zoom, and visual Scissor Split (✂️) dividers.
- Merge PDFs and mixed files (PDF + Images + Markdown), split/extract/delete/rotate pages, compress PDFs (3 quality levels), and repair/flatten documents.
- Convert Images ↔ PDF (JPG, PNG, WEBP, TIFF, HEIC) and render Markdown / TXT / CSV → PDF with crisp Unicode/CJK typography.
- Security & Stamping (Pro): AES password protection & unlocking, metadata/XMP/unsafe-action sanitization, and customizable text/image watermarks & page numbers with live preview.

DOCS & OCR STUDIO — OFFLINE OFFICE & TEXT RECOGNITION
- Offline Multi-Language OCR (English, Vietnamese, French, Simplified Chinese) powered by Windows built-in OCR, with a side-by-side Split-View editor and export to .txt, .md, .docx, or Searchable PDF.
- Hybrid Office → PDF conversion (DOCX, XLSX, PPTX) using a sandboxed local worker for LibreOffice/Microsoft Office with a pure-.NET OpenXML fallback.
- Office Privacy Cleaner: scan and strip hidden authors, comments, tracked revisions, and properties from .docx, .xlsx, and .pptx.
- Extract embedded images from Office/PDF files, convert XLSX ↔ CSV/JSON, and extract structured Text/Markdown/DOCX from PDFs.

BATCH RENAME & COMPLETE FILE TOOLKIT
- Real-time preview for 100,000+ files, drag-and-drop rule chains, fine-grained LCS diff, inline F2 editing, Clipboard/CSV round-trip, and clickable Token Picker (EXIF, Audio, Parent, MD5/SHA-256).
- Organize into folders, safe duplicate finder (quarantine-backed), folder tools, lossless JPEG GPS removal, image convert/resize/compress, batch ZIP, Checksum, and interactive Treemap folder analysis.
- Continue With tool chaining, multi-step Workflows, Watch Folders (Pro), and the bfr CLI (bfr pdf, bfr doc, bfr rename).

PRIVATE, SAFE & TRANSPARENT LICENSING
- On-device file processing. Optional media models require a download before first use.
- Atomic commits, Write-Ahead Journal with 1-click Undo to Quarantine, Windows protected-folder guards, and XXE/Zip-Bomb/extension-spoofing hardening.
- Free includes the full Context Radial Menu, Batch Rename, and generous single-file PDF/Docs/OCR tools. Pro (one-time lifetime purchase) unlocks unlimited batch PDF/Docs processing, unlimited OCR, PDF Security & Watermarks, Office conversion, Workflows, Watch Folders, and CLI. Existing lifetime Pro users get this update free.
```

### Product features (12 / 20 dòng — dán từng dòng vào mỗi ô)
```text
On-device file processing — zero cloud uploads
Context-Aware 2-Ring Radial Menu anywhere on Windows
PDF Studio: merge, scissor split, compress, reorder
Images <-> PDF and Markdown/CSV -> PDF conversion
AES PDF password protect, unlock, watermark & page numbers
Offline multi-language OCR with Searchable PDF export
DOCX/XLSX/PPTX to PDF & Office hidden metadata cleaner
XLSX <-> CSV/JSON & embedded Office image extractor
100,000+ file batch rename with live preview & F2 edit
Continue With chaining, Workflows, Watch Folders & CLI
1-click Undo backed by Write-Ahead Journal & Quarantine
Windows File Explorer right-click integration
```

### Search terms (7 / 7 cụm)
`offline pdf editor` · `batch file renamer` · `merge split pdf` · `offline ocr` · `office to pdf` · `document hub` · `radial menu`

### Copyright / Developed by
- **Copyright and trademark info:** `© 2026 MTD Studio`
- **Developed by:** `MTD Studio`

### Screenshots `en-US` (xoá ảnh cũ, tải 6 ảnh trong `docs/store-assets/v3.2/`)
| Thứ tự | Tệp | Caption (<= 200 ký tự) |
| :--- | :--- | :--- |
| 1 | `01-rename-dark.png` | `Batch rename with a live preview, a rule chain on the right, and undo` |
| 2 | `02-pdf-studio-dark.png` | `PDF Studio: reorder, rotate, extract and split pages on your PC` |
| 3 | `03-home-dark.png` | `A calm start page: drop files, see recent runs and pinned tools` |
| 4 | `04-tools-dark.png` | `All tools in one grid: PDF, documents, files and images` |
| 5 | `05-rename-light.png` | `A new look with light, dark and high-contrast themes` |
| 6 | `06-pdf-stamp-light.png` | `Add watermarks and page numbers with a live preview (Pro)` |

---

## 5. Store listings — Tiếng Việt (`vi-VN`)

### Product name
```text
FileFlow Studio
```

### Short description (141 / 200 ký tự)
```text
Bộ công cụ xử lý cục bộ PDF, tài liệu Office, OCR, Hình ảnh và Đổi tên hàng loạt với Menu Tròn Ngữ Cảnh. Không tải lên mạng, hoàn tác 1 chạm.
```

### What's new in this version (978 / 1.500 ký tự)
```text
BFR - Batch File Renamer nay có tên FileFlow Studio.

FileFlow Studio 3.3 có giao diện hoàn toàn mới theo phong cách ứng dụng macOS. Tệp, preset, lịch sử và giấy phép Pro của bạn giữ nguyên.

GIAO DIỆN MỚI
- Thanh bên liệt kê mọi công cụ, một thanh công cụ duy nhất, bảng tuỳ chọn đóng mở được
- Làm mới Trang chủ, lưới công cụ, Đổi tên, PDF, Docs & OCR và các trang thư viện
- Nhận diện chữ trên thiết bị bằng Windows OCR
- Cửa sổ Cài đặt riêng và bảng lệnh Ctrl+K
- Sáng, tối, tương phản cao với 8 màu nhấn
- Chuyển động nhẹ, có công tắc Giảm chuyển động

NGOÀI CỬA SỔ CHÍNH
- Thông báo xếp chồng kèm nút Hoàn tác, vuốt sang phải để đóng
- Vẽ lại menu tròn, nút tròn nổi và linh vật Tem

SỬA LỖI
- Vẫn Hoàn tác được dù app bị tắt giữa lúc đang đổi tên
- Mở nhiều tệp khi app đang khởi động không còn bị sót tệp
- Theo dõi thư mục: thêm quy tắc đầu tiên không còn làm app đóng; không bỏ sót tệp lúc khởi động
- Trình đọc màn hình đọc được các ô ở trang PDF, Docs & OCR và Media
```

### Description (3.702 / 10.000 ký tự)
```text
FileFlow Studio (trước đây là BFR - Batch File Renamer) là File & Document Hub — bộ công cụ xử lý cục bộ dành cho Windows: gộp/tách/nén/khóa PDF, chuyển đổi và dọn dữ liệu ẩn tài liệu Office (DOCX, XLSX, PPTX), OCR ngoại tuyến đa ngôn ngữ, xử lý hình ảnh, nén ZIP và đổi tên hàng loạt tốc độ cao. Mọi dữ liệu nhạy cảm như hợp đồng, sao kê, CCCD đều được xử lý ngay trên máy — 0 byte tải lên mạng, không giới hạn dung lượng upload, mọi thao tác đều ghi nhật ký và hoàn tác 1 chạm.

GIAO DIỆN MỚI (3.3)
- Thanh bên liệt kê mọi công cụ, một thanh công cụ duy nhất và bảng tuỳ chọn đóng mở được; cửa sổ Cài đặt riêng, bảng lệnh Ctrl+K.
- Sáng, tối, tương phản cao với 8 màu nhấn; có công tắc Giảm chuyển động.

MENU TRÒN NGỮ CẢNH 2 VÒNG
- Kích hoạt tức thì từ bất kỳ đâu trên Windows bằng phím tắt toàn cục hoặc Giữ Chuột Giữa 220ms (không cản trở thao tác bấm chuột giữa đóng tab/mở link).
- Tự động nhận diện tệp đang chọn ngoài File Explorer/Desktop, tài liệu đang mở trong Word/Excel/PowerPoint, hoặc PDF cục bộ đang đọc trên Edge/Chrome/Reader.
- 8 ô công cụ + Vòng cung phụ tự biến hình theo ngữ cảnh (PDF, Office, Ảnh, Text/MD/CSV, hoặc tệp hỗn hợp).
- Chạy ngầm không làm gián đoạn công việc kèm thông báo dạng banner hiển thị tiến trình, % giảm dung lượng, [Mở tệp], [Hoàn tác] và [Làm tiếp ▸].

PDF STUDIO — XỬ LÝ PDF 100% OFFLINE
- Lưới thumbnail trang ảo hóa (giới hạn RAM 64 MB) mở mượt tài liệu 1.000+ trang; kéo-thả sắp xếp trang xuyên nhiều tệp, xoay/xóa trang và Kéo cắt ✂️ tách tệp trực quan.
- Gộp PDF & tệp hỗn hợp (PDF + Ảnh + Markdown), tách/trích trang, nén dung lượng 3 cấp độ, sửa/làm phẳng PDF.
- Chuyển đổi hai chiều Ảnh ↔ PDF (JPG, PNG, WEBP, TIFF, HEIC), xuất Markdown / TXT / CSV → PDF chuẩn font Tiếng Việt/CJK.
- Bảo mật & Đóng dấu (Pro): khóa/mở khóa mật khẩu AES, xóa sạch Metadata/XMP/script ẩn, chèn Watermark chữ/ảnh và đánh số trang xem trước trực tiếp.

DOCS & OCR STUDIO — TÀI LIỆU OFFICE & NHẬN DIỆN CHỮ OFFLINE
- OCR ngoại tuyến (Tiếng Việt, Tiếng Anh, Tiếng Pháp, Tiếng Trung giản thể) dùng bộ máy Windows tích hợp sẵn; màn hình chia đôi Ảnh gốc ↔ Văn bản để chỉnh sửa và xuất .txt, .md, .docx hoặc PDF tra cứu được.
- Chuyển đổi DOCX / XLSX / PPTX → PDF ngay trên máy (tận dụng LibreOffice/Microsoft Office cục bộ trong worker cô lập kèm bộ dựng thuần .NET dự phòng).
- Dọn dữ liệu ẩn Office: quét và xóa tên tác giả, bình luận ẩn, lịch sử chỉnh sửa (Tracked Revisions) trong .docx/.xlsx/.pptx.
- Trích xuất toàn bộ ảnh gốc từ tài liệu Office/PDF, chuyển đổi XLSX ↔ CSV/JSON, trích xuất văn bản/Markdown/DOCX từ PDF.

ĐỔI TÊN HÀNG LOẠT & BỘ CÔNG CỤ TỆP TOÀN DIỆN
- Xem trước thời gian thực cho 100.000+ tệp, chuỗi quy tắc kéo-thả, Diff chi tiết, sửa trực tiếp (F2), nhập/xuất tên qua Clipboard/CSV, thanh chọn Token bấm trực tiếp (EXIF, Nhạc, Thư mục cha, MD5/SHA-256).
- Sắp xếp vào thư mục, tìm tệp trùng an toàn vào khu cách ly, công cụ thư mục, xóa GPS ảnh JPEG, chuyển đổi/nén ảnh, ZIP hàng loạt, Checksum và phân tích dung lượng Treemap tương tác.
- Nối tiếp công cụ (Làm tiếp ▸), Workflow đa bước, Watch Folder tự động (Pro) và dòng lệnh bfr (bfr pdf, bfr doc, bfr rename).

AN TOÀN, RIÊNG TƯ & BẢN QUYỀN MINH BẠCH
- Tệp được xử lý cục bộ. Một số công cụ media cần tải mô hình trước khi dùng.
- Ghi nhật ký nguyên tử, hoàn tác mọi thao tác về Khu cách ly an toàn, bảo vệ tuyệt đối thư mục hệ thống Windows và chống tệp giả mạo/XXE/Zip Bomb.
- Bản miễn phí dùng đầy đủ Menu Tròn, Đổi tên và các thao tác PDF/Docs/OCR đơn lẻ. Bản Pro (mua 1 lần trọn đời) mở khóa toàn bộ xử lý hàng loạt không giới hạn trang/tệp, OCR không giới hạn, Bảo mật & Watermark PDF, Chuyển đổi Office, Workflow, Watch Folder và CLI. Khách hàng Pro cũ nhận bản cập nhật này miễn phí.
```

### Product features (12 / 20 dòng — dán từng dòng vào mỗi ô)
```text
Xử lý tệp trên thiết bị — không tải tệp lên mạng
Menu Tròn Ngữ Cảnh 2 vòng gọi từ bất kỳ đâu
PDF Studio: gộp, tách kéo cắt, nén, xoay trang
Chuyển đổi Ảnh ↔ PDF và Markdown/CSV → PDF
Khóa mật khẩu AES, Watermark và đánh số trang PDF
OCR ngoại tuyến đa ngôn ngữ xuất PDF tra cứu được
Chuyển DOCX/XLSX/PPTX sang PDF và xóa dữ liệu ẩn
Chuyển đổi XLSX ↔ CSV/JSON và trích xuất ảnh Office
Đổi tên hàng loạt 100.000+ tệp với xem trước trực tiếp
Nối bước Làm tiếp, Workflow, Watch Folder và CLI
Hoàn tác 1 chạm qua Nhật ký và Khu cách ly an toàn
Tích hợp Menu chuột phải Windows Explorer
```

### Search terms (7 / 7 cụm)
`pdf offline` · `batch rename` · `merge split pdf` · `ocr offline` · `office to pdf` · `file hub` · `radial menu`

### Screenshots `vi-VN` (xoá ảnh cũ, tải 6 ảnh trong `docs/store-assets/v3.2/vi/`)
| Thứ tự | Tệp | Caption (<= 200 ký tự) |
| :--- | :--- | :--- |
| 1 | `01-rename-dark.png` | `Đổi tên hàng loạt với xem trước trực tiếp, chuỗi quy tắc bên phải và hoàn tác` |
| 2 | `02-pdf-studio-dark.png` | `PDF Studio: sắp xếp, xoay, trích và tách trang ngay trên máy` |
| 3 | `03-home-dark.png` | `Trang chủ gọn: thả tệp, xem thao tác gần đây và công cụ đã ghim` |
| 4 | `04-tools-dark.png` | `Mọi công cụ trong một lưới: PDF, tài liệu, tệp và ảnh` |
| 5 | `05-rename-light.png` | `Giao diện mới với chế độ sáng, tối và tương phản cao` |
| 6 | `06-pdf-stamp-light.png` | `Chèn hình mờ và số trang, xem trước trực tiếp (Pro)` |

### Store Logos (dùng chung cho cả `en-US` và `vi-VN` trong `packaging/msix/StoreListingAssets/`)
- `AppTile_300x300.png` (Store logo 1:1 — 300×300)
- `AppTile_150x150.png` (150×150)
- `AppTile_71x71.png` (71×71)
- `BoxArt_1080x1080.png` (Box art 1:1 — 1080×1080)
- `PosterArt_720x1080.png` (Poster art 2:3 — 720×1080)

---

## 6. Submission Options — Notes for certification (dán nguyên khối)

```text
FileFlow Studio 3.3.0 (previously listed as BFR - Batch File Renamer) is an update of the same product: a new name, a redesigned interface and bug fixes. No new restricted capabilities, add-ons or price changes. Existing lifetime Pro owners keep Pro.

runFullTrust: this packaged WPF desktop app reads and renames the files and folders the user chooses, processes PDF, Office and image files locally, registers a File Explorer context menu, and ships the bfr.exe command line tool. It runs as a standard user and never requests administrator rights.

Global mouse hook: the app uses a low-level mouse hook (WH_MOUSE_LL) for two features. (1) "Hold the middle mouse button to open the radial menu" is ON by default and can be turned off in Settings > Radial menu. (2) "Shake the mouse while dragging files to open Shelf" is OFF by default. The hook only evaluates mouse button state and pointer position in memory; nothing is recorded or sent. It is removed when both options are off or the app exits. No keyboard hook is installed; optional global shortcuts use RegisterHotKey and are off by default. When the radial menu is opened, the app reads which files are selected or which document is active, only to choose matching actions.

Network: user files and file names are never uploaded and there is no telemetry. Licensing and purchase use Microsoft Store APIs. Only if the user chooses to download a background removal or transcription model, model files are downloaded from GitHub or Hugging Face; processing stays on the device. The GitHub update check is disabled in the Store package.

To test: open the app, drop a few test files on the Rename page, pick a preset, Apply, then Undo. PDF tools are in the sidebar. No sign-in is required.
```

---

## 7. Add-on: `BFR_PRO_LIFETIME` (gửi cùng đợt với app)
- **Không đổi** Product ID (`BFR_PRO_LIFETIME`), loại (`Durable`) và giá.
- **Icon PRO mới:** `packaging/msix/Assets/addon_pro_300x300.png` *(không dùng `addon_pro_3d_300x300.png` cũ)*.

### `en-US`
- **Title:** `FileFlow Studio Pro`
- **Description (ngắn, 159 / 200 ký tự):**
```text
One-time purchase: unlimited PDF, OCR and batch processing, PDF passwords and watermarks, Office conversion, workflows, watch folders and the bfr command line.
```

### `vi-VN`
- **Title:** `FileFlow Studio Pro`
- **Description (ngắn, 145 / 200 ký tự):**
```text
Mua một lần: xử lý PDF, OCR và hàng loạt không giới hạn, mật khẩu và hình mờ PDF, chuyển đổi Office, Workflow, Theo dõi thư mục và dòng lệnh bfr.
```

---

## 8. Tóm tắt kiểm thử đã chạy (26–27/11/2026)
- **Build & Unit/UI tests:** Build Release sạch 0 cảnh báo; Core `867`, Presentation `455`, Documents `408`, CLI `17`, PropertyTests `18`, Media `16`, Shell `14`, UI tests `134/134`, `VersionConsistencyTests` (`3.3.0.0`) `4/4` PASS.
- **Soak 20 phút (`artifacts/stability-v3.2/soak/soak-report.md`):** **PASS** — 50 mẫu, 235 thao tác, 9 vòng Áp dụng/Hoàn tác toàn vẹn, UIA p50 `0 ms` / p95 `1 ms` / max `3 ms`, Private MB `237,5 → 315,4 MB` (đỉnh `341,8 MB`), Handles `584 → 590`.
- **Tải 100.000 tệp (`artifacts/stability-v3.2/load/load-report.md`):** nạp `5 s`, RAM đỉnh `625,7 MB`, thoát app `0,3 s` mã `0`; thao tác sắp xếp 100k dòng mất `6,2–6,3 s` (> ngưỡng `5 s` của script, không crash).
- **Chaos & Kill-Apply:** chaos 2,5–4 phút và tắt app giữa lúc đổi tên đạt toàn bộ vòng.
