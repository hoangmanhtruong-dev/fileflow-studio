# Hồ sơ Partner Center cho v3.2.0

> **Trạng thái: mới chuẩn bị trên máy. Chưa upload, chưa tạo submission, chưa gửi duyệt.**

Đây là bản **cập nhật app**. Add-on `BFR_PRO_LIFETIME`, giá, thị trường, độ tuổi và quyền của app giữ nguyên. Cách điền từng ô xem `PARTNER_CENTER_SUBMISSION_v2.0.md`; tài liệu này chỉ liệt kê phần khác.

## Làm đầu tiên: giữ tên "FileFlow Studio"

Gói mới khai `DisplayName` là **FileFlow Studio**. Store chỉ nhận gói khi tên này đã được giữ cho sản phẩm.

1. Partner Center → mở **BFR - Batch File Renamer** (đừng tạo sản phẩm mới) → **Product management → Manage app names** → **Reserve more product names** → nhập `FileFlow Studio` → Reserve.
2. Trong submission, ở **Store listings** của en-US và vi-VN, chọn tên sản phẩm **FileFlow Studio**.
3. **Giữ lại** tên cũ, đừng xoá: bản đang phát hành còn dùng tên đó.
4. Nếu tên đã có người khác giữ: dùng tạm `artifacts/BatchFileRenamer-3.2.0-ten-cu.msix` (cùng mã, tên hiển thị cũ, menu chuột phải cũ), hoặc chọn tên khác rồi sửa manifest và đóng gói lại. Tôi **chưa kiểm tra** được tên còn trống hay không.
5. Tuỳ chọn: đổi tiêu đề add-on thành `FileFlow Studio Pro` trong Store listing của add-on. **Không** đổi Product ID `BFR_PRO_LIFETIME`.

Không đổi `Identity Name` (`MTDStudio.BFR-BatchFileRenamer`): đổi nó thì Store coi là app khác, người dùng cũ không được cập nhật.

## Phải xử lý trước khi bấm Submit

1. **Chính sách quyền riêng tư đang sai về hook chuột.** `PRIVACY_POLICY.md` mục 4 và trang công khai nói chỉ khi bật "Lắc chuột" thì app mới cài hook `WH_MOUSE_LL`. Thực tế tuỳ chọn **"Giữ chuột giữa để mở Menu Tròn" mặc định BẬT** (`SettingsStore.MiddleMouseRadialEnabled = true`), nên hook được cài ngay khi cửa sổ chính mở. Chọn một trong hai:
   - sửa chính sách (cả bản trên GitHub Pages) theo đoạn gợi ý ở cuối tài liệu này; hoặc
   - đổi mặc định của tuỳ chọn thành tắt (đổi hành vi, phải build và test lại gói).
   Chính sách cũng nên nói rằng khi bạn mở Menu Tròn, app đọc danh sách tệp đang chọn trong Explorer hoặc tài liệu đang mở để chọn thao tác phù hợp (nếu mục này chưa có).
2. **Commit mã đã đóng gói.** Gói được build từ thư mục làm việc có thay đổi **chưa commit** (gỡ AI Deep OCR, đổi thư viện PDF, sửa câu chữ). Commit trước khi nộp để sau này dựng lại được đúng gói; nếu sửa thêm bất kỳ tệp mã hay manifest nào thì build lại gói và cập nhật SHA-256 bên dưới.
3. **Giấy phép bên thứ ba còn thiếu.** `docs/THIRD_PARTY_NOTICES.md` chưa nhắc ONNX Runtime, Whisper.net (và whisper.cpp), NAudio, cùng các mô hình được tải về (u2netp, isnet-general-use, ggml). Cần kiểm tra giấy phép từng mục rồi bổ sung.
4. **Cài thử gói.** Gói chưa ký nên chưa cài được trên máy này, và Windows App Certification Kit chưa chạy (cần quyền quản trị và gói cài được). Nên ký bằng chứng chỉ thử, cài lên một máy sạch rồi chạy WACK.

## Bước 0. Gói và tệp cần tải lên

| Việc | Chi tiết |
| :--- | :--- |
| Gói | `artifacts/BatchFileRenamer-3.2.0.msix` (90,8 MB, chưa ký, Store tự ký) |
| SHA-256 | `1160ACBD31225B5CFD747404BC5E97D6EB3CD96E04F37E135802BB2170FC3581` |
| Danh tính | Name `MTDStudio.BFR-BatchFileRenamer`, Publisher `CN=F6CFEAEE-C755-4C7E-BDC5-FD89DA169656`, Version `3.2.0.0`, x64. Name và Publisher trùng gói 3.1.0 |
| Quyền | Chỉ `runFullTrust`, như trước |
| Ảnh | `docs/store-assets/v3.2/01…06` (PNG 1920×1080), chú thích trong `STORE_LISTING_v3.2.md` |
| Mô tả | `docs/STORE_LISTING_v3.2.md` (vi-VN và en-US) |
| What's new | `docs/STORE_WHATS_NEW_v3.2.0.md` (en-US 992 ký tự, vi-VN 924, giới hạn 1500) |
| Privacy policy | `https://mtruongforwork.github.io/fileflow-studio/privacy.html` (mở được, nội dung khớp `docs/privacy.html`; **xem mục 1 ở trên**) |

Gói 3.2.0 lớn hơn gói 3.1.0 trong `artifacts` chủ yếu vì có thêm ONNX Runtime, Whisper và NAudio (tách nền ảnh, chuyển giọng nói thành chữ). Phiên bản đang phát hành trên Store phải nhỏ hơn `3.2.0.0`; kiểm tra ở trang Application overview.

## Bước 1. Tạo bản gửi
**Apps and games → BFR - Batch File Renamer (sau khi đổi sẽ là FileFlow Studio) → Application overview → Update.** Có bản nháp thì mở bản nháp.

## Bước 2. Những mục cần sửa

| Mục | Làm gì |
| :--- | :--- |
| Pricing and availability | Không sửa |
| Properties | Chỉ kiểm tra Privacy policy URL |
| Age ratings | Không sửa |
| Packages | Kéo `BatchFileRenamer-3.2.0.msix` vào, chờ **Validated**. Nên bật phát hành dần (ví dụ 20%) vì giao diện đổi toàn bộ |
| Store listings, en-US và vi-VN | Dán Description, Short description, Search terms, Product features từ `STORE_LISTING_v3.2.md`; dán What's new; **thay toàn bộ ảnh cũ** bằng 6 ảnh v3.2 theo thứ tự 01 → 06 kèm chú thích |
| Submission options | Dán khối "Notes for certification" bên dưới |

Tên Store, tên trong app và ảnh chụp giờ cùng là **FileFlow Studio**. Mô tả và What's new có nhắc tên cũ để người dùng nhận ra.

## Bước 3. Notes for certification (dán nguyên khối)

```text
FileFlow Studio 3.2.0 (previously listed as BFR - Batch File Renamer) is an update of the same product: a new name, a redesigned interface and bug fixes. No new restricted capabilities, add-ons or price changes. Existing lifetime Pro owners keep Pro.

runFullTrust: this packaged WPF desktop app reads and renames the files and folders the user chooses, processes PDF, Office and image files locally, registers a File Explorer context menu, and ships the bfr.exe command line tool. It runs as a standard user and never requests administrator rights.

Global mouse hook: the app uses a low-level mouse hook (WH_MOUSE_LL) for two features. (1) "Hold the middle mouse button to open the radial menu" is ON by default and can be turned off in Settings > Radial menu. (2) "Shake the mouse while dragging files to open Shelf" is OFF by default. The hook only evaluates mouse button state and pointer position in memory; nothing is recorded or sent. It is removed when both options are off or the app exits. No keyboard hook is installed; optional global shortcuts use RegisterHotKey and are off by default. When the radial menu is opened, the app reads which files are selected or which document is active, only to choose matching actions.

Network: user files and file names are never uploaded and there is no telemetry. Licensing and purchase use Microsoft Store APIs. Only if the user chooses to download a background removal or transcription model, model files are downloaded from GitHub or Hugging Face; processing stays on the device. The GitHub update check is disabled in the Store package.

To test: open the app, drop a few test files on the Rename page, pick a preset, Apply, then Undo. PDF tools are in the sidebar. No sign-in is required.
```

## Bước 4. Nộp
Chỉ bấm **Submit for certification** sau khi xong phần "Phải xử lý trước". Không cần nộp add-on.

## Bước 5. Sau khi lên Store
1. Cập nhật app từ Store, mở thử Trang chủ, Đổi tên (áp dụng rồi hoàn tác trên tệp thử), PDF Studio, Cài đặt.
2. Mở hộp thoại Nâng cấp và kiểm tra hộp thoại mua của Microsoft Store hiện đúng; tài khoản đã có Pro phải được nhận Pro.
3. Thử menu chuột phải Explorer và Menu Tròn.

## Đoạn gợi ý cho chính sách quyền riêng tư, mục 4

**vi-VN:** BFR dùng một hook chuột toàn hệ thống của Windows (`WH_MOUSE_LL`) cho hai tính năng: *giữ chuột giữa để mở Menu Tròn* (**mặc định bật**, tắt được trong Cài đặt → Menu tròn) và *lắc chuột khi kéo tệp để mở Shelf* (mặc định tắt). Hook chỉ xét trạng thái nút chuột và vị trí con trỏ ngay trong bộ nhớ; không ghi, không lưu, không gửi đi. Hook được gỡ khi cả hai tính năng đều tắt hoặc khi thoát ứng dụng. Khi bạn mở Menu Tròn, BFR đọc tệp đang chọn hoặc tài liệu đang mở chỉ để chọn thao tác phù hợp; thông tin này không rời khỏi thiết bị.

**en-US:** BFR uses a Windows low-level mouse hook (`WH_MOUSE_LL`) for two features: *hold the middle mouse button to open the radial menu* (**on by default**, can be turned off in Settings → Radial menu) and *shake while dragging files to open Shelf* (off by default). The hook only evaluates mouse button state and pointer position in memory; nothing is recorded, stored or transmitted. It is removed when both features are off or when the app exits. When you open the radial menu, BFR reads the selected files or the active document only to choose matching actions; this information never leaves your device.

## Đã kiểm trên máy (26/11/2026)
- Mã đưa vào gói: build sạch 0 cảnh báo; toàn bộ test đạt (Core 867, Presentation 455, Documents 408, CLI 17, PropertyTests 18, Media 16, Shell 14, 134 test giao diện không điều khiển chuột/phím).
- Probe trên bản Debug (đổi tên, hoàn tác, lưu PDF, công cụ, thư viện): đạt.
- Chạy tệp exe trong thư mục dàn gói (chưa cài MSIX): mở nhiều lần cùng lúc, chaos 4 phút, soak 3 phút, tải 100.000 tệp, tắt app giữa lúc đổi tên 5 vòng đều đạt. Đổi giao diện 100 lần không lỗi thao tác, nhưng quá ít mẫu để đánh giá rò rỉ.
- Duyệt trang trên bản Release dừng ở trang Theo dõi vì hộp mời nâng cấp của bản Free (script này cần tier Pro, chỉ ép được ở bản Debug). Lượt đó có ghi một lần giao diện không phản hồi 6,4 giây lúc mới khởi động; không lặp lại ở các bài sau, nguyên nhân chưa xác định.

Sau khi đổi tên hiển thị thành FileFlow Studio: build sạch và chạy lại toàn bộ các bộ test ở trên (đều đạt), đóng gói lại; trên exe trong thư mục dàn gói mới, mở nhiều lần cùng lúc, tắt app giữa lúc đổi tên 4 vòng và chaos 3 phút đều đạt. Các probe, soak và tải 100.000 tệp không chạy lại. Mục menu chuột phải tên mới chưa được xem trong Explorer (cần cài gói).

## Chưa kiểm chứng
- Gói chưa được cài từ MSIX; WACK chưa chạy; luồng mua Pro qua Store chưa chạy.
- Narrator và chế độ tương phản cao thật của Windows chưa thử.
- Tôi không truy cập được tài khoản Partner Center, nên tên mục và giá trị ở trên dựa trên tài liệu trong repo, không phải trạng thái thật của hồ sơ. Phiên bản đang phát hành cũng chưa xác minh.
- Các câu quảng cáo tính năng trong mô tả được giữ từ bản 3.0; tôi chưa kiểm lại từng câu.
