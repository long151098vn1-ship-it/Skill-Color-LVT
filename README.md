# Skill: Làm màu phim cưới LV TEAM

Skill cho Claude Code: gắn 2 LUT lên 2 thanh layer phủ hết clip, rồi cân sáng/tối, vàng, hồng từng sour cho đều cả phim. **LUT có sẵn trong thư mục `lut/`, không cần tải thêm.**

## Cài trên máy mới
Cách dễ nhất: mở Claude Code và nhắn:

> Cài giúp mình skill này: https://github.com/long151098vn1-ship-it/skill-lam-mau-phim

Hoặc gõ trong Terminal:

```
git clone https://github.com/long151098vn1-ship-it/skill-lam-mau-phim.git ~/.claude/skills/lam-mau-phim
```

Mở lại Claude Code rồi nhắn "vào làm màu đi".

## Cần có
- Claude Code và Adobe Premiere Pro.
- Phần tự bấm trong Premiere: máy Mac, `ffmpeg`, và cho ứng dụng chạy Claude quyền Accessibility + Screen Recording. Script đang đặt theo Premiere Pro 2025, màn hình 1920x1080; màn hình khác thì Claude phải dò lại vị trí nút.
- Phần làm lại / gộp LUT: Python 3 + NumPy.

## Chỉ muốn dùng LUT (Mac hay Windows đều được)
Trong Premiere, tạo 2 Adjustment Layer phủ hết clip, vào Lumetri Color > Basic Correction > Input LUT > Browse:
- Thanh dưới: `lut/Layor1 va toi.cube`
- Thanh trên: `lut/Layor2.cube`

Phần mềm chỉ gắn được 1 LUT thì dùng `lut/Mau Phim LV01-27 GOP.cube` (đã gộp cả 2, không gắn chồng thêm).

Làm bởi LV TEAM.
