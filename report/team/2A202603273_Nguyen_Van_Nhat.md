# Báo cáo cá nhân · Day 23

- MSSV: 2A202603273
- Họ và tên: Nguyễn Văn Nhất
- Tên nhóm: Nhóm 99
- Phần việc: TV1, hồ sơ (Ô 1–3), tích hợp script, chạy report và soát hồ sơ nộp

## Phần việc và bằng chứng

### 1. Quy tắc hồ sơ trong `src/kiem_cabin.py`

Em dùng trợ lý AI (Claude Code) để viết code theo guideline, như README cho phép. Sau đó em chạy thử trên lô luyện và đối chiếu từng cờ với bảng hồ sơ. Prompt và cách thử của nhóm nằm trong `ket-qua/prompt_ai.md`.

| Hàm | Quy tắc | Điểm phải nắm |
| --- | --- | --- |
| `hoso_danh_tinh` | `danh_tinh_ten`, `danh_tinh_gps`, `danh_tinh_bien_so` | Thay bản cơ bản. Bắt tên dạng `Ho_Ten` và `ho.ten.dem` viết thường. Cờ toạ độ theo cặp số thập phân, nên ghi chú "GPS tắt khi thu" không bị cờ nhầm |
| `todo1_hoso_phieu` | `thieu_phieu`, `phieu_khong_ton_tai`, `phieu_sai_nguoi`, `phieu_khong_hop_le` | Chỉ xét clip `source=real`. Phiếu hợp lệ cần đủ 6 ô tick, `nguoi_tick = nguoi_tham_gia` và chưa rút. Đã bỏ `hoso_thieu_phieu_co_ban` khỏi `main()`, vì hàm này cờ nhầm 21 dòng synthetic trên lô luyện |
| `todo2_hoso_chia_tap_ma_tran` | `synth_trong_test`, `ro_ri_nguoi`, `o_thieu` | Rò rỉ báo theo `person_id`. Ma trận duyệt đủ 15 ô `phu_kien × light`, kể cả ô có 0 clip |

**Trên lô luyện CAB-L01**, phần hồ sơ bắt đủ 11/11 lỗi bắt buộc và không còn cờ nhầm ca bẫy (synthetic không phiếu, "GPS" không có toạ độ). Cả script đạt precision 100% và recall 100% (26/26) ở phần bắt buộc.

### 2. Xác nhận cờ hồ sơ trên CAB-B01

Em đối chiếu cả 29 cờ hồ sơ với `manifest.csv`, `phieu_dong_y.csv`, `chia_tap.csv` và `nguoi_tham_gia.csv`, rồi gộp thành 16 issue I-001 đến I-016. Tất cả đều là lỗi thật.

| Issue | Bằng chứng | Việc cần làm |
| --- | --- | --- |
| I-001, I-002 | Tên thật trong tên file: `Nguyen_Van_An_ngap.mp4`, `tran.thi.binh_dms03.mp4` | Đổi tên theo mã người |
| I-003, I-004 | Toạ độ trong ghi chú của `cab_2078` (không có chữ GPS) và `cab_2252` | Xoá toạ độ |
| I-005 | Biển số `30A-512.34` trong ghi chú của `cab_2276` | Xoá biển số |
| I-006, I-007 | `cab_2033` ("phiếu gửi sau") và `cab_2275` ("đã đồng ý miệng") không có `consent_id` | Giữ ngoài gói tới khi có phiếu |
| I-008 | C021 có `trang_thai = da_rut`, 5 clip của P021 vẫn trong manifest | Xoá clip và nhãn, ghi log, báo team model |
| I-009, I-010 | C026 thiếu tick `rut_lai`, C045 có `nguoi_tick = nhan_vien` | Xin lại phiếu |
| I-011 | `cab_2094` ghi `person_id = P002` nhưng `consent_id = C001` là phiếu của P001 | Mở clip xác định đúng người |
| I-012 | P002 có 1 clip train và 5 clip test | Đưa về một tập, sau khi xử lý I-011 |
| I-013 | `syn_0001` đến `syn_0003` nằm ở test | Chuyển về train |
| I-014 đến I-016 | Ô `khau_trang` × `nang_gat` / `dem_ir` / `ham` có 0 / 7 / 8 clip thật, mục tiêu 10 | Thu thêm clip |

### 3. Tích hợp và soát hồ sơ nộp

- Chạy `python src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv` ra 67 cờ. Chạy lại cho kết quả trùng từng byte với file trong repo.
- **Sửa định dạng `issue_list.csv`** theo phát hiện của Đặng Thu Thúy ở I-402. Khi kiểm cả file, em thấy thêm I-111, I-307 và I-406 cũng có dấu phẩy không nằm trong ngoặc kép, làm dòng bị đẩy thành 12 cột. Đã sửa cả 4 dòng; kiểm lại 49/49 dòng đủ 11 cột.
- **Bổ sung kiểm frame mất toàn bộ landmark** vào TODO-5 theo góp ý của Nguyễn Ngọc Đồng. Hai lô hiện không có frame nào như vậy, nên report không đổi.
- Cập nhật I-403 theo việc Trần Đức Kỳ ghi: sửa cả box #194, không chỉ scope.
- Đưa 5 báo cáo cá nhân vào `report/team/`, điền `TEAM.md` và chốt vai TV1–TV5.
- Chạy `python -m unittest discover tests`: 11/11 test đạt.

## Điều rút ra

**Một cờ cần kiểm tay: I-011 và I-012.** Script báo hai lỗi khác loại trên cùng một người. `cab_2094` dùng phiếu C001 của P001 (`phieu_sai_nguoi`), và P002 có clip ở cả train lẫn test (`ro_ri_nguoi`). Nếu sửa máy móc theo cờ, nhóm sẽ chuyển cả 6 clip của P002 về một tập. Nhưng nếu người trong `cab_2094` thật ra là P001 thì `person_id` mới là chỗ sai: sửa nó thì phiếu đúng người, đồng thời bớt một clip rò rỉ. Vì vậy em ghi I-012 phải xử lý **sau** I-011, và người kiểm phải mở clip trước khi đổi bảng. Đây là ví dụ cho điều "báo cáo là câu hỏi" trong README.

**Một lỗi em đã bỏ lọt.** Lần kiểm CSV đầu tiên em chỉ kiểm ô trống, nên không phát hiện dòng bị đẩy thừa cột. Thúy mở file bằng mắt mới thấy. Từ nay em kiểm số cột của từng dòng bằng `csv.reader`, không chỉ đọc qua `DictReader`, trước khi chốt bất kỳ tệp nộp nào.
