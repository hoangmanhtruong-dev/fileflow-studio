"""Sinh trang "copy sẵn" cho Partner Center từ các tệp hồ sơ trong docs/.

Chạy:  python -X utf8 packaging/make-store-kit.py
Kết quả: docs/store-submission/index.html (mở bằng trình duyệt, mỗi ô có nút Copy).
Nội dung chỉ lấy từ các tệp nguồn; sửa tệp nguồn rồi chạy lại, đừng sửa tay tệp HTML.
"""
import hashlib
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'docs' / 'store-submission' / 'index.html'
PRIVACY_URL = 'https://mtruongforwork.github.io/fileflow-studio/privacy.html'
ISSUES_URL = 'https://github.com/mtruongforwork/BFR-MTD-Studio/issues'
SITE_URL = 'https://github.com/mtruongforwork/BFR-MTD-Studio'


def read(rel):
    return (ROOT / rel).read_text(encoding='utf-8-sig').replace('\r\n', '\n')


listing = read('docs/STORE_LISTING_v3.2.md')
whats_new = read('docs/STORE_WHATS_NEW_v3.2.0.md')
guide = read('docs/PARTNER_CENTER_SUBMISSION_v3.2.md')


def plain(text):
    """Partner Center nhận chữ thuần: bỏ dấu in đậm và mã của Markdown."""
    return re.sub(r'`([^`]*)`', r'\1', text.replace('**', '')).strip()


def between(text, start, end):
    i = text.index(start) + len(start)
    return text[i:text.index(end, i)].strip()


def one_line(section, *labels):
    for label in labels:
        match = re.search(r'\*\*' + re.escape(label) + r'[^\n]*?\*\*\s*\n?([^\n]+)', section)
        if match:
            return plain(match.group(1))
    raise SystemExit('Không thấy ' + labels[0])


vi = listing[listing.index('## Tiếng Việt'):listing.index('## English')]
en = listing[listing.index('## English'):]


def captions(column):
    rows = re.findall(r'^\| (0\d-[a-z0-9-]+) \| ([^|]+) \| ([^|]+) \|', listing, re.M)
    return [(name, plain(a if column == 'en' else b)) for name, a, b in rows]


LANGS = {
    'en-US': dict(
        short=one_line(en, 'Short description'),
        description=plain(between(en, '**Description:**', '**Search terms')),
        terms=[t.strip() for t in re.search(r'\*\*Search terms[^\n]*?\*\*\s*([^\n]+)', en).group(1).split(',')],
        features=[plain(x) for x in between(en, '**Product features (one per line, max 20):**', '\n---').split('\n') if x.strip()],
        whats_new=between(whats_new, '## en-US', '## vi-VN'),
        captions=captions('en'),
        shots='docs/store-assets/v3.2',
        addon_title='FileFlow Studio Pro',
        addon_short='One-time purchase: unlimited PDF, OCR and batch processing, PDF passwords and watermarks, Office conversion, workflows, watch folders and the bfr command line.',
        addon_long='FileFlow Studio Pro is a one-time purchase that removes the Free limits:\n'
                   '• PDF organize, split and merge without the 50-page / 3-file limit; PDF compare beyond 5 pages\n'
                   '• PDF passwords, watermarks and page numbers\n'
                   '• Offline OCR beyond 3 pages; PDF to Word/Markdown and XLSX to JSON\n'
                   '• Batch PDF and document processing\n'
                   '• Unlimited rename rules, presets, folder depth and Shelf files\n'
                   '• Capture date from EXIF and media, undo history kept up to 30 days\n'
                   '• CSV/JSON reports, workflows, watch folders and the bfr command line',
    ),
    'vi-VN': dict(
        short=one_line(vi, 'Mô tả ngắn'),
        description=plain(between(vi, '**Mô tả chi tiết:**', '**Từ khóa')),
        terms=[t.strip() for t in re.search(r'\*\*Từ khóa[^\n]*?\*\*\s*([^\n]+)', vi).group(1).split(',')],
        features=[plain(x) for x in between(vi, '**Product features (mỗi dòng một ý, tối đa 20):**', '\n---').split('\n') if x.strip()],
        whats_new=whats_new[whats_new.index('## vi-VN') + len('## vi-VN'):].strip(),
        captions=captions('vi'),
        shots='docs/store-assets/v3.2/vi',
        addon_title='FileFlow Studio Pro',
        addon_short='Mua một lần: xử lý PDF, OCR và hàng loạt không giới hạn, mật khẩu và hình mờ PDF, chuyển đổi Office, Workflow, Theo dõi thư mục và dòng lệnh bfr.',
        addon_long='FileFlow Studio Pro mua một lần, bỏ các giới hạn của bản Free:\n'
                   '• Sắp xếp, tách, gộp PDF không còn giới hạn 50 trang / 3 tệp; so sánh PDF quá 5 trang\n'
                   '• Mật khẩu, hình mờ và số trang cho PDF\n'
                   '• OCR ngoại tuyến quá 3 trang; PDF sang Word/Markdown và XLSX sang JSON\n'
                   '• Xử lý PDF và tài liệu hàng loạt\n'
                   '• Không giới hạn quy tắc đổi tên, preset, độ sâu thư mục và tệp trong Khay\n'
                   '• Ngày chụp từ EXIF và media, lịch sử hoàn tác giữ tới 30 ngày\n'
                   '• Báo cáo CSV/JSON, Workflow, Theo dõi thư mục và dòng lệnh bfr',
    ),
}

NOTES = between(guide, '```text\n', '```')
PACKAGE = ROOT / 'artifacts' / 'BatchFileRenamer-3.2.0.msix'
SHA = hashlib.sha256(PACKAGE.read_bytes()).hexdigest().upper() if PACKAGE.exists() else '(chưa có gói)'

# ---- kiểm giới hạn của Partner Center trước khi xuất
problems = []


def limit(name, value, maximum):
    if len(value) > maximum:
        problems.append(f'{name}: {len(value)} > {maximum}')


for code, d in LANGS.items():
    limit(code + ' mô tả ngắn', d['short'], 200)
    limit(code + ' mô tả', d['description'], 10000)
    limit(code + " what's new", d['whats_new'], 1500)
    limit(code + ' add-on mô tả', d['addon_short'], 200)
    for i, f in enumerate(d['features']):
        limit(f'{code} tính năng {i + 1}', f, 200)
    if len(d['features']) > 20:
        problems.append(code + ': quá 20 tính năng')
    if len(d['terms']) > 7 or sum(len(t.split()) for t in d['terms']) > 21:
        problems.append(code + ': quá giới hạn từ khoá')
    for t in d['terms']:
        limit(code + ' từ khoá', t, 30)
    if len(d['captions']) != 6:
        problems.append(f"{code}: có {len(d['captions'])} chú thích, cần 6")
    for name, text in d['captions']:
        limit(f'{code} chú thích {name}', text, 200)
        if not (ROOT / d['shots'] / f'{name}.png').exists():
            problems.append(f"thiếu ảnh {d['shots']}/{name}.png")
limit('notes for certification', NOTES, 2000)
if problems:
    raise SystemExit('\n'.join(problems))

# ---- dựng HTML
counter = [0]


def box(label, value, hint=''):
    counter[0] += 1
    rows = min(18, max(1, value.count('\n') + 1 + len(value) // 95))
    meta = f'{len(value)} ký tự' + (f' · {hint}' if hint else '')
    return (f'<div class="field"><div class="bar"><b>{html.escape(label)}</b><span>{html.escape(meta)}</span>'
            f'<button type="button" data-for="f{counter[0]}">Copy</button></div>'
            f'<textarea id="f{counter[0]}" rows="{rows}" readonly>{html.escape(value)}</textarea></div>')


def image(rel, caption=''):
    path = '../../' + rel
    note = f'<figcaption>{html.escape(caption)}</figcaption>' if caption else ''
    return f'<figure><a href="{path}" target="_blank"><img loading="lazy" src="{path}" alt=""></a><code>{html.escape(rel)}</code>{note}</figure>'


def language(code):
    d = LANGS[code]
    parts = [f'<h3 id="{code}">{code}</h3>',
             box('Product name', 'FileFlow Studio', 'chọn trong danh sách tên đã giữ'),
             box('Description', d['description'], 'tối đa 10000'),
             box("What's new in this version", d['whats_new'], 'tối đa 1500'),
             box('Product features — dán TỪNG dòng vào một ô', '\n'.join(d['features']), f"{len(d['features'])}/20 dòng")]
    parts.append('<details><summary>Copy từng tính năng một</summary>' +
                 ''.join(box(f'Tính năng {i + 1}', f) for i, f in enumerate(d['features'])) + '</details>')
    parts.append(box('Short description', d['short'], 'tối đa 200'))
    parts.append('<p class="label">Search terms (mỗi ô một cụm)</p><div class="grid">' +
                 ''.join(box(f'Từ khoá {i + 1}', t) for i, t in enumerate(d['terms'])) + '</div>')
    parts.append(box('Copyright and trademark info', '© 2026 MTD Studio'))
    parts.append(box('Developed by', 'MTD Studio'))
    parts.append(f'<p class="label">Screenshots — xoá hết ảnh cũ rồi tải 6 ảnh này theo thứ tự (thư mục <code>{d["shots"]}</code>)</p>')
    for name, text in d['captions']:
        parts.append('<div class="shot">' + image(f"{d['shots']}/{name}.png") + box('Chú thích ' + name, text) + '</div>')
    return '\n'.join(parts)


logos = [
    ('packaging/msix/StoreListingAssets/AppTile_300x300.png', 'Store logo 1:1 (300×300)'),
    ('packaging/msix/StoreListingAssets/AppTile_150x150.png', '150×150'),
    ('packaging/msix/StoreListingAssets/AppTile_71x71.png', '71×71'),
    ('packaging/msix/StoreListingAssets/BoxArt_1080x1080.png', 'Box art 1:1 (1080×1080)'),
    ('packaging/msix/StoreListingAssets/PosterArt_720x1080.png', 'Poster art 2:3 (720×1080)'),
]

addon = ''.join(
    f'<h3>{code}</h3>' + box('Title', d['addon_title']) + box('Description', d['addon_short'], 'ô ngắn, tối đa 200')
    + box('Bản dài (chỉ dùng nếu ô cho phép dài hơn)', d['addon_long']) for code, d in LANGS.items())

page = f'''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark"><title>Hồ sơ Store 3.2.0 — FileFlow Studio</title>
<style>
:root {{ --bg:#f5f6f8; --card:#fff; --text:#16202c; --muted:#5b6877; --line:#d7dee7; --accent:#006adc; --warn:#fff4d6; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg:#101419; --card:#19202a; --text:#e8eef6; --muted:#9fadbd; --line:#2c3947; --accent:#4da3ff; --warn:#3a3013; }} }}
body {{ margin:0; padding:20px 16px 80px; background:var(--bg); color:var(--text); font:15px/1.55 "Segoe UI",system-ui,sans-serif; }}
main {{ max-width:900px; margin:0 auto; }}
section {{ background:var(--card); border:1px solid var(--line); border-radius:12px; padding:6px 20px 18px; margin:16px 0; }}
.warn {{ background:var(--warn); border-radius:10px; padding:10px 14px; }}
.field {{ margin:10px 0; }} .bar {{ display:flex; gap:10px; align-items:baseline; margin-bottom:4px; }}
.bar span {{ color:var(--muted); font-size:12px; flex:1; }}
button {{ font:inherit; padding:3px 16px; border:0; border-radius:7px; background:var(--accent); color:#fff; cursor:pointer; }}
button.done {{ background:#1f8f4e; }}
textarea {{ box-sizing:border-box; width:100%; resize:vertical; font:13px/1.5 Consolas,monospace; color:var(--text); background:var(--bg); border:1px solid var(--line); border-radius:8px; padding:8px 10px; }}
.grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(250px,1fr)); gap:0 14px; }}
figure {{ margin:8px 0; }} img {{ max-width:100%; max-height:240px; border:1px solid var(--line); border-radius:8px; }}
figure code {{ display:block; font-size:12px; color:var(--muted); }} .logos {{ display:flex; flex-wrap:wrap; gap:16px; align-items:flex-end; }}
.logos img {{ max-height:150px; }} .label {{ font-weight:600; margin:16px 0 4px; }} nav a {{ margin-right:12px; color:var(--accent); }}
li {{ margin:4px 0; }}
</style></head><body><main>
<h1>Hồ sơ Partner Center — FileFlow Studio 3.2.0</h1>
<p>Trang này mở trực tiếp từ ổ đĩa, bấm <b>Copy</b> rồi dán vào Partner Center. Chưa có gì được tải lên.</p>
<nav><a href="#order">Thứ tự làm</a><a href="#package">Gói</a><a href="#privacy">Quyền riêng tư</a><a href="#listing">Store listing</a><a href="#logos">Logo</a><a href="#notes">Notes</a><a href="#addon">Add-on Pro</a></nav>

<section id="order"><h2>Thứ tự làm</h2>
<ol>
<li>Đăng <code>docs/privacy.html</code> mới lên trang chính sách công khai, mở thử bằng cửa sổ ẩn danh và thấy ngày <b>26/11/2026</b>.</li>
<li>Mở app <b>BFR - Batch File Renamer</b> đang có (không tạo app mới) → Product management → Manage app names → Reserve more product names → giữ tên <b>FileFlow Studio</b>. Không xoá tên cũ.</li>
<li>Application overview → <b>Update</b>.</li>
<li>Packages: tải gói. Store listings: dán en-US và vi-VN, thay ảnh, tải logo. Submission options: dán Notes.</li>
<li>Add-on <code>BFR_PRO_LIFETIME</code> → Update: đổi tiêu đề, mô tả, icon PRO (không đổi Product ID, không đổi giá).</li>
<li>Pricing, Properties (trừ URL chính sách), Age ratings: giữ nguyên. Bấm <b>Save</b>; chỉ bấm <b>Submit</b> sau khi làm xong mục "Trước khi Submit".</li>
</ol>
<div class="warn"><b>Trước khi Submit:</b> cài thử gói trên một máy sạch và chạy Windows App Certification Kit (chưa làm); bổ sung giấy phép ONNX Runtime, Whisper, NAudio và các mô hình tải về vào <code>docs/THIRD_PARTY_NOTICES.md</code> (chưa làm).</div>
{box('Tên cần giữ', 'FileFlow Studio')}
</section>

<section id="package"><h2>Gói</h2>
{box('Tệp tải lên', str(PACKAGE.relative_to(ROOT)))}
{box('SHA-256', SHA)}
<p>Phiên bản 3.2.0.0, x64, chưa ký (Store tự ký). Identity Name <code>MTDStudio.BFR-BatchFileRenamer</code>, quyền <code>runFullTrust</code>.</p>
</section>

<section id="privacy"><h2>Chính sách quyền riêng tư và liên hệ</h2>
<div class="warn">Bản đang công khai là bản <b>cũ và ghi sai</b> về hook chuột. Chép toàn bộ nội dung <code>docs/privacy.html</code> mới lên nơi đang đặt trang trước khi nộp.</div>
{box('Privacy policy URL', PRIVACY_URL)}
{box('Website (tuỳ chọn)', SITE_URL)}
{box('Support contact info', ISSUES_URL, 'có thể thay bằng email hỗ trợ của bạn')}
<details><summary>Nội dung privacy.html để đăng lên web</summary>{box('privacy.html', read('docs/privacy.html'))}</details>
</section>

<section id="listing"><h2>Store listing</h2>
<p><a href="#en-US">en-US</a> · <a href="#vi-VN">vi-VN</a></p>
{language('en-US')}
{language('vi-VN')}
</section>

<section id="logos"><h2>Logo Store (mới)</h2><div class="logos">
{''.join(image(p, c) for p, c in logos)}
</div></section>

<section id="notes"><h2>Submission options → Notes for certification</h2>
{box('Notes for certification', NOTES, 'giới hạn 2000')}
<p>Sign-in required to test: <b>Không</b>.</p>
{box('Lý do cần runFullTrust (nếu có ô riêng)', next(p for p in NOTES.split(chr(10) + chr(10)) if p.startswith('runFullTrust')))}
</section>

<section id="addon"><h2>Add-on Pro — <code>BFR_PRO_LIFETIME</code></h2>
<p>Không đổi Product ID, loại Durable và giá. Chỉ cập nhật Store listing và icon.</p>
<div class="logos">{image('packaging/msix/Assets/addon_pro_300x300.png', 'Icon add-on (300×300, nhãn PRO)')}</div>
{addon}
</section>
</main>
<script>
document.addEventListener('click', async event => {{
  const button = event.target.closest('button[data-for]');
  if (!button) return;
  const area = document.getElementById(button.dataset.for);
  try {{ await navigator.clipboard.writeText(area.value); }}
  catch {{ area.focus(); area.select(); document.execCommand('copy'); }}
  button.textContent = 'Đã copy'; button.classList.add('done');
  setTimeout(() => {{ button.textContent = 'Copy'; button.classList.remove('done'); }}, 1600);
}});
</script>
</body></html>
'''
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(page, encoding='utf-8', newline='\n')
print(f'{OUT.relative_to(ROOT)}: {counter[0]} ô copy; gói SHA-256 {SHA[:8]}')
for code, d in LANGS.items():
    print(code, 'mô tả', len(d['description']), "| what's new", len(d['whats_new']), '| ngắn', len(d['short']),
          '| tính năng', len(d['features']), '| từ khoá', len(d['terms']), '| add-on', len(d['addon_short']))
print('notes', len(NOTES))
