<div align="center">

<img src="packaging/msix/Assets/AppIcon_512x512.png" alt="Logo FileFlow Studio" width="112" />

# FileFlow Studio

**Bộ công cụ xử lý tệp và tài liệu ngoại tuyến cho Windows: đổi tên hàng loạt, PDF, Office, OCR và ảnh, thao tác nào cũng hoàn tác được.**

[![CI](https://github.com/hoangmanhtruong-dev/fileflow-studio/actions/workflows/ci.yml/badge.svg)](https://github.com/hoangmanhtruong-dev/fileflow-studio/actions/workflows/ci.yml)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![.NET 8](https://img.shields.io/badge/.NET-8.0-512BD4?logo=dotnet&logoColor=white)](https://dotnet.microsoft.com/download/dotnet/8.0)
[![Windows 10 | 11](https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6?logo=windows&logoColor=white)](#yêu-cầu)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

[Tải về](#cài-đặt) · [Tính năng](#tính-năng) · [Build từ mã nguồn](#build-từ-mã-nguồn) · [Đóng góp](CONTRIBUTING.md) · [English](README.md)

<img src="docs/store-assets/v3.2/vi/01-rename-dark.png" alt="Đổi tên hàng loạt với xem trước trực tiếp" width="820" />

</div>

---

FileFlow Studio (trước đây là **BFR – Batch File Renamer**) khởi đầu là một công cụ đổi tên hàng loạt an toàn, rồi lớn dần thành bộ công cụ xử lý tệp hằng ngày. Mọi thứ chạy trên máy bạn. Tệp không bao giờ bị tải lên mạng, và mỗi thao tác ghi đều được ghi nhật ký để hoàn tác được, kể cả khi app bị tắt hay mất điện giữa chừng.

## Vì sao dùng FileFlow Studio?

- **Ngoại tuyến.** Không tài khoản, không thu thập số liệu, không máy chủ. Hợp đồng, sao kê, ảnh CCCD vẫn nằm trên ổ đĩa của bạn.
- **Thao tác nào cũng hoàn tác được.** Nhật ký ghi trước (write-ahead journal) ghi lại từng bước trước khi động vào ổ đĩa. Lần chạy bị gián đoạn sẽ được khôi phục ở lần mở sau.
- **Nhanh.** Xem trước 100.000 tệp trong khoảng 0,3 giây, có cổng kiểm tra hiệu năng chạy trong CI.
- **Một app cho các việc vặt.** Đổi tên, gộp PDF, OCR bản scan, xoá siêu dữ liệu, thu nhỏ ảnh, nén thư mục.

## Tính năng

| Mảng | Nội dung |
| :--- | :--- |
| **Đổi tên hàng loạt** | Xem trước trực tiếp có tô sáng phần khác biệt; chuỗi quy tắc kéo thả (tìm/thay, regex, đánh số, chèn, cắt, hoa/thường, bỏ dấu tiếng Việt/chuẩn hoá Unicode, phần mở rộng, mẫu tên); token như `{exif.year}`, `{parent}`, `{n:3}`, mã băm; phát hiện xung đột (trùng tên, tên cấm, `MAX_PATH`); xử lý an toàn chuỗi hoán đổi kiểu `A → B → A`. |
| **PDF Studio** | Gộp, tách, sắp xếp, xoay, xoá, trích trang trên lưới thumbnail chịu được tài liệu hơn 1.000 trang. Nén, chuyển Ảnh ↔ PDF, Markdown/TXT/CSV → PDF, đặt mật khẩu (AES), hình mờ và đánh số trang. Dựa trên PDFsharp và PdfPig. |
| **Tài liệu & OCR** | OCR ngoại tuyến (Anh, Việt, Pháp, Trung giản thể) bằng bộ OCR có sẵn của Windows, xuất text, Markdown, DOCX hoặc PDF tra cứu được. DOCX/XLSX/PPTX → PDF, dọn dữ liệu ẩn Office, XLSX ↔ CSV/JSON. |
| **Tệp & ảnh** | Sắp xếp vào thư mục theo mẫu, tìm tệp trùng (có khu cách ly), làm phẳng thư mục, xoá thư mục rỗng, sửa ngày giờ, xoá GPS khỏi ảnh JPEG, chuyển định dạng và thu nhỏ ảnh, nén/giải nén ZIP, checksum, phân tích dung lượng dạng treemap. |
| **Tự động hoá** | Theo dõi thư mục, workflow nhiều bước, nối công cụ bằng "Làm tiếp ▸" và dòng lệnh `bfr`. |
| **Tích hợp Windows** | Menu chuột phải File Explorer (COM server ngoài tiến trình), menu tròn theo ngữ cảnh (giữ chuột giữa hoặc phím tắt), thông báo dạng banner, giao diện sáng, tối và tương phản cao. |
| **Ngôn ngữ** | English, Tiếng Việt, Français, 简体中文. |

## Cài đặt

- **Microsoft Store:** [FileFlow Studio](https://apps.microsoft.com/detail/MTDStudio.BFR-BatchFileRenamer). Đây là cách dễ nhất để có bản đã ký và tự cập nhật.
- **Bản portable / MSIX:** tải ở [Releases](https://github.com/hoangmanhtruong-dev/fileflow-studio/releases).
- **Từ mã nguồn:** xem [Build từ mã nguồn](#build-từ-mã-nguồn).

> **Về bản Pro.** Bản trên Store có add-on **Pro** mua một lần (không bắt buộc) để nuôi dự án. Pro mở khoá xử lý hàng loạt không giới hạn, bảo mật và hình mờ PDF, chuyển đổi Office, workflow, theo dõi thư mục và CLI đầy đủ. Toàn bộ mã nguồn, kể cả phần Pro, nằm trong repo này theo giấy phép Apache-2.0. Thao tác trên một tệp, đổi tên, hoàn tác và menu Explorer đều miễn phí.

## Dòng lệnh

Lệnh `bfr` đi kèm app và làm được hầu hết các công cụ. Mọi lệnh có ghi đều hỗ trợ `--dry-run`, `--yes`, `--format json` và hoàn tác được bằng `bfr undo`.

```powershell
# Xem trước kết quả đổi tên, không ghi gì
bfr rename "D:\Photos" --preset "Ảnh theo ngày chụp" --dry-run

# Xếp ảnh vào thư mục Năm\Tháng theo ngày chụp EXIF
bfr organize "D:\Camera" --template "{exif.year}\{exif.month:00}" --to "D:\Sorted"

# Gộp PDF và chuyển tài liệu Office sang PDF
bfr pdf merge a.pdf b.pdf --out merged.pdf
bfr doc to-pdf report.docx

# Hoàn tác thao tác gần nhất
bfr undo --last
```

Chạy `bfr --help` để xem đủ lệnh. Mã thoát: `0` thành công, `1` sai tham số, `2` xung đột/tên không hợp lệ, `3` lỗi một phần, `4` lỗi hệ thống.

## Build từ mã nguồn

### Yêu cầu

- Windows 10 (build 19041) trở lên, x64
- [.NET 8 SDK](https://dotnet.microsoft.com/download/dotnet/8.0). Các project test cũng chạy được trên SDK mới hơn.
- Không bắt buộc: Visual Studio 2022 với workload *.NET desktop development*

### Build, chạy, test

```powershell
git clone https://github.com/hoangmanhtruong-dev/fileflow-studio.git
cd fileflow-studio

dotnet build BatchFileRenamer.sln -c Release
dotnet run --project src/BFR.App -c Release

# Vòng phản hồi nhanh: logic lõi và view model
dotnet test tests/BFR.Core.Tests
dotnet test tests/BFR.Presentation.Tests

# Toàn bộ (test shell cần x64)
dotnet test BatchFileRenamer.sln -c Release -p:Platform=x64
```

### Đóng gói (MSIX + ZIP portable)

```powershell
pwsh -File packaging/msix/build-msix.ps1 -Configuration Release
```

Kết quả nằm trong `artifacts/`. Để cài thử MSIX trên máy, tạo chứng chỉ dev bằng `packaging/dev-cert.ps1`. Đừng bao giờ commit tệp `.pfx`; `.gitignore` đã chặn sẵn.

## Kiến trúc

| Project | Vai trò |
| :--- | :--- |
| `src/BFR.Core` | Logic không phụ thuộc nền tảng: quy tắc đổi tên, token, phát hiện xung đột, lập lịch đổi tên theo thứ tự topo, nhật ký ghi trước và khôi phục, theo dõi thư mục. Chỉ nhắm `net8.0`. |
| `src/BFR.Documents` | PDF (PDFsharp, PdfPig), Office (OpenXML, ClosedXML), Markdown và OCR. |
| `src/BFR.Media` | Xử lý ảnh (WIC), mô hình chạy trên máy (ONNX Runtime, Whisper.net). |
| `src/BFR.Presentation` | View model MVVM, không phụ thuộc WPF nên test được bằng unit test. |
| `src/BFR.App` | Ứng dụng WPF. |
| `src/BFR.Cli` | Công cụ dòng lệnh `bfr`. |
| `src/BFR.Shell` | COM server ngoài tiến trình cho menu chuột phải File Explorer. |
| `src/BFR.Store` | Giấy phép Microsoft Store và đánh giá trong app. |
| `tests/` | Hơn 1.100 test xUnit và FsCheck, test giao diện, cổng hiệu năng (`BFR.PerfGate`), benchmark và script ổn định (soak, chaos, tắt app giữa lúc áp dụng). |

Sơ đồ kiến trúc và bảng hiệu năng có trong [README tiếng Anh](README.md#architecture). Tài liệu chi tiết ở [`docs/`](docs/).

## Đóng góp

Mọi đóng góp đều được hoan nghênh: báo lỗi, dịch thuật, tài liệu, test và code.

1. Đọc [CONTRIBUTING.md](CONTRIBUTING.md) và [Quy tắc ứng xử](CODE_OF_CONDUCT.md).
2. Tìm issue gắn nhãn [`good first issue`](https://github.com/hoangmanhtruong-dev/fileflow-studio/labels/good%20first%20issue) hoặc [`help wanted`](https://github.com/hoangmanhtruong-dev/fileflow-studio/labels/help%20wanted).
3. Với thay đổi lớn hơn một bản sửa lỗi, hãy mở issue để bàn trước khi bắt tay làm.

Issue và PR viết bằng tiếng Việt hay tiếng Anh đều được.

Phát hiện lỗ hổng bảo mật? **Đừng** mở issue công khai. Xem [SECURITY.md](SECURITY.md).

## Quyền riêng tư

FileFlow Studio không có máy chủ, tài khoản, quảng cáo hay phân tích. Kết nối mạng duy nhất là kiểm tra cập nhật (tắt sẵn, chỉ bản portable) và tải mô hình khi bạn tự bấm tải. Chi tiết: [PRIVACY_POLICY.md](PRIVACY_POLICY.md).

## Giấy phép

Phát hành theo [Apache License 2.0](LICENSE). Xem [NOTICE](NOTICE) và [thông báo bên thứ ba](docs/THIRD_PARTY_NOTICES.md) cho các thành phần đi kèm.

Tên "FileFlow Studio" và logo không nằm trong phạm vi giấy phép. Nếu bạn phát hành bản fork, hãy dùng tên và biểu tượng khác.

<div align="center">
<sub>Làm tại Việt Nam bởi MTD Studio và <a href="https://github.com/hoangmanhtruong-dev/fileflow-studio/graphs/contributors">những người đóng góp</a>.</sub>
</div>
