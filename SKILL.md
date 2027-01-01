---
name: lam-mau-phim
description: Làm màu phim, clip cưới đã dựng xong cho LV TEAM - tạo 2 thanh layer phủ hết clip, thanh 1 add LUT 1, thanh 2 add LUT 2, rồi cân sáng/tối, vàng, hồng từng sour cho đều cả clip. Dùng khi user bảo "vào làm màu đi", "làm màu phim", "add lut", "cân màu", "cân sáng vàng hồng", "cân lại màu cho đều", "gộp lut" với VIDEO. KHÔNG dùng cho ảnh.
---

# Làm màu phim LV TEAM

Chỉ 2 bước, đừng làm phức tạp thêm. "Sour" = từng đoạn clip trên timeline. Mọi đường dẫn dưới đây tính từ thư mục chứa file SKILL.md này.

## File LUT (có sẵn trong `lut/`)
- `Layor1 va toi.cube` = LUT 1, thanh 1 (dưới). Đã vá vùng tối.
- `Layor2.cube` = LUT 2, thanh 2 (trên).
- `Mau Phim LV01-27 GOP.cube` = cả 2 gộp lại, CHỈ dùng khi phần mềm gắn được 1 LUT; không gắn chồng lên 2 LUT kia.
- Gặp file `Layor1.cube` cũ ở máy nào thì KHÔNG dùng: nó làm cảnh rất tối loang mảng nâu.

User đưa cặp LUT khác thì dùng cặp đó.

## Bước 1: add LUT
- Sao lưu file .prproj trước khi làm. Không ghi đè file quay gốc.
- Tạo 2 thanh layer (Adjustment Layer) KÉO DÀI PHỦ HẾT CLIP. Thanh 1 add LUT 1, thanh 2 add LUT 2. Không add LUT vào từng sour.
- Phần mềm nào cũng được, miễn ra đúng màu 2 LUT. Chỉ có file video đã xuất thì dùng ffmpeg `lut3d` LUT 1 rồi LUT 2 và xuất file mới.
- Kiểm tra không sót LUT, không gắn 2 lần.

## Bước 2: cân đều cả clip
- Soi cả clip, sour nào lệch (thường do quay nhầm AWB) thì chỉnh ngay trên sour đó, không chỉnh lên 2 thanh LUT.
- CHỈ chỉnh 3 thứ: sáng/tối (Exposure), vàng (Temperature), hồng (Tint). Không đụng tương phản, độ đậm, nét, hạt, glow, dựng, nhạc, chữ.
- Không bết vùng tối, không cháy váy trắng / da / trời, không loang, vỡ màu hay ám da. Chạm ngưỡng thì dừng ở mức an toàn và báo user phút giây.
- So mỗi bối cảnh (trong nhà, ngoài trời, tiệc tối) với sour chuẩn riêng, nhìn da và váy trắng; giữ không khí hoàng hôn, đèn tiệc.
- Mức tay dưới 2 LUT: Exposure 0,1-0,3 là đủ, 0,5 đã nhiều, 0,7 bị bạc. Temp/Tint -3 tới -6; đèn vàng gắt khoảng -12.
- Xem đầu, giữa, cuối mỗi sour: cảnh tiệc hay tắt đèn ở đầu sour.
- Xong gửi user ảnh trước/sau vài sour và danh sách sour đã chỉnh. Chỉ lưu project khi user bảo.

## Tự động làm trong Premiere (macOS)
Các script trong `scripts/` dùng toạ độ của: Premiere Pro 2025, màn hình 1920x1080, workspace EFFECTS, Lumetri mở mục Basic Correction > Color và Light. Máy khác phải chụp màn hình, dò lại toạ độ trong `chinh-sour.sh`, `soi-sour.sh`, `ghep-bang.sh` trước khi chạy. Ứng dụng chạy Claude cần quyền Accessibility và Screen Recording. Nhờ user đừng dùng chuột; chụp màn hình sau mỗi bước.
1. `cho-ranh.sh`: chờ user ngừng tay rồi đưa Premiere lên trước.
2. Kéo Adjustment Layer từ bảng Project vào V2 (`drag.js`), đưa về 0:00. Bấm vào mép phải của lớp, phím End rồi phím E: lớp kéo dài tới hết clip. Giữ Option kéo lên V3 (`optdrag.js`) để nhân đôi.
3. Chọn từng lớp > Lumetri > Input LUT > Browse, bấm chọn file trong hộp thoại, nhìn đúng tên rồi mới Open. Đừng gõ đường dẫn: bộ gõ tiếng Việt làm sai chữ.
4. Phím \ thu timeline; Home rồi mũi tên xuống để nhảy từng sour (chỉ target V1). `soi-sour.sh <thư mục ảnh> dau|cuoi <số sour>` chụp và ghép bảng để soi.
5. `chinh-sour.sh <số lần mũi tên xuống> <exposure> <temp> <tint> <ảnh>`: chỉnh đúng 1 sour, `_` là không chỉnh. Số thập phân dùng dấu phẩy (theo cài đặt vùng của máy).

Windows: các script điều khiển này không chạy; LUT và 2 bước ở trên vẫn dùng được.

## Làm lại LUT khi user chỉnh lớp màu trong Premiere
- KHÔNG dùng Lumetri > Export .cube: từng ra bản 16 điểm, sai hệ màu, hình tối thui.
- `1-tao-bang-mau.py <ra.png> 3840 2160` -> nhập vào project, đặt ở chỗ trống V1 dưới lớp cần đo -> tắt các lớp khác và TẮT Vignette -> Export Frame TIFF 16 bit -> `RONG=3840 python3 2-do-ra-lut.py <tif> <ra.cube> "<tên>"`.
- LUT 1 đo lại phải chạy tiếp `va-vung-toi.py <vào.cube> <ra.cube> "<tên>"` để khỏi loang nâu vùng tối.
- Gộp: `gop_lut.py <LUT 1> <LUT 2> <ra.cube> "<tên>"`.
- Thử trên 1 cảnh thật rồi mới thay; giữ bản cũ.
