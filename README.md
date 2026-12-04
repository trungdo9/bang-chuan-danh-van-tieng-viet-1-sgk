# Bảng Chuẩn Đánh Vần Tiếng Việt 1 (SGK Kết Nối Tri Thức · Bộ GD&ĐT)

Agent Skill & bộ công cụ Python chuẩn hoá đánh vần **Tiếng Việt lớp 1** theo Chương trình GDPT 2018 (SGK *Kết nối tri thức với cuộc sống*), hoàn toàn **độc lập với bộ máy TTS**.

## Cài đặt Skill

```bash
npx skills add trungdo9/bang-chuan-danh-van-tieng-viet-1-sgk
```

Hoặc clone trực tiếp vào thư mục skills (`.agents/skills/tieng-viet-1-danh-van` / `~/.agents/skills/tieng-viet-1-danh-van`):

```bash
git clone https://github.com/trungdo9/bang-chuan-danh-van-tieng-viet-1-sgk.git ~/.agents/skills/tieng-viet-1-danh-van
```

## Cấu trúc thư mục

- [`SKILL.md`](./SKILL.md) — Quy chuẩn sư phạm đọc 29 chữ cái, 11 phụ âm đầu ghép, 8 âm cuối, đánh vần vần, đánh vần tiếng, 4 nhóm quy tắc chính tả đặc biệt (`giếng/gì/gìn`, `quạt/quyển/quê`, `c/k/q`, `g/gh/ng/ngh`) và định dạng text chuẩn hóa trung lập cho TTS.
- [`references/bang-am-van-chuan.md`](./references/bang-am-van-chuan.md) — Bảng tra cứu đầy đủ 29 chữ cái, 115+ vần chia nhóm và quy tắc chính tả.
- [`scripts/spell_vi.py`](./scripts/spell_vi.py) — CLI Python thuần (0 dependency ngoài) phân tách âm – vần – thanh và xuất chuỗi đánh vần sư phạm + câu TTS.
- [`tests/test_spell_vi.py`](./tests/test_spell_vi.py) — Bộ unit test kiểm chứng các quy tắc đánh vần và chính tả SGK.

## Dùng thử nhanh

```bash
python3 scripts/spell_vi.py giếng mướp cặp bò quạt quyển áo
python3 scripts/spell_vi.py --rime ươp ong uyêt on
python3 scripts/spell_vi.py --json giếng
python3 -m unittest discover -s tests -v
```

### Ví dụ kết quả

```text
giếng      | i - ê - ngờ - iêng / giờ - iêng - giêng - sắc - giếng | TTS: i ê ngờ iêng. giờ iêng giêng. sắc giếng.
mướp       | ư - ơ - pờ - ướp / mờ - ướp - mướp - sắc - mướp      | TTS: ư ơ pờ ướp. mờ ướp mướp. sắc mướp.
cặp        | á - pờ - ắp / cờ - ắp - cắp - nặng - cặp             | TTS: á pờ ắp. cờ ắp cắp. nặng cặp.
quạt       | a - tờ - át / quờ - át - quát - nặng - quạt          | TTS: a tờ át. quờ át quát. nặng quạt.
quyển      | u - i - ê - nờ - uyên / quờ - uyên - quyên - hỏi - quyển | TTS: u i ê nờ uyên. quờ uyên quyên. hỏi quyển.
bò         | bờ - o - bo - huyền - bò                             | TTS: bờ o bo. huyền bò.
```

## Tùy chọn tạo audio (Optional VieNeu-TTS)

Skill này tập trung 100% vào **chuẩn đánh vần & chuẩn hóa text trung lập**. Khi cần tổng hợp audio MP3/WAV tự động chất lượng cao cho trẻ em bằng **VieNeu-TTS**, có thể kết hợp tùy chọn với skill `vieneu-vietnamese-tts`.
