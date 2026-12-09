# Báo cáo cá nhân · Day 23

- **MSSV** 2A202603291
- **Họ và tên** Nguyễn Ngọc Đồng
- **Tên nhóm** Nhóm 99
- **Phần việc** TV3, QC điểm mặt Bài 3 và mục rủi ro Ô 4

## Phần việc và bằng chứng

Em phụ trách TODO-5 trong `src/kiem_cabin.py`. Phần kiểm tra gom điểm theo clip, frame và group, rồi kiểm Point ID lặp, skeleton thiếu hẳn, điểm vừa Occluded vừa Outside, và thứ tự trái/phải theo ảnh của mắt và lông mày. Các frame liền nhau gặp cùng quy tắc được gộp thành một đoạn `a-b`. Trên lô luyện CAB-L01, TODO-5 bắt đủ **3/3 lỗi Bài 3 bắt buộc**.

| Issue | Bằng chứng trên CAB-B01 | Cách xử lý đề xuất |
| --- | --- | --- |
| I-201 | `cab_1002`, frame 30–60, nhóm điểm mắt và lông mày bị đảo trái/phải. Ảnh minh họa frame 40. | Gán lại Point ID theo phía trái/phải của ảnh. |
| I-202 | `cab_1005`, frame 200–209. Tại frame 205, group F1 có ID 20 hai lần và thiếu ID 21. | So vị trí hai điểm với thứ tự quanh mắt rồi sửa ID lặp. |
| I-203 | `cab_1006`, frame 220–230, điểm 27 có cả hai cờ Occluded và Outside. Tại frame 225, tọa độ trong CSV là `(694.3, 379.7)`. | Kiểm tra từng frame và gán trạng thái phù hợp với mức nhìn thấy của điểm. |
| I-204 | `cab_1006`, frame 20–80, thiếu cả nhóm `longmayphai` (ID 5–9). Ảnh frame 50 cho thấy lông mày này vẫn nhìn thấy. | Bổ sung năm điểm và kiểm trạng thái từng điểm theo ảnh. |

Em cũng đối chiếu ca **I-104** ở `cab_1003`, frame 154–171. Biểu đồ EAR xuống thấp ở mắt trái ảnh, trong khi ảnh frame 160 cho thấy mắt vẫn mở và tròng kính có vệt lóa. Đề xuất giữ `eye=open` và rà lại điểm mí của mắt trái.

Bằng chứng nằm trong [danh sách issue của nhóm](https://github.com/NhatNguyen28122003/K5-L23-Day23-Nhom99-CabinDataQC/blob/017134000763ceaeda20593938227f411c8996c5/ket-qua/issue_list.csv#L21-L32) và [mã nguồn TODO-5](https://github.com/NhatNguyen28122003/K5-L23-Day23-Nhom99-CabinDataQC/blob/017134000763ceaeda20593938227f411c8996c5/src/kiem_cabin.py#L313-L342).

## Điều rút ra và nội dung gửi tổng hợp Ô 4

Một cờ EAR thấp có thể do mắt nhắm hoặc do điểm mí bị lệch. Với I-104, việc xem cả ảnh và biểu đồ EAR giúp xác định nên sửa điểm mí. TODO-5 hiện duyệt các frame đã có dòng trong bảng điểm mặt, nên có thể bỏ lọt frame còn box mặt nhưng mất toàn bộ landmark. Để phát hiện trường hợp này, có thể đối chiếu khóa `(clip, frame)` giữa `frames.csv` và `face_points.csv` trước khi chạy các quy tắc cấu trúc.
