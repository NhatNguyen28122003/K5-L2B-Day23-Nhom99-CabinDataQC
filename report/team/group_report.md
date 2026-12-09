# Hồ sơ gói dữ liệu cabin GĐ2 — Ô 4: QC tự động (lô CAB-B01)

Người lập: Nhóm 99 — tổng hợp: Đặng Thu Thúy (TV4), kiểm chéo: Trần Đức Kỳ (TV5), số liệu và soát cuối: Nguyễn Văn Nhất (TV1)   Ngày: 2026-12-09   Guideline: Day21-DMS Gán nhãn và kiểm tra · Day22-OMS và kiểm tra

Report: `ket-qua/report_CAB-B01.csv`, tạo bằng lệnh `python src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv`. Trên lô luyện CAB-L01, script đạt precision 100% và recall 100% (26/26) ở phần bắt buộc. Ở phần điểm cộng, script đạt precision 62,5% và recall 100% (5/5).

## 1. Máy quét gì
| Phần | Số mục quét | Số cờ | Cờ mức cao |
|---|---|---|---|
| Hồ sơ (manifest, phiếu, chia tập, ma trận) | 354 dòng manifest (300 thật, 54 synthetic) · 56 phiếu · 354 dòng chia tập · 15 ô ma trận | 29 | 26 |
| DMS (frame, sự kiện, Bài 3) | 8 clip / 2 880 frame · 11 sự kiện · 143 695 điểm mặt | 18 | 15 |
| OMS (Bài 1, 2, 4) | 40 ảnh / 264 nhãn (97 person, 150 mặt nạ dây, 10 ghế trẻ em, 7 vật) · 1 632 điểm pose | 20 | 10 |
| **Tổng** | | **67** | **51** |

Script quét các quy tắc sau:

**Hồ sơ**
- Danh tính: tên thật (dạng `Ho_Ten` và `ho.ten.dem`), toạ độ có hoặc không có chữ GPS, biển số.
- Phiếu đồng ý: thiếu phiếu, mã không tồn tại, sai người, đã rút, thiếu tick, người khác tick hộ. Chỉ xét clip thật.
- Chia tập: dữ liệu synthetic nằm ở test, một người có clip ở cả train và test.
- Ma trận phủ: đếm clip thật theo (phụ kiện × ánh sáng).

**DMS**
- Sự kiện đảo đầu cuối hoặc quá ngắn.
- Đối chiếu hai chiều giữa sự kiện và nhãn frame.
- Giá trị nhãn ngoài tập cho phép, sự kiện cùng loại chồng nhau.
- EAR theo ngưỡng riêng của từng clip, từng mắt (45% trung vị lúc mở).
- Bài 3: trùng Point ID, thiếu skeleton, điểm vừa Occluded vừa Outside, đảo trái/phải theo ảnh.

**OMS**
- Bài 1: trùng ghế, trẻ ở ghế lái, thiếu thuộc tính.
- Bài 2: thiếu mặt nạ dây chéo, mặt nạ phủ tay, mặt nạ trùng.
- Bài 4: thiếu pose, điểm vừa Occluded vừa Outside, thiếu scope, đảo L/R ở vai và hông.

**Nâng cao:** biển số, MAR, kịch bản, seat theo hông, belt không có căn cứ, ghế trẻ em, điểm ngoài hộp mặt, điểm nhảy.

## 2. Người xem gì
**Đã mở ảnh/video hoặc đối chiếu bảng: 65/67 cờ**, ghi thành 49 dòng trong `ket-qua/issue_list.csv`. Một issue có thể gộp nhiều cờ cùng trỏ tới một lỗi, ví dụ phiếu C021 có 5 cờ, mỗi clip một cờ.

**Cách chọn mẫu:**
- **OMS:** mở toàn bộ 20 cờ, gồm 10 cờ mức cao.
- **Hồ sơ:** đối chiếu cả 29 cờ với `manifest.csv`, `phieu_dong_y.csv`, `chia_tap.csv`, `nguoi_tham_gia.csv`.
- **DMS:** xem 16/18 cờ bằng `xem.py dms`/`ear`. Với cờ theo đoạn, mở một frame nằm trong đoạn.
- **Chưa mở:** 2 cờ DMS nâng cao mức thấp, gồm `nhay_diem` cab_1001 180-181 và `diem_ngoai_hop` cab_1007 90.

**Kết quả trong số đã mở: 61 lỗi thật và 4 trường hợp hợp lệ.**
- 4 ca hợp lệ đều là cờ `ghe_tre_khong_tre` mức thấp với ghế trẻ em trống: I-408 đến I-411.
- **Precision ước lượng là 61/65 ≈ 94%.** Riêng 53 cờ bắt buộc thì cả 53 đều là lỗi thật.
- Có một ca **cờ đúng nhưng sửa khác chỗ** (I-104, cab_1003 frame 154-171). EAR mắt trái thấp nhưng mắt vẫn mở. Nguyên nhân là lóa kính làm điểm Bài 3 bị sụp, nên cần sửa điểm và giữ nguyên nhãn `eye=open`.

**Mẫu kiểm tay ngoài cờ: 8 ảnh OMS không bị cờ** (2, 6, 13, 20, 25, 30, 34, 40). Không thấy lỗi ở mức xem nhanh (box, seat, dây, L/R).
- Ngoài ra đối chứng `cab_2019.mp4` (ghi chú "GPS tắt khi thu"): không có toạ độ nên đúng là không cờ.
- Toàn bộ 8 clip DMS đều có cờ, nên không còn clip "sạch" để lấy mẫu ngoài cờ. Phần DMS chỉ xem được đường EAR/MAR của 5 clip.
- **Ước lượng lỗi lọt ở OMS là 0/8 ảnh.** Cỡ mẫu nhỏ, nên chỉ kết luận được rằng tỉ lệ lọt không quá cao, chưa chứng minh được là không có.

## 3. Rủi ro đã biết (nói thật phần còn lọt)
**Loại lỗi script không thấy được**
- Box lỏng hoặc lệch, như box #194 ở ảnh 28 chỉ bao đầu, chưa có quy tắc nào bắt.
- Thiếu hẳn nhãn person khi không có ghế trẻ em đi kèm, ví dụ người ngồi mà không ai gán.
- Nhãn `head` và `gaze` sai nhưng vẫn nằm trong tập giá trị hợp lệ.
- Mặt nạ dây tô thiếu: script chỉ bắt tô thừa lên tay.
- Pose sai vị trí khuỷu, gối khi L/R ở vai và hông vẫn đúng.
- Điểm mặt lệch nhẹ (< 10% bề rộng mặt).
- Đảo trái/phải **một phần**: `dao_trai_phai` so trung bình x của cả skeleton. Nếu chỉ vài điểm trong cùng một mắt bị đảo mà trung bình vẫn đúng thứ tự thì script không báo (góp ý của Nguyễn Quốc Hưng). Hướng sửa: kiểm thứ tự x bên trong từng vòng kín của mắt.
- Một điểm lạc đơn lẻ không làm `nhay_diem` báo, vì quy tắc dùng trung vị dịch chuyển của cả skeleton để tránh cờ nhầm. Ca này để `diem_ngoai_hop` bắt nếu điểm ra ngoài hộp mặt; nếu điểm lạc vẫn nằm trong hộp thì có thể lọt.

**Chất lượng của các quy tắc**
- `ghe_tre_khong_tre` báo nhầm nhiều: 4/5 cờ là ghế trống hợp lệ. Nhóm cố ý để mức `thap` vì đây là câu hỏi "ghế trống hay thiếu nhãn trẻ", không tự kết luận được. Ca thật duy nhất là I-407. Hướng sửa: so độ sáng hoặc chi tiết bên trong box ghế để tách ghế trống.
- `ear_vs_nhan` không tự phân biệt được "nhãn sai" với "điểm sai do lóa kính" (I-104 so với I-105). Hướng cải thiện: nếu chỉ một mắt thấp và người đeo kính thì gợi ý "kiểm điểm Bài 3".
- Frame có box mặt nhưng mất toàn bộ landmark trước đây bị bỏ qua, vì TODO-5 chỉ duyệt frame đã có điểm (góp ý của Nguyễn Ngọc Đồng). Nhóm đã bổ sung đối chiếu khoá `(clip, frame)` giữa `frames.csv` và `face_points.csv`. Cả CAB-L01 và CAB-B01 đều không có frame nào như vậy, nên report không đổi.
- Ngưỡng `mat_na_trung` 30% đã được kiểm chéo: cặp dây `diagonal`/`lap` bình thường chồng khoảng 14%, riêng cặp 131/132 ở ảnh 19 chồng 92% (Nguyễn Quốc Hưng). Thúy thử thêm ca chồng đúng 30% (không cờ) và 40% (có cờ).
- `seat_theo_hong` thường trùng với `trung_ghe` hoặc `ghe_tre_lech` trên cùng một người (I-301, I-406). Đây là cờ trùng, không làm sai kết luận.

## 4. Quyết định lô: Release / Hold / Rework
- **Quyết định: HOLD.** Chưa gửi lô. Phần nhãn trả về **Rework** cho người gán, phần hồ sơ do nhóm dữ liệu xử lý.

**Lý do (dẫn mã issue)**
1. **Pháp lý và đồng ý, chặn phát hành:**
   - P021 đã rút đồng ý nhưng 5 clip vẫn nằm trong gói (I-008).
   - 9 clip có phiếu không hợp lệ: C026 thiếu tick quyền rút lại (I-009), C045 do nhân viên tick hộ (I-010).
   - 2 clip thật không có phiếu (I-006, I-007).
   - 1 clip dùng phiếu của người khác (I-011).
2. **Lộ danh tính:** tên thật trong tên file (I-001, I-002), toạ độ (I-003, I-004), biển số (I-005).
3. **Rò rỉ đánh giá:** P002 có clip ở cả train và test (I-012). 3 ảnh synthetic nằm trong tập test (I-013).
4. **Nhãn sai cần Rework:**
   - DMS: 3 sự kiện lệch hoặc thiếu (I-101, I-103, I-107), nhãn mắt sai (I-105), nhãn trống (I-106), start/end đảo (I-109), sự kiện quá ngắn (I-110).
   - Bài 3: 4 lỗi (I-201 đến I-204) và 1 ca điểm sai do lóa kính (I-104).
   - OMS: tất cả 10 cờ mức cao đều là lỗi thật (I-301 đến I-306, I-401 đến I-404), cộng thêm I-307, I-405, I-406, I-407.
5. **Độ phủ:** 3 ô ma trận khẩu trang chưa đủ mục tiêu 10 clip (I-014 đến I-016). Ô `khau_trang|nang_gat` đang có 0 clip.

**Việc phải xong trước khi gửi khách**
1. Xoá clip và nhãn của P021, ghi log xoá, báo team model (I-008). Tạm rút 11 clip của I-006, I-007, I-009, I-010 cho tới khi có phiếu hợp lệ. Xác định người trong cab_2094 (I-011).
2. Đổi tên 2 file, xoá toạ độ và biển số trong ghi chú và metadata (I-001 đến I-005).
3. Chia lại tập: P002 chỉ nằm ở một tập, synthetic chuyển về train (I-012, I-013).
4. Người gán sửa toàn bộ issue DMS, Bài 3 và OMS mức `loi_that`.
5. **Chạy lại `kiem_cabin.py`: 0 cờ mức cao mới được Release.**
6. Đếm lại ma trận sau khi rút clip. Lên kế hoạch thu thêm clip đeo khẩu trang (nắng gắt, đêm IR, hầm). Có thể Release có điều kiện nếu khách chấp nhận ghi chú thiếu phủ.
