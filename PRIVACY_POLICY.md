# CHÍNH SÁCH QUYỀN RIÊNG TƯ / PRIVACY POLICY

**Ngày có hiệu lực / Effective Date:** 26/11/2026
**Ứng dụng / Application:** FileFlow Studio (trước đây là / formerly BFR - Batch File Renamer)
**Nhà phát triển / Developer:** MTD Studio

> Bản HTML công khai: [https://hoangmanhtruong-dev.github.io/fileflow-studio/privacy.html](https://hoangmanhtruong-dev.github.io/fileflow-studio/privacy.html).

---

## Tiếng Việt

### 1. Phạm vi và nguyên tắc

FileFlow Studio (trước đây là BFR - Batch File Renamer) là công cụ Windows để đổi tên hàng loạt và xử lý tệp, PDF, tài liệu, ảnh và âm thanh. Tệp của bạn được **xử lý trên thiết bị**. Ứng dụng không có máy chủ riêng, không có tài khoản người dùng, không có SDK quảng cáo hay phân tích, không gửi số liệu sử dụng và không bán dữ liệu.

### 2. Dữ liệu hệ thống tệp

- **Tên tệp, đường dẫn và nội dung:** chỉ được đọc khi bạn chọn tệp hoặc thư mục, kéo thả, dán, mở từ menu chuột phải File Explorer, dùng Menu Tròn (mục 5) hoặc bật Theo dõi thư mục cho một thư mục bạn chỉ định.
- **Siêu dữ liệu ảnh và tài liệu** (ví dụ ngày chụp) chỉ được đọc cục bộ cho quy tắc hoặc công cụ bạn dùng.
- **Nhật ký hoàn tác và lịch sử** lưu tại `%LocalAppData%\BatchFileRenamer`. Chúng tự bị xoá sau thời hạn bạn chọn trong Cài đặt (7, 30, 90 hoặc 365 ngày; mặc định 30 ngày). Nút **Xoá lịch sử và dữ liệu hoàn tác ngay** xoá toàn bộ lịch sử, nhật ký, nhật ký Theo dõi thư mục và tệp tạm; sau đó không hoàn tác được các lần đổi tên cũ.
- **Nhật ký lỗi** (nếu có) chỉ ghi trên máy, đường dẫn tệp đã được che.
- **Tệp tạm:** danh sách tệp do menu Explorer tạo trong `%TEMP%\BatchFileRenamer\shell` được xoá ngay sau khi đọc. Khi một tài liệu đang bị chương trình khác khoá, ứng dụng có thể tạo bản sao tạm trong `%TEMP%\BatchFileRenamer\snapshots` để đọc. Các tệp này không được gửi đi đâu.

### 3. Giao tiếp giữa các tiến trình

Named Pipe và Mutex cục bộ chỉ dùng để chuyển danh sách tệp từ lần mở sau sang cửa sổ đang chạy, trong phiên đăng nhập hiện tại. Kênh này không mở ra mạng.

### 4. Theo dõi chuột

Ứng dụng dùng một hook chuột toàn hệ thống của Windows (`WH_MOUSE_LL`) cho hai tính năng:

- **Giữ chuột giữa để mở Menu Tròn — mặc định BẬT.** Tắt trong Cài đặt → Menu tròn.
- **Lắc chuột khi đang kéo tệp để mở Khay tệp — mặc định TẮT.** Thao tác bắt đầu trong cửa sổ của ứng dụng được bỏ qua.

Hook chỉ xét trạng thái nút chuột và vị trí con trỏ ngay trong bộ nhớ. Ứng dụng **không ghi, không lưu và không gửi** thao tác chuột. Hook được gỡ khi cả hai tính năng đều tắt hoặc khi thoát ứng dụng. Ứng dụng **không cài hook bàn phím**.

### 5. Menu Tròn và việc nhận diện tệp đang chọn

Khi bạn mở Menu Tròn (giữ chuột giữa, phím tắt bạn bật, nút tròn nổi hoặc từ ứng dụng), ứng dụng đọc ngay lúc đó các nguồn sau, chỉ để gợi ý thao tác phù hợp:

- tệp đang chọn trong File Explorer hoặc trên Desktop;
- tên cửa sổ và tiến trình đang ở phía trước;
- đường dẫn tài liệu đang mở trong Word, Excel hoặc PowerPoint;
- với trình duyệt hoặc trình đọc PDF: địa chỉ tệp trên máy (`file:///`) ở thanh địa chỉ, hoặc tên cửa sổ đối chiếu với danh sách tệp gần đây của Windows. Địa chỉ trang web không được dùng;
- danh sách tệp gần đây của Windows (để gợi ý nhanh);
- danh sách tệp đang có trong clipboard.

Thông tin này không được gửi ra khỏi thiết bị và việc nhận diện không ghi đè clipboard. Nút tròn nổi mặc định bật và tắt được trong Cài đặt.

### 6. Clipboard và phím tắt toàn cục

- Ngoài Menu Tròn, clipboard chỉ được đọc khi bạn dán tệp hoặc nhập danh sách, preset từ clipboard.
- Phím tắt toàn cục (mở Khay tệp, mở Menu Tròn) **mặc định tắt**. Khi bật, ứng dụng đăng ký đúng tổ hợp bạn chọn bằng `RegisterHotKey`; Windows chỉ báo khi tổ hợp đó được nhấn.

### 7. Chạy nền và khởi động cùng Windows

Cả hai **mặc định tắt**. Chạy nền chỉ ẩn cửa sổ xuống khay hệ thống. Bản Microsoft Store dùng tác vụ khởi động của Windows (`StartupTask`); bản portable ghi một mục vào khoá `Run` của tài khoản hiện tại. Cài đặt lưu trong `%LocalAppData%\BatchFileRenamer\settings.json`.

### 8. OCR và công cụ media

Nhận diện chữ dùng Windows OCR trên thiết bị. Tách nền ảnh và chuyển giọng nói thành chữ chạy trên thiết bị bằng mô hình mà **bạn chọn tải**. Khi tải, ứng dụng lấy tệp mô hình từ GitHub hoặc Hugging Face; như mọi lượt tải, máy chủ đó nhận địa chỉ IP và thông tin yêu cầu thông thường, theo chính sách riêng của họ. **Ảnh, âm thanh và tài liệu của bạn không được tải lên.**

### 9. Quyền thực thi

Gói MSIX khai báo `runFullTrust` để đổi tên và xử lý tệp trên đĩa, tích hợp menu File Explorer và dòng lệnh `bfr`. Ứng dụng chạy với quyền người dùng thông thường và không yêu cầu quyền Quản trị viên.

### 10. Gói Pro, mua trong ứng dụng và dùng thử

- Khi kiểm tra hoặc mua **Pro (mua một lần)**, ứng dụng dùng API `Windows.Services.Store`. Chỉ mã sản phẩm add-on và phiên đăng nhập Store do Windows quản lý được dùng; tên tệp và nội dung không được gửi. Microsoft Store xử lý thanh toán; ứng dụng không nhận thông tin thẻ.
- Trạng thái giấy phép, thời gian dùng thử và khoá kích hoạt (nếu bạn nhập) được lưu trên máy. Khi ngoại tuyến, ứng dụng dùng giấy phép đã lưu.
- Bản portable (ZIP) không dùng mua hàng qua Store.

### 11. Kiểm tra cập nhật (chỉ bản portable)

**Mặc định tắt.** Khi bạn bật hoặc bấm kiểm tra, ứng dụng gọi một URL công khai (mặc định là API bản phát hành mới nhất của GitHub) để đọc số phiên bản, không kèm tệp hay thông tin cá nhân. Bản cài từ Microsoft Store do Store cập nhật và không dùng chức năng này.

### 12. Lưu trữ và lựa chọn của bạn

Dữ liệu ứng dụng nằm trên máy bạn. Gỡ ứng dụng có thể không xoá dữ liệu trong `%LocalAppData%\BatchFileRenamer`; hãy dùng nút xoá trong Cài đặt trước khi gỡ hoặc xoá thư mục đó.

### 13. Trẻ em

Ứng dụng không hướng tới trẻ em và không cố ý thu thập dữ liệu của trẻ em.

### 14. Thay đổi chính sách

Bản mới được công bố tại trang này kèm ngày có hiệu lực mới.

### 15. Liên hệ

Câu hỏi về quyền riêng tư: mở issue tại https://github.com/hoangmanhtruong-dev/fileflow-studio/issues hoặc dùng địa chỉ liên hệ trên trang Store của ứng dụng.

---

## English

### 1. Scope and principles

FileFlow Studio (formerly BFR - Batch File Renamer) is a Windows tool for batch renaming and for working with files, PDFs, documents, images and audio. Your files are **processed on your device**. The app has no servers of its own, no user accounts, no advertising or analytics SDKs, sends no usage data and never sells data.

### 2. File system data

- **File names, paths and contents** are read only when you select files or folders, drag and drop or paste them, open them from the File Explorer context menu, use the radial menu (section 5), or turn on folder watching for a folder you choose.
- **Photo and document metadata** (such as capture date) is read locally, only for the rule or tool you use.
- **Undo journals and history** are stored in `%LocalAppData%\BatchFileRenamer`. They are deleted automatically after the retention period you choose in Settings (7, 30, 90 or 365 days; default 30). **Clear history and undo data now** deletes all history, journals, watch-folder logs and temporary files; earlier renames can no longer be undone.
- **Crash reports** (if any) are written only on your device, with file paths redacted.
- **Temporary files:** file lists created by the Explorer menu in `%TEMP%\BatchFileRenamer\shell` are deleted right after they are read. When a document is locked by another program, the app may make a temporary copy in `%TEMP%\BatchFileRenamer\snapshots` to read it. These files are never sent anywhere.

### 3. Inter-process communication

A local named pipe and mutex are used only to pass file lists from a later launch to the running window, within your user session. They are not exposed to the network.

### 4. Mouse monitoring

The app uses a Windows system-wide mouse hook (`WH_MOUSE_LL`) for two features:

- **Hold the middle mouse button to open the radial menu — ON by default.** Turn it off in Settings → Radial menu.
- **Shake the mouse while dragging files to open Shelf — OFF by default.** Gestures that start inside the app’s windows are ignored.

The hook only evaluates mouse button state and pointer position in memory. The app **never records, stores or transmits** your mouse activity. The hook is removed when both features are off or when the app exits. The app **installs no keyboard hook**.

### 5. Radial menu and detecting the selected files

When you open the radial menu (middle-button hold, a shortcut you enabled, the floating button, or from the app), the app reads the following at that moment, only to offer matching actions:

- the files selected in File Explorer or on the Desktop;
- the title and process of the window in front;
- the path of the document open in Word, Excel or PowerPoint;
- for browsers and PDF readers: a local file address (`file:///`) in the address bar, or the window title matched against the Windows recent files list. Web addresses are not used;
- the Windows recent files list (for quick picks);
- a file list currently on the clipboard.

None of this leaves your device, and detection never overwrites the clipboard. The floating button is on by default and can be turned off in Settings.

### 6. Clipboard and global shortcuts

- Outside the radial menu, the clipboard is read only when you paste files or import a list or preset from it.
- Global shortcuts (open Shelf, open the radial menu) are **off by default**. When enabled, the app registers exactly the combination you choose with `RegisterHotKey`; Windows notifies it only when that combination is pressed.

### 7. Background mode and start with Windows

Both are **off by default**. Background mode only hides the window to the system tray. The Microsoft Store build uses a Windows startup task (`StartupTask`); the portable build writes an entry under the current user’s `Run` key. Settings are stored in `%LocalAppData%\BatchFileRenamer\settings.json`.

### 8. OCR and media tools

Text recognition uses Windows OCR on your device. Background removal and transcription run on your device with models **you choose to download**. For a download, the app fetches model files from GitHub or Hugging Face; as with any download, that server receives your IP address and ordinary request information under its own policy. **Your images, audio and documents are not uploaded.**

### 9. Permissions

The MSIX package declares `runFullTrust` to rename and process files on disk, integrate with the File Explorer menu and provide the `bfr` command line tool. The app runs as a standard user and never requests administrator rights.

### 10. Pro, in-app purchase and trial

- To check or buy **Pro (one-time purchase)**, the app uses the `Windows.Services.Store` API. Only the add-on product ID and the Store session managed by Windows are involved; file names and contents are not sent. Microsoft Store handles payment; the app never sees card details.
- License state, trial dates and an activation key (if you enter one) are stored on your device. Offline, the app uses the stored license.
- The portable (ZIP) build does not use Store purchases.

### 11. Update check (portable build only)

**Off by default.** When you enable it or press the check button, the app calls a public URL (by default the GitHub latest-release API) to read a version number, without files or personal information. The Microsoft Store build is updated by the Store and does not use this feature.

### 12. Retention and your choices

App data stays on your device. Uninstalling may not remove data in `%LocalAppData%\BatchFileRenamer`; use the clear button in Settings before uninstalling, or delete that folder.

### 13. Children

The app is not directed at children and does not knowingly collect children’s data.

### 14. Changes

A new version will be published on this page with a new effective date.

### 15. Contact

Privacy questions: open an issue at https://github.com/hoangmanhtruong-dev/fileflow-studio/issues or use the contact address on the app’s Store listing.
