# Báo cáo cá nhân · Day 23

- MSSV: 2A202603324
- Họ và tên: Nguyễn Quốc Hưng
- Tên nhóm: Nhóm 99

## Phần việc và bằng chứng

Phụ trách **Bài 3 — điểm mặt 50** (TV3 trong `TEAM.md`): TODO-5 trong `src/kiem_cabin.py`
(hàm `todo5_bai3_cau_truc`), cộng quy tắc vị trí Bài 3 (`tuychon_bai3_vi_tri`).

- Dựng đủ 4 mã quy tắc theo `docs/ma-quy-tac.md`: `trung_point_id`, `thieu_skeleton`, `occ_va_out`,
  `dao_trai_phai`. Trái/phải tính theo **ảnh**: trung bình x của `mattrai` (14–21) phải nhỏ hơn
  `matphai` (22–29), `longmaytrai` (0–4) nhỏ hơn `longmayphai` (5–9). Gộp frame liền nhau bằng
  `gop_frame()` để báo theo đoạn `a-b`.
- `occ_va_out` yêu cầu **đồng thời** `occluded=1` và `outside=1`. Nhờ vậy không cờ nhầm ca hợp lệ
  CAB-L01-012 (khẩu trang: môi Outside, `mouth=occluded` là đúng) — nếu dùng "hoặc" thì cả clip
  720 frame sẽ bị cờ oan.
- Trên lô luyện `CAB-L01`: bắt đủ **3/3 lỗi Bài 3 bắt buộc** (`trung_point_id` – CAB-L01-007,
  `occ_va_out` – CAB-L01-008, `dao_trai_phai` – CAB-L01-004), recall phần Bài 3 = 100%, không cờ nhầm.
  Hai quy tắc vị trí bắt thêm CAB-L01-002 (`nhay_diem`) và CAB-L01-011 (`diem_ngoai_hop`) ở phần điểm cộng.
- Trên lô chấm `CAB-B01`: 4 cờ Bài 3 mức `cao` (`cab_1002` 30-60, `cab_1005` 200-209, `cab_1006` 220-230
  và 20-80) cùng 2 cờ nâng cao mức `thap`. Đã mở frame xác nhận toàn bộ, lập issue `I-201` đến `I-204`
  trong `ket-qua/issue_list.csv`, ảnh cắt ở `ket-qua/issue/` (`xem_cab_1002_f40.jpg`,
  `xem_cab_1005_f205.jpg`, `xem_cab_1006_f225.jpg`, `xem_cab_1006_f50.jpg`).
- Viết mục 3 "Rủi ro đã biết" của Ô 4 trong `report/team/group_report.md`.
- Kiểm chéo cho #4 (mặt nạ dây): tự tính lại diện tích chồng của mọi cặp mặt nạ trong 40 ảnh —
  cặp `diagonal`/`lap` bình thường chỉ chồng khoảng 14%, riêng ann 131/132 ảnh 19 chồng 92%, đúng
  bằng cờ `mat_na_trung`. Ngưỡng 30% của #4 là hợp lý. Ba cờ mặt nạ đều khớp, không phải sửa.

## Điều rút ra

Issue `I-204` (`cab_1006` frame 20-80): script cờ `thieu_skeleton` vì không có dòng nào cho
`longmayphai` (5–9) trong 61 frame. Lô luyện không có lỗi loại này nên lúc viết mình chỉ dựa vào
guideline, chưa gặp ca thật. Mở `xem_cab_1006_f50.jpg` mới thấy nguyên nhân: có vật che nửa **trái**
ảnh, nhưng lông mày **phải** vẫn nhìn rõ, nên người gán bỏ trống là sai. Guideline Day 21 yêu cầu bị
che thì vẫn đặt điểm rồi đánh `occluded`, chứ không xoá dòng. Vì vậy `viec_can_lam` mình ghi là bổ
sung đủ 5 điểm, không phải chấp nhận thiếu.

Lỗi mình biết là có thể bỏ lọt: `dao_trai_phai` so **trung bình x** của cả skeleton, nên nếu người gán
chỉ đảo vài điểm trong cùng một mắt mà trung bình vẫn đúng thứ tự thì script im lặng. `nhay_diem` cũng
lấy trung vị khoảng dịch chuyển nên một điểm lạc đơn lẻ sẽ bị chìm (mình cố ý làm vậy để tránh cờ nhầm,
và để `diem_ngoai_hop` bắt ca đó). Trước mắt xử lý bằng cách lấy mẫu mở frame; về lâu dài nên kiểm thứ
tự x bên trong từng vòng kín của mắt, thay vì chỉ so hai skeleton với nhau.
