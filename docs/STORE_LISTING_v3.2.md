# Nội dung Store cho v3.2.0 (dán vào Partner Center)

Dựa trên `STORE_LISTING_v3.0.md` (bản đã sửa câu chữ về xử lý cục bộ), chỉ đổi những gì khác ở 3.2: giao diện mới, thông báo dạng banner và bộ ảnh mới. Tên hiển thị trên Store đổi thành **FileFlow Studio** (phải giữ trước tên này trong Partner Center, xem hướng dẫn nộp). Giữ nguyên Store Identity và add-on Pro.

## Chú thích ảnh (ô caption, tối đa 200 ký tự)

Ảnh PNG 1920×1080: bản tiếng Anh ở `docs/store-assets/v3.2/` (dùng cho en-US), bản tiếng Việt cùng tên ở `docs/store-assets/v3.2/vi/` (dùng cho vi-VN).

| Ảnh | en-US | vi-VN |
| :--- | :--- | :--- |
| 01-rename-dark | Batch rename with a live preview, a rule chain on the right, and undo | Đổi tên hàng loạt với xem trước trực tiếp, chuỗi quy tắc bên phải và hoàn tác |
| 02-pdf-studio-dark | PDF Studio: reorder, rotate, extract and split pages on your PC | PDF Studio: sắp xếp, xoay, trích và tách trang ngay trên máy |
| 03-home-dark | A calm start page: drop files, see recent runs and pinned tools | Trang chủ gọn: thả tệp, xem thao tác gần đây và công cụ đã ghim |
| 04-tools-dark | All tools in one grid: PDF, documents, files and images | Mọi công cụ trong một lưới: PDF, tài liệu, tệp và ảnh |
| 05-rename-light | A new look with light, dark and high-contrast themes | Giao diện mới với chế độ sáng, tối và tương phản cao |
| 06-pdf-stamp-light | Add watermarks and page numbers with a live preview (Pro) | Chèn hình mờ và số trang, xem trước trực tiếp (Pro) |

---

## Tiếng Việt (vi-VN)

**Tên hiển thị Store:** FileFlow Studio

**Mô tả ngắn (tối đa 200 ký tự):**
Bộ công cụ xử lý cục bộ PDF, tài liệu Office, OCR, Hình ảnh và Đổi tên hàng loạt với Menu Tròn Ngữ Cảnh. Không tải lên mạng, hoàn tác 1 chạm.

**Mô tả chi tiết:**

FileFlow Studio (trước đây là BFR - Batch File Renamer) là **File & Document Hub — bộ công cụ xử lý cục bộ** dành cho Windows: gộp/tách/nén/khóa PDF, chuyển đổi và dọn dữ liệu ẩn tài liệu Office (`DOCX`, `XLSX`, `PPTX`), OCR ngoại tuyến đa ngôn ngữ, xử lý hình ảnh, nén ZIP và đổi tên hàng loạt tốc độ cao. Mọi dữ liệu nhạy cảm như hợp đồng, sao kê, CCCD đều được xử lý ngay trên máy — **0 byte tải lên mạng, không giới hạn dung lượng upload**, mọi thao tác đều ghi nhật ký và **hoàn tác 1 chạm**.

GIAO DIỆN MỚI (3.2)
- Thanh bên liệt kê mọi công cụ, một thanh công cụ duy nhất và bảng tuỳ chọn đóng mở được; cửa sổ Cài đặt riêng, bảng lệnh Ctrl+K.
- Sáng, tối, tương phản cao với 8 màu nhấn; có công tắc Giảm chuyển động.

MENU TRÒN NGỮ CẢNH 2 VÒNG
- Kích hoạt tức thì từ bất kỳ đâu trên Windows bằng phím tắt toàn cục hoặc **Giữ Chuột Giữa 220ms** (không cản trở thao tác bấm chuột giữa đóng tab/mở link).
- Tự động nhận diện tệp đang chọn ngoài File Explorer/Desktop, tài liệu đang mở trong Word/Excel/PowerPoint, hoặc PDF cục bộ đang đọc trên Edge/Chrome/Reader.
- 8 ô công cụ + Vòng cung phụ tự biến hình theo ngữ cảnh (PDF, Office, Ảnh, Text/MD/CSV, hoặc tệp hỗn hợp).
- Chạy ngầm không làm gián đoạn công việc kèm thông báo dạng banner hiển thị tiến trình, % giảm dung lượng, `[Mở tệp]`, `[Hoàn tác]` và `[Làm tiếp ▸]`.

PDF STUDIO — XỬ LÝ PDF 100% OFFLINE
- Lưới thumbnail trang ảo hóa (giới hạn RAM 64 MB) mở mượt tài liệu 1.000+ trang; kéo-thả sắp xếp trang xuyên nhiều tệp, xoay/xóa trang và **Kéo cắt `✂️`** tách tệp trực quan.
- Gộp PDF & tệp hỗn hợp (PDF + Ảnh + Markdown), tách/trích trang, nén dung lượng 3 cấp độ, sửa/làm phẳng PDF.
- Chuyển đổi hai chiều **Ảnh ↔ PDF** (`JPG`, `PNG`, `WEBP`, `TIFF`, `HEIC`), xuất **Markdown / TXT / CSV → PDF** chuẩn font Tiếng Việt/CJK.
- Bảo mật & Đóng dấu (Pro): khóa/mở khóa mật khẩu AES, xóa sạch Metadata/XMP/script ẩn, chèn Watermark chữ/ảnh và đánh số trang xem trước trực tiếp.

DOCS & OCR STUDIO — TÀI LIỆU OFFICE & NHẬN DIỆN CHỮ OFFLINE
- **OCR ngoại tuyến** (`Tiếng Việt`, `Tiếng Anh`, `Tiếng Pháp`, `Tiếng Trung giản thể`) dùng bộ máy Windows tích hợp sẵn; màn hình chia đôi Ảnh gốc ↔ Văn bản để chỉnh sửa và xuất `.txt`, `.md`, `.docx` hoặc **PDF tra cứu được**.
- Chuyển đổi **DOCX / XLSX / PPTX → PDF** ngay trên máy (tận dụng LibreOffice/Microsoft Office cục bộ trong worker cô lập kèm bộ dựng thuần .NET dự phòng).
- **Dọn dữ liệu ẩn Office**: quét và xóa tên tác giả, bình luận ẩn, lịch sử chỉnh sửa (Tracked Revisions) trong `.docx/.xlsx/.pptx`.
- Trích xuất toàn bộ ảnh gốc từ tài liệu Office/PDF, chuyển đổi `XLSX ↔ CSV/JSON`, trích xuất văn bản/Markdown/DOCX từ PDF.

ĐỔI TÊN HÀNG LOẠT & BỘ CÔNG CỤ TỆP TOÀN DIỆN
- Xem trước thời gian thực cho 100.000+ tệp, chuỗi quy tắc kéo-thả, Diff chi tiết, sửa trực tiếp (`F2`), nhập/xuất tên qua Clipboard/CSV, thanh chọn Token bấm trực tiếp (`EXIF`, `Nhạc`, `Thư mục cha`, `MD5/SHA-256`).
- Sắp xếp vào thư mục, tìm tệp trùng an toàn vào khu cách ly, công cụ thư mục, xóa GPS ảnh JPEG, chuyển đổi/nén ảnh, ZIP hàng loạt, Checksum và phân tích dung lượng Treemap tương tác.
- Nối tiếp công cụ (`Làm tiếp ▸`), Workflow đa bước, Watch Folder tự động (Pro) và dòng lệnh `bfr` (`bfr pdf`, `bfr doc`, `bfr rename`).

AN TOÀN, RIÊNG TƯ & BẢN QUYỀN MINH BẠCH
- Tệp được xử lý cục bộ. Một số công cụ media cần tải mô hình trước khi dùng.
- Ghi nhật ký nguyên tử, hoàn tác mọi thao tác về Khu cách ly an toàn, bảo vệ tuyệt đối thư mục hệ thống Windows và chống tệp giả mạo/XXE/Zip Bomb.
- Bản miễn phí dùng đầy đủ Menu Tròn, Đổi tên và các thao tác PDF/Docs/OCR đơn lẻ. Bản **Pro (mua 1 lần trọn đời)** mở khóa toàn bộ xử lý hàng loạt không giới hạn trang/tệp, OCR không giới hạn, Bảo mật & Watermark PDF, Chuyển đổi Office, Workflow, Watch Folder và CLI. Khách hàng Pro cũ nhận bản cập nhật này miễn phí.

**Từ khóa tìm kiếm (tối đa 7):** pdf offline, batch rename, merge split pdf, ocr offline, office to pdf, file hub, radial menu

**Product features (mỗi dòng một ý, tối đa 20):**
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

---

## English (en-US)

**Store Display Name:** FileFlow Studio

**Short description (max 200 chars):**
On-device Windows hub for PDF, Office docs, OCR, images, and batch renaming — powered by a Context-Aware 2-Ring Radial Menu. Zero cloud uploads, 1-click Undo.

**Description:**

FileFlow Studio (formerly BFR - Batch File Renamer) is a **File & Document Hub**: an all-in-one Windows suite with **on-device file processing** for **PDF editing, Office document conversion & privacy cleaning (`DOCX`, `XLSX`, `PPTX`), offline OCR, image processing, archives, and high-speed batch renaming**. Contracts, bank statements, and internal documents never leave your PC — **0 bytes uploaded, no file-size limits**, and every action is journaled with **1-click Undo**.

NEW LOOK IN 3.2
- A sidebar with every tool, one unified toolbar and a collapsible options panel; a separate Settings window and a Ctrl+K command palette.
- Light, dark and high-contrast themes with 8 accent colours, plus a Reduce motion switch.

CONTEXT-AWARE 2-RING RADIAL MENU
- Summon anywhere on Windows with a global hotkey or **Middle-Mouse Hold (220ms, non-blocking)** — never breaks middle-click tab closing or scrolling.
- Automatically detects selected files in File Explorer/Desktop, active documents in Word/Excel/PowerPoint (via safe snapshots), or local PDFs open in Edge/Chrome/Reader.
- 8 primary wedges + Outer Sub-Arc presets adapt dynamically to PDFs, Office docs, Images, Text/MD/CSV, or mixed file batches.
- One-click background execution with an **actionable notification banner** showing live progress, compression savings, `[Open file]`, `[Folder]`, `[Undo]`, and `[Continue with ▸]` chaining.

PDF STUDIO — 100% OFFLINE PDF WORKBENCH
- Virtualized thumbnail grid (`<= 64 MB` RAM cap) smoothly handles 1,000+ page PDFs with drag-and-drop reordering across files, per-page rotate/delete/zoom, and visual **Scissor Split (`✂️`)** dividers.
- Merge PDFs and mixed files (PDF + Images + Markdown), split/extract/delete/rotate pages, compress PDFs (3 quality levels), and repair/flatten documents.
- Convert **Images ↔ PDF** (`JPG`, `PNG`, `WEBP`, `TIFF`, `HEIC`) and render **Markdown / TXT / CSV → PDF** with crisp Unicode/CJK typography.
- Security & Stamping (Pro): AES password protection & unlocking, metadata/XMP/unsafe-action sanitization, and customizable text/image watermarks & page numbers with live preview.

DOCS & OCR STUDIO — OFFLINE OFFICE & TEXT RECOGNITION
- **Offline Multi-Language OCR** (`English`, `Vietnamese`, `French`, `Simplified Chinese`) powered by Windows built-in OCR, with a side-by-side Split-View editor and export to `.txt`, `.md`, `.docx`, or **Searchable PDF**.
- **Hybrid Office → PDF** conversion (`DOCX`, `XLSX`, `PPTX`) using a sandboxed local worker for LibreOffice/Microsoft Office with a pure-.NET OpenXML fallback.
- **Office Privacy Cleaner**: scan and strip hidden authors, comments, tracked revisions, and properties from `.docx`, `.xlsx`, and `.pptx`.
- Extract embedded images from Office/PDF files, convert `XLSX ↔ CSV/JSON`, and extract structured Text/Markdown/DOCX from PDFs.

BATCH RENAME & COMPLETE FILE TOOLKIT
- Real-time preview for 100,000+ files, drag-and-drop rule chains, fine-grained LCS diff, inline `F2` editing, Clipboard/CSV round-trip, and clickable Token Picker (`EXIF`, `Audio`, `Parent`, `MD5/SHA-256`).
- Organize into folders, safe duplicate finder (quarantine-backed), folder tools, lossless JPEG GPS removal, image convert/resize/compress, batch ZIP, Checksum, and interactive Treemap folder analysis.
- **Continue With** tool chaining, multi-step Workflows, Watch Folders (Pro), and the `bfr` CLI (`bfr pdf`, `bfr doc`, `bfr rename`).

PRIVATE, SAFE & TRANSPARENT LICENSING
- On-device file processing. Optional media models require a download before first use.
- Atomic commits, Write-Ahead Journal with 1-click Undo to Quarantine, Windows protected-folder guards, and XXE/Zip-Bomb/extension-spoofing hardening.
- Free includes the full Context Radial Menu, Batch Rename, and generous single-file PDF/Docs/OCR tools. **Pro (one-time lifetime purchase)** unlocks unlimited batch PDF/Docs processing, unlimited OCR, PDF Security & Watermarks, Office conversion, Workflows, Watch Folders, and CLI. Existing lifetime Pro users get this update free.

**Search terms (max 7):** offline pdf editor, batch file renamer, merge split pdf, offline ocr, office to pdf, document hub, radial menu

**Product features (one per line, max 20):**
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

---
