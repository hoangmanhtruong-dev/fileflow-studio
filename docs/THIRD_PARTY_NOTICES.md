# Thông báo bên thứ ba

## Phông chữ nhúng (giao diện mới, v2.0)

| Phông | Tác giả | Giấy phép | Tệp giấy phép |
|---|---|---|---|
| Inter 4.0 (Regular, Medium, SemiBold) | The Inter Project Authors | SIL Open Font License 1.1 | `src/BFR.App/Resources/Fonts/OFL-Inter.txt` |
| Plus Jakarta Sans (SemiBold, Bold, ExtraBold) | Tokotype | SIL Open Font License 1.1 | `src/BFR.App/Resources/Fonts/OFL-PlusJakartaSans.txt` |

Phông được nhúng nguyên vẹn (không sửa đổi) và đóng gói cùng ứng dụng; tệp giấy phép nằm cạnh tệp phông và được chép vào thư mục đầu ra.

## Biểu tượng (giao diện v3.2)

| Bộ | Phiên bản | Giấy phép | Dùng ở |
|---|---|---|---|
| Lucide (`lucide-static`) | 0.460.0 | ISC (phần kế thừa từ Feather: MIT) | `src/BFR.App/Themes/Mac/Icons.xaml` (chỉ đường nét của các biểu tượng được dùng) |

ISC License — Copyright (c) for portions of Lucide are held by Cole Bemis 2013-2022 as part of Feather (MIT). All other copyright (c) for Lucide are held by Lucide Contributors 2022.

Permission to use, copy, modify, and/or distribute this software for any purpose with or without fee is hereby granted, provided that the above copyright notice and this permission notice appear in all copies. THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.

Phần Feather: The MIT License (MIT), Copyright (c) 2013-2022 Cole Bemis.

## Thư viện .NET cho PDF và tài liệu (v3.0, `BFR.Documents`)

Tất cả dùng giấy phép cho phép phân phối thương mại (MIT / BSD-2-Clause / Apache-2.0). Không dùng thư viện AGPL hoặc giấy phép thương mại.

| Thư viện | Phiên bản | Tác giả / bản quyền | Giấy phép | Dùng để |
|---|---|---|---|---|
| PDFsharp | 6.2.4 | © empira — PDFsharp Team | MIT | Gộp, tách, xoay, nén, đóng dấu, tạo và mã hoá PDF |
| PdfPig | 0.1.9 | UglyToad | Apache-2.0 | Trích văn bản, bố cục và ảnh từ PDF |
| DocumentFormat.OpenXml | 3.1.1 | © Microsoft Corporation | MIT | Đọc/ghi DOCX, XLSX, PPTX |
| ClosedXML | 0.104.2 | Jan Havlíček, Francois Botha, Aleksei Pankratev, Manuel de Leon, Amir Ghezelbash | MIT | Chuyển đổi XLSX ↔ CSV/JSON |
| Markdig | 0.38.0 | Alexandre Mutel | BSD-2-Clause | Dựng Markdown thành PDF |

Lưu ý khi nâng cấp: **PDFsharp từ 6.5.0 đổi sang AGPL-3.0** — không nâng lên 6.5 trở đi khi chưa có quyết định về giấy phép. Bản 6.2.x (MIT) được ghim cố định trong `BFR.Documents.csproj`.

Mã hoá PDF của BFR là **AES-128** (PDF 1.6, bộ lọc `/AESV2`). AES-256 chưa được dùng để ghi vì `Windows.Data.Pdf` (bộ dựng thumbnail/OCR/PDF → ảnh của Windows) không mở được tệp AES-256; BFR vẫn mở khoá được tệp AES-256 do trình khác tạo.

## Thư viện AI cục bộ, âm thanh, giao diện và siêu dữ liệu (`BFR.Media`, `BFR.App`, `BFR.Core`)

| Thư viện | Phiên bản | Tác giả / bản quyền | Giấy phép | Dùng để |
|---|---|---|---|---|
| Microsoft.ML.OnnxRuntime | 1.20.1 | © Microsoft Corporation | MIT | Chạy mô hình ONNX tách nền ảnh cục bộ trên CPU |
| Whisper.net & Whisper.net.Runtime (`whisper.cpp`) | 1.7.4 | Sandro Hanea / Georgi Gerganov | MIT | Chuyển giọng nói thành văn bản (TXT/SRT/VTT) ngoại tuyến |
| NAudio | 2.2.1 | Mark Heath & contributors | MIT | Giải mã và chuẩn hoá âm thanh 16 kHz mono cho Whisper |
| WPF-UI | 4.3.0 | lepo.co / Leszek Pomianowski | MIT | Thành phần giao diện Fluent / WPF |
| MetadataExtractor | 2.9.3 | Drew Noakes | Apache-2.0 | Đọc siêu dữ liệu EXIF/XMP/IPTC của ảnh và tệp media |

## Mô hình AI tải theo yêu cầu (không đóng gói sẵn trong MSIX)

Ứng dụng **không** đóng gói sẵn trọng số mô hình trong bộ cài. Chỉ khi người dùng chủ động bấm tải trong mục Media/AI, tệp mô hình mới được tải về thư mục `%LocalAppData%` và chạy hoàn toàn ngoại tuyến:

| Mô hình | Tệp | Nguồn gốc / phân phối | Giấy phép |
|---|---|---|---|
| U²-Net Lite (tách nền nhanh) | `u2netp.onnx` | U²-Net (Xuebin Qin et al., Apache-2.0), phân phối qua `danielgatis/rembg` (MIT) | Apache-2.0 / MIT |
| IS-Net General Use (tách nền HD) | `isnet-general-use.onnx` | DIS / IS-Net (Xuebin Qin et al., Apache-2.0), phân phối qua `danielgatis/rembg` (MIT) | Apache-2.0 / MIT |
| Whisper GGML (`tiny`, `base`, `small`) | `ggml-tiny.bin`, `ggml-base.bin`, `ggml-small.bin` | OpenAI Whisper (MIT), chuyển đổi GGML bởi `ggerganov/whisper.cpp` (MIT) | MIT |
