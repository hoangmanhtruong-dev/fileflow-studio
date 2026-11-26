# Hồ sơ Partner Center cho v3.2.0

> **Trạng thái: mới chuẩn bị trên máy. Chưa upload, chưa tạo submission, chưa gửi duyệt.**

> **Dùng nhanh:** mở `docs/store-submission/index.html` bằng trình duyệt. Mọi ô cần dán đều có nút Copy. Trang đó được sinh từ các tài liệu này bằng `python -X utf8 packaging/make-store-kit.py`.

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

1. **Đăng chính sách quyền riêng tư mới.** `PRIVACY_POLICY.md` và `docs/privacy.html` đã viết lại theo đúng hành vi của mã (hook chuột mặc định bật cho Menu Tròn, nhận diện tệp đang chọn, clipboard, tải mô hình, dùng thử và khoá kích hoạt). Trang công khai **vẫn là bản cũ**: chép `docs/privacy.html` lên nơi đang đặt trang, rồi mở bằng cửa sổ ẩn danh, thấy ngày 26/11/2026.
2. **Cài thử gói.** Đã ký thử gói `artifacts/BatchFileRenamer-3.2.0.msix` kèm chứng chỉ `artifacts/FileFlowStudio-3.2.0-Test.cer` (Thumbprint `04FEF8BFE287910D06712269E6DA57CB1038D40D`). Cài `.cer` vào `LocalMachine\TrustedPeople`, cài MSIX để kiểm tra logo mới ở Start menu, thanh tác vụ, mục menu chuột phải Explorer và chạy Windows App Certification Kit (WACK).
3. ~~**Giấy phép bên thứ ba còn thiếu.**~~ **Đã bổ sung** vào `docs/THIRD_PARTY_NOTICES.md` (ONNX Runtime, Whisper.net/whisper.cpp, NAudio, WPF-UI, MetadataExtractor và các mô hình tải theo yêu cầu u2netp, isnet-general-use, ggml).
4. **Commit mã trước khi nộp** nếu còn thay đổi chưa commit, để dựng lại được đúng gói. Sửa mã hay manifest thì phải đóng gói lại và chạy lại `make-store-kit.py`.

## Bước 0. Gói và tệp cần tải lên

| Việc | Chi tiết |
| :--- | :--- |
| Gói | `artifacts/BatchFileRenamer-3.2.0.msix` (90,3 MB, ký thử nội bộ bằng cert test; Store sẽ tự ký lại khi phát hành) |
| SHA-256 | `2001EED2817D07C0585034F6CC9B042778B78A05B0C964D0FEF6F9E39737E625` |
| Danh tính | Name `MTDStudio.BFR-BatchFileRenamer`, Publisher `CN=F6CFEAEE-C755-4C7E-BDC5-FD89DA169656`, Version `3.2.0.0`, x64. Name và Publisher trùng gói 3.1.0 |
| Quyền | Chỉ `runFullTrust`, như trước |
| Ảnh | en-US: `docs/store-assets/v3.2/01…06`; vi-VN: `docs/store-assets/v3.2/vi/01…06` (PNG 1920×1080), chú thích trong `STORE_LISTING_v3.2.md` |
| Logo Store (mới) | `packaging/msix/StoreListingAssets/`: `AppTile_300x300`, `AppTile_150x150`, `AppTile_71x71`, `BoxArt_1080x1080`, `PosterArt_720x1080` |
| Icon add-on (mới, nhãn PRO) | `packaging/msix/Assets/addon_pro_300x300.png`. Tệp `addon_pro_3d_300x300.png` là hình cũ, không dùng |
| Mô tả | `docs/STORE_LISTING_v3.2.md` (vi-VN và en-US) |
| What's new | `docs/STORE_WHATS_NEW_v3.2.0.md` (en-US 992 ký tự, vi-VN 924, giới hạn 1500) |
| Privacy policy | `https://mtruongforwork.github.io/fileflow-studio/privacy.html` (**phải đăng bản mới trước**, xem mục 1 ở trên) |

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
| Add-on `BFR_PRO_LIFETIME` | Update Store listing: tiêu đề `FileFlow Studio Pro`, mô tả (có trong trang copy), icon PRO mới. Không đổi Product ID, loại Durable và giá. Gửi cùng đợt với app |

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
Chỉ bấm **Submit for certification** sau khi xong phần "Phải xử lý trước". Nếu đã sửa add-on thì nộp cả add-on.

## Bước 5. Sau khi lên Store
1. Cập nhật app từ Store, mở thử Trang chủ, Đổi tên (áp dụng rồi hoàn tác trên tệp thử), PDF Studio, Cài đặt.
2. Mở hộp thoại Nâng cấp và kiểm tra hộp thoại mua của Microsoft Store hiện đúng; tài khoản đã có Pro phải được nhận Pro.
3. Thử menu chuột phải Explorer và Menu Tròn.

## Đã kiểm trên máy (26/11/2026)
- Mã đưa vào gói: build sạch 0 cảnh báo; toàn bộ test đạt (Core 867, Presentation 455, Documents 408, CLI 17, PropertyTests 18, Media 16, Shell 14, 134 test giao diện không điều khiển chuột/phím).
- Probe trên bản Debug (đổi tên, hoàn tác, lưu PDF, công cụ, thư viện): đạt.
- Chạy tệp exe trong thư mục dàn gói (chưa cài MSIX): mở nhiều lần cùng lúc, chaos 4 phút, soak 3 phút, tải 100.000 tệp, tắt app giữa lúc đổi tên 5 vòng đều đạt. Đổi giao diện 100 lần không lỗi thao tác, nhưng quá ít mẫu để đánh giá rò rỉ.
- Duyệt trang trên bản Release dừng ở trang Theo dõi vì hộp mời nâng cấp của bản Free (script này cần tier Pro, chỉ ép được ở bản Debug). Lượt đó có ghi một lần giao diện không phản hồi 6,4 giây lúc mới khởi động; không lặp lại ở các bài sau, nguyên nhân chưa xác định.

Sau khi đổi tên hiển thị thành FileFlow Studio: build sạch và chạy lại toàn bộ các bộ test ở trên (đều đạt), đóng gói lại; trên exe trong thư mục dàn gói mới, mở nhiều lần cùng lúc, tắt app giữa lúc đổi tên 4 vòng và chaos 3 phút đều đạt. Các probe, soak và tải 100.000 tệp không chạy lại. Mục menu chuột phải tên mới chưa được xem trong Explorer (cần cài gói).

Sau khi thay logo (biểu tượng ứng dụng và hình trong gói): build sạch; test giao diện 134/134, Core 867, Presentation 455 đạt (một phép đo thời gian ở Presentation rớt 1 lượt lúc máy bận, 3 lượt chạy lại đều đạt). Đóng gói lại; hình trong gói khớp logo mới. Trên exe trong thư mục dàn gói: chaos 2,5 phút và tắt app giữa lúc đổi tên 3 vòng đạt. Mở nhiều lần cùng lúc: lượt đầu nhận đủ 20/20 tệp nhưng mất 34,8 giây, vượt ngưỡng 30 giây của script; 3 lượt chạy lại đạt (3–11 giây). Bộ ảnh Store (en, vi) chụp lại bằng mã này, phép kiểm tự động không báo gì.

Cập nhật kiểm thử (27/11/2026) sau khi bổ sung `THIRD_PARTY_NOTICES.md` và cập nhật `DefaultUpdateFeedUrl` sang `mtruongforwork/fileflow-studio`:
- **Soak 20 phút (`artifacts/stability-v3.2/soak/soak-report.md`):** **PASS** — 50 mẫu, 235 thao tác, 9 vòng Áp dụng/Hoàn tác toàn vẹn, 3 lần đổi giao diện; độ trễ UIA p50 `0 ms`, p95 `1 ms`, tối đa `3 ms`; Private MB `237,5 -> 315,4 MB` (đỉnh `341,8 MB`, GC thu hồi tốt); Handles ổn định `584 -> 590`.
- **Tải 100.000 tệp (`artifacts/stability-v3.2/load/load-report.md`):** nạp 100.000 tệp đạt **5 s**, Private Bytes đỉnh **625,7 MB**, thoát app `0,3 s` mã `0`; điểm trừ duy nhất là thao tác sắp xếp 100.000 dòng mất `6,2–6,3 s` (vượt ngưỡng `5 s` của script, watchdog ghi 1 cảnh báo `5,1 s` rồi hồi phục ngay).

## Chưa kiểm chứng
- Gói chưa được cài từ MSIX; WACK chưa chạy; luồng mua Pro qua Store chưa chạy.
- Narrator và chế độ tương phản cao thật của Windows chưa thử.
- Tôi không truy cập được tài khoản Partner Center, nên tên mục và giá trị ở trên dựa trên tài liệu trong repo, không phải trạng thái thật của hồ sơ. Phiên bản đang phát hành cũng chưa xác minh.
- Các câu quảng cáo tính năng trong mô tả được giữ từ bản 3.0; tôi chưa kiểm lại từng câu.
