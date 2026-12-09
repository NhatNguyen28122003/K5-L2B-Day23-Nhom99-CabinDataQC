# Báo cáo cá nhân · Day 23

- MSSV **2A202603263**
- Họ và tên **Đặng Thu Thúy**
- Nhóm **99 · TV4**, OMS Bài 2, Ô 4 và quyết định lô

## Phần việc và bằng chứng

### 1. Đọc và kiểm lại TODO-6

- **`thieu_mat_na`.** Với `belt=fastened`, tìm mặt nạ `part=diagonal` cùng ghế hoặc có hơn nửa số pixel trong box người. Nếu đã có pose và cả hai vai đều không Visible, dùng ảnh để rà lại căn cứ gán `belt`. Cờ thiếu dùng ID người ở cột `vi_tri`, như `ann=117` của I-304.
- **`mat_na_phu_tay`.** Đổi polygon dây chéo thành ảnh nhị phân. Xét hai cổ tay pose 10 và 11 có tọa độ và ở trạng thái Visible. Nếu pixel tại cổ tay thuộc mặt nạ, ghi `ann=<mask>;<person>`, như `ann=146;145` của I-306.
- **`mat_na_trung`.** Chia số pixel giao cho diện tích mặt nạ nhỏ hơn. Chỉ cờ khi tỷ lệ **lớn hơn 30%**. I-305 có hai mặt nạ lap của S1 chồng khoảng 92%. [Mã TODO-6](../../src/kiem_cabin.py#L373).

Chạy lại phần OMS Bài 2 trên CAB-L01 bắt **2/2** lỗi có trong đáp án. Toàn bộ phần bắt buộc đạt
precision **100%**, recall **100% (26/26)**. Bộ test sẵn có chạy **11/11**. Chín ca dựng thêm cho TODO-6 đều đạt,
gồm hai ca chồng đúng 30% và chồng 40% để kiểm điều kiện tại ngưỡng. Khi chạy lại CAB-B01, report trùng từng byte
với CSV của nhóm ở commit `0171340`. [Report CAB-B01](../../ket-qua/report_CAB-B01.csv).

### 2. Xác nhận cờ phụ trách và quyết định lô

| Issue | Ảnh / annotation | Xác nhận và việc cần làm |
| --- | --- | --- |
| I-301 | 3 / 15, 18 | Hai người lớn bị gán cùng S5. Đổi #18 về S4 theo hông và mặt nạ dây. |
| I-302 | 9 / 51 | Người lái hình người lớn ở S1 bị gán `child`. Sửa `age=adult`. |
| I-303 | 12 / 85 | Thiếu thuộc tính `belt`. Dây chéo nhìn thấy và có mask #86 nên điền `fastened`. |
| I-304 | 17 / 117 | S2 chỉ có mặt nạ dây ngang. Bổ sung mặt nạ chéo theo dây nhìn thấy. |
| I-305 | 19 / 131, 132 | Hai mặt nạ dây ngang S1 chồng khoảng 92%. Giữ polygon bám dây tốt hơn và bỏ nhãn dư. |
| I-306 | 21 / 146, 145 | Mask #146 phủ cổ tay 10 của #145 tại khoảng (996,8 px, 597 px). Cắt phần tay khỏi mask. |
| I-307 | 33 / 219 | Ngực bị che, cả hai vai Occluded, chưa đủ căn cứ gán `fastened`. Sửa `belt=unknown`. |

Bảy issue đều là lỗi thật. Nhóm sinh 20 cờ OMS, gồm 10 cờ mức cao. Sáu cờ mức cao thuộc TV4
và bốn cờ mức cao thuộc TV5. TV4 mở lại tám ảnh ngoài cờ ghi trong Ô 4, quan sát 0/8 lỗi trên hạng mục được kiểm.
Quyết định **Hold** vì còn phiếu đã rút I-008, phiếu sai người I-011 và rò rỉ train/test I-012.
Phần nhãn OMS chuyển **Rework** theo issue. [Issue list và ảnh](../../ket-qua/issue_list.csv) · [Ô 4](group_report.md).

### 3. Kiểm chéo TV5

Đọc TODO-7 và đối chiếu bốn ảnh pose với CSV. I-401 đảo cả vai và hông của #160. I-402 có điểm gối 14 của #180
đồng thời mang hai cờ `occluded` và `outside`. I-403 còn đúng 5 mốc đầu Visible và thiếu `UNCERTAIN_SCOPE`.
I-404 có person #206 ở S3 nhưng không có dòng pose tương ứng. Đồng ý với các quyết định và chỉnh định dạng CSV
ở I-402 để cột `nguoi_xu_ly` giữ đúng `TV5`. [Mã TODO-7](../../src/kiem_cabin.py#L425) · [Issue list](../../ket-qua/issue_list.csv).

## Điều rút ra

I-304 và I-307 đều có người mang `belt=fastened` mà không có mặt nạ dây chéo. Ảnh 17 thấy dây trên ngực
nên phải bổ sung polygon. Ảnh 33 bị che vùng ngực nên phải sửa thuộc tính `belt` thành `unknown`.
Tôi đối chiếu ảnh gốc trước khi quyết định vì cùng một trạng thái trong bảng có thể dẫn đến hai cách sửa.
Trước Day 24, mở lại ảnh 17, 21 và 33 để giải thích khi nào cần thêm, cắt hoặc giữ trống mặt nạ dây.
