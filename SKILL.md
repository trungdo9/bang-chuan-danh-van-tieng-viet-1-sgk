---
name: tieng-viet-1-danh-van
description: >-
  Standard Vietnamese Grade 1 phonics and syllable-spelling (đánh vần) guide
  following Bộ GD&ĐT / SGK Tiếng Việt 1 (Kết nối tri thức với cuộc sống).
  Use when teaching, validating, decomposing, or normalizing Vietnamese
  letters, consonant digraphs, rimes (âm vần), tones, orthographic edge cases
  (c/k/q, g/gh, ng/ngh, giếng/gì/gìn, quạt/quyển), or preparing clean text for
  TTS. Supports optional VieNeu-TTS audio synthesis via vieneu-vietnamese-tts.
---

# Chuẩn Đánh Vần Tiếng Việt 1 (SGK Kết Nối Tri Thức — Bộ GD&ĐT)

Skill quy chuẩn cách đọc **29 chữ cái**, **11 phụ âm đầu ghép**, **6 thanh điệu**, **115+ vần** và **quy tắc đánh vần tiếng** theo chương trình GDPT 2018 (SGK *Tiếng Việt 1 — Kết nối tri thức với cuộc sống*), hoàn toàn **độc lập với TTS engine** và có thể bật tùy chọn xuất audio bằng **VieNeu-TTS**.

Tài liệu bảng tra cứu đầy đủ: [bang-am-van-chuan.md](./references/bang-am-van-chuan.md)  
Công cụ phân tách & kiểm tra tự động (Python stdlib): [spell_vi.py](./scripts/spell_vi.py)

---

## 1. Quy tắc Đánh vần Chuẩn Sư phạm

### A. Chữ cái đơn (29 chữ cái) & Âm đầu ghép (11 tổ hợp)
- **Đọc theo âm** chuẩn Tiếng Việt 1 (không đọc tên gọi cũ hay tên tiếng Anh):
  - Nguyên âm đơn: `a` (`a`), `ă` (`á`), `â` (`ớ`), `e` (`e`), `ê` (`ê`), `i` (`i`), `o` (`o`), `ô` (`ô`), `ơ` (`ơ`), `u` (`u`), `ư` (`ư`), `y` (`i dài`).
  - Phụ âm đơn: `b` (`bờ`), `c` (`cờ`), `d` (`dờ`), `đ` (`đờ`), `g` (`gờ`), `h` (`hờ`), `k` (`ca`), `l` (`lờ`), `m` (`mờ`), `n` (`nờ`), `p` (`pờ`), `q` (`cu`), `r` (`rờ`), `s` (`sờ`), `t` (`tờ`), `v` (`vờ`), `x` (`xờ`).
  - 11 phụ âm ghép: `ch` (`chờ`), `gh` (`gờ`), `gi` (`giờ`), `kh` (`khờ`), `ng` (`ngờ`), `ngh` (`ngờ`), `nh` (`nhờ`), `ph` (`phờ`), `qu` (`quờ`), `th` (`thờ`), `tr` (`trờ`).
- **Ngữ cảnh khi đọc riêng lẻ**:
  - Chữ cái đơn (trừ `y`) đọc là `"chữ <âm>"` (`chữ a`, `chữ á`, `chữ o`, `chữ bờ`).
  - Phụ âm đầu ghép đọc là `"âm <âm>"` (`âm chờ`, `âm giờ`, `âm quờ`).

### B. Đánh vần Vần (`>= 2` chữ cái)
Cấu trúc: **`<âm 1> <âm 2> ... <vần trơn>`**
1. **Phụ âm cuối ghép (`-ch`, `-ng`, `-nh`) giữ nguyên tổ hợp**:
   - `ach` → `a chờ ách`
   - `ang` → `a ngờ ang`
   - `anh` → `a nhờ anh`
2. **Nguyên âm đôi (`iê/yê`, `uô`, `ươ`) tách 2 chữ nguyên âm**:
   - `iêng` → `i ê ngờ iêng`
   - `yên` → `i ê nờ yên`
   - `uông` → `u ô ngờ uông`
   - `ươp` → `ư ơ pờ ướp`
3. **Vần khép (`-c`, `-ch`, `-p`, `-t`) luôn đọc thanh sắc ở bước đọc trơn vần**:
   - `ăp` → `á pờ ắp`, `ươc` → `ư ơ cờ ước`, `ip` → `i pờ íp`, `uyêt` → `u i ê tờ uyết`.

### C. Đánh vần Tiếng / Từ
1. **Tiếng có vần đơn (1 chữ cái nguyên âm)**:
   - Thanh ngang: `<âm đầu> - <nguyên âm> - <tiếng>` → `dờ ê dê`
   - Có dấu thanh: `<âm đầu> - <nguyên âm> - <tiếng không dấu> - <thanh> - <tiếng>` → `bờ o bo, huyền bò`
2. **Tiếng có vần ghép (`>= 2` chữ cái)**:
   - Đánh vần vần trước, sau đó đánh vần tiếng:
     - `mướp` → `ư ơ pờ ướp / mờ ướp mướp, sắc mướp`
     - `bước` → `ư ơ cờ ước / bờ ước bước, sắc bước`
     - `cặp` → `á pờ ắp / cờ ắp cắp, nặng cặp`
     - `hồng` → `ô ngờ ông / hờ ông hông, huyền hồng`
     - `chuông` → `u ô ngờ uông / chờ uông chuông`
3. **Tiếng khuyết âm đầu**:
   - Thanh ngang: đánh vần vần (`yêu` → `i ê u yêu`).
   - Có dấu thanh: đánh vần vần rồi ghép thanh (`áo` → `a o ao / sắc áo`).

### D. 4 Trường hợp Chính tả Bắt buộc phải Xử lý Đúng
1. **Lược `i` sau `gi` (`gi` + `i` / `iê...`)**:
   - `giếng` = `gi` (`giờ`) + vần **`iêng`** + thanh **sắc** → **`i ê ngờ iêng / giờ iêng giêng, sắc giếng`** *(không đánh vần `gờ-iêng` hay `giờ-êng`)*.
   - Tương tự: `giết` (`gi + iêt`), `giếc` (`gi + iêc`), `giềng` (`gi + iêng`), `gì` (`gi + i`), `gìn` (`gi + in`).
2. **`qu` là một âm đầu ghép `quờ`**:
   - `quạt` → `a tờ át / quờ át quát, nặng quạt`.
   - `quyển` → `u i ê nờ uyên / quờ uyên quyên, hỏi quyển`.
   - `quê` → `quờ ê quê`.
3. **`k`, `gh`, `ngh` đi với `e, ê, i`**:
   - `kẻ` → `ca e ke, hỏi kẻ`; `kiến` → `i ê nờ iên / ca iên kiên, sắc kiến`.
   - `ghế` → `gờ ê ghê, sắc ghế`; `nghệ` → `ngờ ê nghê, nặng nghệ`.
4. **Phân biệt từ thật vs vần đứng riêng**:
   - `em`, `im`, `anh`, `ông`, `yêu` là **từ** trong câu đọc trơn, chỉ đánh vần theo vần trong bài dạy âm vần (`vần em`, `vần ông`).

---

## 2. Kiểm tra nhanh bằng Script

```bash
python3 scripts/spell_vi.py giếng mướp bước cặp hồng bò quạt quyển kiến áo
python3 scripts/spell_vi.py --rime ươp ong uyêt on
python3 scripts/spell_vi.py --json giếng
```

---

## 3. Quy chuẩn Text Đầu ra cho TTS & Tùy chọn VieNeu-TTS

### Định dạng văn bản trung lập cho mọi bộ đọc TTS
Khi xuất text cho bất kỳ hệ thống TTS nào (Web Speech, Google, Azure, ElevenLabs, VieNeu...):
- **Không đặt dấu phẩy giữa từng chữ** (`"ư, ơ, pờ, ướp."`) vì nhiều bộ TTS neural bị dừng sớm hoặc nuốt từ cuối. Thay vào đó **tách 2–3 cụm câu ngắn bằng dấu `.`**:
  - Chuẩn TTS cho `mướp`: `"ư ơ pờ ướp. mờ ướp mướp. sắc mướp."`
  - Chuẩn TTS cho `giếng`: `"i ê ngờ iêng. giờ iêng giêng. sắc giếng."`
  - Chuẩn TTS cho `bò`: `"bờ o bo. huyền bò."`
- **Thêm thanh sắc vào tiếng/vần khép chưa có dấu thanh** (`-c, -ch, -p, -t`: `bươc → bước`, `căp → cắp`, `ươp → ướp`) để G2P không đánh vần bằng tên chữ cái tiếng Anh.
- **Bọc chữ/âm đứng 1 âm tiết**: `"chữ a"`, `"chữ o"`, `"âm chờ"`.

### Option: Sinh Audio TTS với VieNeu-TTS
Nếu người dùng yêu cầu **tạo file audio MP3/WAV** cho bảng chữ cái, vần hoặc đánh vần bằng **VieNeu-TTS** (local hoặc cloud API), sử dụng kết hợp với skill **`vieneu-vietnamese-tts`** (chọn giọng kể chuyện chậm/ấm như `Kim Thanh`, vá IPA cho `o`/`on`/từ đồng tự tiếng Anh, bù `pad_eos_frames=3` tránh mất âm tiết cuối, và chạy 4 cổng kiểm định `audit_tts.py`).
