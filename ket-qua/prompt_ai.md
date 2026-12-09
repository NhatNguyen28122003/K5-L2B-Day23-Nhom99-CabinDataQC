# Nhờ trợ lý AI viết quy tắc `ear_vs_nhan` (TODO-4) — mẫu 4 phần

Người phụ trách: TV2 (DMS) · Kiểm chéo: TV3
Quy tắc: so EAR (Bài 3) với nhãn `eye` (Day 21). Code đã dùng: hàm `todo4_dms_ear` trong `src/kiem_cabin.py`.
Bộ thử: `tests/test_ear_rule.py`.

> Không dán ảnh mặt hay video vào trợ lý AI. Chỉ dán tên cột và vài dòng toạ độ giả lập. Dữ liệu lab là mô phỏng.

## Prompt đã gửi

```text
Bạn viết một hàm Python cho script QC nhãn camera trong cabin.

1) DỮ LIỆU VÀO
- L["frames"]: dict clip -> list dòng của dms/frames.csv, đã sắp theo frame.
  Cột: clip, frame (int, 30 fps), eye ∈ {open, half, closed, occluded}, mouth, head, gaze.
- diem_dung_duoc(L, clip, frame) trả dict point_id -> (x, y) gồm các điểm có toạ độ và outside=0
  (lấy từ dms/face_points.csv: clip, frame, group, skeleton, point_id, x, y, occluded, outside).
- ear_mat(diem, "mattrai" | "matphai") trả EAR một mắt hoặc None nếu thiếu điểm.
  Mắt có 8 điểm: mattrai 14–21, khoé 14 và 18, cặp đứng 15–21 và 17–19;
  matphai 22–29, khoé 22 và 26, cặp đứng 23–29 và 25–27. Trái/phải tính theo ẢNH.
- runs(list_bool) trả list (i, j) các đoạn True liên tiếp (chỉ số trong list, tính cả hai đầu).

2) QUY TẮC (chép từ guideline, không tự đoán)
- Mức "mắt mở" của clip = trung vị EAR ở các frame eye=open CỦA CHÍNH CLIP ĐÓ, tính riêng từng mắt.
  Không dùng một ngưỡng chung (vd 0,2): người đeo kính có EAR lúc mở thấp hơn.
- Cờ một đoạn ≥ 5 frame liên tiếp có eye=open mà EAR < 45% mức mở (một trong hai mắt là đủ).
- Mỗi cờ là một câu hỏi cho người kiểm: nhãn sai (mắt nhắm thật) hay điểm Bài 3 sai (lóa kính)?

3) KẾT QUẢ RA
Gọi flag("dms", clip, "a-b", "ear_vs_nhan", "cao", "DMS × Bài 3", chi_tiet),
với a-b là SỐ FRAME (cột frame), không phải chỉ số list. chi_tiet ghi EAR nhỏ nhất và mức mở của từng mắt.

4) RÀNG BUỘC
Chỉ dùng thư viện chuẩn (statistics). Hàm khoảng 15–20 dòng. Không đọc ảnh hay video.
Không sửa hàm/biến khác của script.
```

## Code AI viết: những chỗ phải kiểm, đã xử lý thế nào

Code được viết bằng trợ lý AI (Claude Code) theo đặc tả trên. Các chỗ dưới đây là bẫy hay gặp với quy tắc này. Người review (TV2, TV3) cần tự đọc lại trong `todo4_dms_ear` để xác nhận.

| # | Bẫy | Hậu quả nếu sai | Cách code xử lý |
|---|---|---|---|
| 1 | Dùng luôn chỉ số từ `runs()` làm `vi_tri` | Frame báo sai nếu clip không bắt đầu ở 0 hoặc thiếu frame | Lấy `fr[i]["frame"]`-`fr[j]["frame"]` |
| 2 | Cờ riêng cho từng mắt | Hai mắt cùng nhắm thì ra 2 cờ trùng đoạn | Gộp OR hai mắt vào một mảng `thap` rồi mới gọi `runs()` |
| 3 | `statistics.median` trên danh sách rỗng | Lỗi `StatisticsError` với clip toàn `closed` hoặc thiếu điểm mắt | Bỏ qua mắt có dưới 10 frame open có EAR |
| 4 | So sánh khi EAR là `None` | Lỗi `TypeError` ở frame thiếu điểm | Thêm điều kiện `v is not None` |

## Kết quả thử trước khi tin

Chạy `python -m unittest tests/test_ear_rule.py -v`. Dữ liệu là toạ độ mắt giả lập, mỗi clip 60 frame.

**5 ca SAI cố ý → mong đợi 5 cờ, kết quả: 5 cờ**

| Ca | Dữ liệu | Cờ |
|---|---|---|
| 1 | Hai mắt nhắm frame 20-29, nhãn `open` | `20-29` ✔ |
| 2 | Hai mắt nhắm đúng 5 frame (30-34), sát ngưỡng | `30-34` ✔ |
| 3 | Chỉ mắt trái sụp 10-25 (giống lóa kính) | `10-25` ✔ |
| 4 | Chỉ mắt phải sụp 40-50 | `40-50` ✔ |
| 5 | Người đeo kính (EAR mở ~0,15) nhắm 15-24, nhãn `open` | `15-24` ✔ |

**5 ca ĐÚNG → mong đợi 0 cờ, kết quả: 0 cờ**

| Ca | Dữ liệu | Cờ |
|---|---|---|
| 1 | Mở bình thường cả clip | 0 ✔ |
| 2 | Chớp mắt 3 frame | 0 ✔ |
| 3 | Nhắm 4 frame (dưới ngưỡng 5) | 0 ✔ |
| 4 | Nhắm 20-35 và nhãn đúng `closed` | 0 ✔ |
| 5 | Người đeo kính, EAR lúc mở ~0,15 cả clip | 0 ✔ (ngưỡng chung 0,2 sẽ cờ nhầm cả clip, xem test đối chứng) |

**Trên dữ liệu thật**
- Lô luyện CAB-L01: 1 cờ (cab_9004 142-159), khớp đáp án "eye ghi open trong khi mắt nhắm thật". Clip đeo kính cab_9002 (ca bẫy, EAR mở ~0,21) không bị cờ.
- Lô chấm CAB-B01: 2 cờ.
  - cab_1004 92-109 là nhãn sai, mắt nhắm thật (I-105).
  - cab_1003 154-171 là điểm sai do lóa kính, nhãn đúng (I-104). Đây là ca cờ đúng nhưng chỗ cần sửa là điểm, không phải nhãn.
