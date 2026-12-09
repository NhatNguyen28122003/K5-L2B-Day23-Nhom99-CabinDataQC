# Phân công nhóm · Day 23 Cabin Data QC (5 người)

> ## Trạng thái: đã có bản làm đầy đủ, việc bây giờ là REVIEW
> Script, report, issue list, Ô 4 và prompt AI đã có trong repo. Mỗi người **review phần mang mã của mình** (bảng bên dưới; TV1–TV5 khớp `TEAM.md` và cột `nguoi_xu_ly` của issue list):
> 1. Đọc code TODO của mình trong `src/kiem_cabin.py` và giải thích được từng quy tắc. Coach hỏi từng người.
> 2. Mở lại ảnh bằng chứng của các issue mang mã mình (`ket-qua/issue/*.jpg` hoặc `python src/xem.py ...`). Đồng ý hoặc sửa cột `quyet_dinh`, `viec_can_lam`.
> 3. Chạy `python -m unittest discover tests` và `python src/cham_report.py r_luyen.csv luyen/dap_an_CAB-L01.csv` (lô luyện).
> 4. Điền MSSV và họ tên vào `TEAM.md`. Viết báo cáo cá nhân `report/team/<MSSV>_<HoTen>.md` và Ô 5 (`local/`) **tự viết, không copy**.
> 5. **Nếu sửa code thì báo TV1** để chạy lại `ket-qua/report_CAB-B01.csv` và cập nhật Ô 4.
>
> Phần dưới là kế hoạch làm ban đầu, giữ lại để tham khảo cách chia việc.

> Đọc hết file này trước khi bắt tay vào làm. Đề đầy đủ: `README.md`, mã quy tắc: `docs/ma-quy-tac.md`, điểm: `RUBRIC.md`.
> **Hạn nội bộ:** code xong trước ……, issue xong trước ……, push bản cuối trước …… (hạn LMS: trước buổi Day 24).

## Mục tiêu chung

- Hoàn thành TODO-1 → TODO-7 trong `src/kiem_cabin.py`.
- Trên lô luyện `luyen/CAB-L01`, phần bắt buộc phải đạt **recall ≥ 80% và precision ≥ 70%**. Để được đủ 40 điểm script trên lô chấm, cần **recall ≥ 85% và precision ≥ 75%**.
- Bản gốc hiện tại mới đạt 30 cờ, precision 26,7%, recall 30,8%, tức 0/40 điểm.
- Lô chấm `lo/CAB-B01`:
  - Tạo `ket-qua/report_CAB-B01.csv`.
  - Xác nhận **≥ 20 cờ**, gồm **mọi cờ OMS mức `cao`**.
  - Hoàn thành Ô 4, `prompt_ai.md`, báo cáo cá nhân và Ô 5.

## Bảng phân công

| # | Thành viên (MSSV) | Phần | Code | Kiểm tay → issue_list | Viết thêm | Kiểm chéo cho |
|---|---|---|---|---|---|---|
| 1 | ……… | **Hồ sơ + tích hợp (trưởng kỹ thuật)** | TODO-1, TODO-2 (+ danh tính nâng cao) | Cờ hồ sơ: phiếu, chia tập, ma trận. Mã issue **I-001…I-099** | Ghép code, sửa `main()`, chạy report cuối, soát fork, điền `TEAM.md` | #2 |
| 2 | ……… | **DMS sự kiện** | TODO-3, TODO-4 (+ MAR/kịch bản) | Cờ DMS sự kiện và EAR. Mở video bằng `xem.py dms`/`ear`. Mã **I-101…** | `ket-qua/prompt_ai.md` (quy tắc EAR) | #3 |
| 3 | ……… | **Bài 3 điểm mặt** | TODO-5 (+ vị trí Bài 3) | Cờ Bài 3. Mã **I-201…** | Mục 3 "Rủi ro đã biết" của Ô 4 | #4 |
| 4 | ……… | **OMS Bài 2: mặt nạ dây** | TODO-6 | Cờ OMS mức cao: `thieu_thuoc_tinh`, `tre_ghe_lai`, `trung_ghe`, mặt nạ. Mã **I-301…** | Ô 4, mục 1, 2, 4 và **quyết định lô** | #5 |
| 5 | ……… | **OMS Bài 4: pose** | TODO-7 (+ OMS nâng cao) | Cờ OMS pose mức cao. Mã **I-401…** | Gom ảnh cắt vào `ket-qua/issue/`, hỗ trợ #4 làm Ô 4 | #1 |

**Ai cũng phải làm:**
- Viết báo cáo cá nhân `report/team/<MSSV>_<HoTen>.md` theo `mau/bao_cao_ca_nhan.md`.
- Điền Ô 5: copy `mau/tu_cham.csv` thành `local/tu_cham_<MSSV>.csv`. **Không commit file này**, tự nộp lên LMS.
- **Tự nộp URL fork public** trên LMS bằng tài khoản của mình.

Trên lô luyện, mỗi phần có số lỗi bắt buộc như sau. Dùng con số này để tự đo phần mình:

| Phần | Số lỗi bắt buộc | Mã quy tắc cần sinh ra |
|---|---|---|
| Hồ sơ (#1) | 11 (2 lỗi danh tính bản gốc đã bắt) | `thieu_phieu`, `phieu_khong_ton_tai`, `phieu_sai_nguoi`, `phieu_khong_hop_le`, `synth_trong_test`, `ro_ri_nguoi`, `o_thieu` |
| DMS sự kiện (#2) | 3 (+2 lỗi bảng sự kiện bản gốc đã bắt) | `su_kien_vs_frame`, `frame_thieu_su_kien`, `gia_tri_khong_hop_le`, `chong_lan`, `ear_vs_nhan` |
| Bài 3 (#3) | 3 | `trung_point_id`, `thieu_skeleton`, `occ_va_out`, `dao_trai_phai` |
| Mặt nạ (#4) | 2 | `thieu_mat_na`, `mat_na_phu_tay`, `mat_na_trung` |
| Pose (#5) | 2 | `thieu_pose`, `pose_occ_out`, `pose_thieu_scope`, `pose_dao_lr` |
| OMS Bài 1 (bản gốc) | 3 | đã bắt sẵn: `thieu_thuoc_tinh`, `tre_ghe_lai`, `trung_ghe` |

Tổng cộng 26 lỗi bắt buộc. Muốn đạt recall 80% thì cả nhóm phải bắt ít nhất 21 lỗi.

## Bước 1 · Ai cũng làm: cài đặt và chạy bản gốc

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
$env:PYTHONUTF8=1            # BẮT BUỘC trên Windows, nếu không script lỗi UnicodeEncodeError khi in chữ "cờ"
python src/kiem_cabin.py luyen/CAB-L01 --out r_luyen.csv
python src/cham_report.py r_luyen.csv luyen/dap_an_CAB-L01.csv
```

Đọc `src/cabin_chuan.py` (quy ước nhãn) và `docs/ma-quy-tac.md` (định dạng `doi_tuong`, `vi_tri`). **Sai định dạng `vi_tri` thì grader không ghép cờ với lỗi, nên mất điểm.**

## Bước 2 · Code song song, không giẫm chân nhau

Để tránh xung đột khi merge, **mỗi người viết code trong một mô-đun riêng** trong `src/`:

| Người | File của mình |
|---|---|
| #1 | `src/qc_hoso.py` |
| #2 | `src/qc_dms.py` |
| #3 | `src/qc_bai3.py` |
| #4 | `src/qc_matna.py` |
| #5 | `src/qc_pose.py` |

Mỗi hàm nhận `(L, flag)`. Ví dụ:

```python
# src/qc_dms.py
def todo3(L, flag):
    ...
    flag("dms", clip, f"{a}-{b}", "frame_thieu_su_kien", "cao", "DMS", "eye=closed 44 frame, không có sự kiện")
```

Chỉ **#1** sửa `src/kiem_cabin.py`. #1 nối từng hàm TODO sang mô-đun của từng người:

```python
import qc_dms
def todo3_dms_su_kien_vs_frame(L):
    qc_dms.todo3(L, flag)
```

**Quy trình Git:**
- Mỗi người làm trên branch riêng: `todo-hoso`, `todo-dms`, `todo-bai3`, `todo-matna`, `todo-pose`.
- Xong phần nào thì mở PR vào `main`. #1 merge.
- **Không sửa file của người khác** và **không sửa dữ liệu** trong `luyen/` hoặc `lo/`.

**Tự kiểm phần mình:** chạy grader trên lô luyện và xem mục "Recall theo loại lỗi" và "Ca hợp lệ bị cờ nhầm" của phần mình.

### Lưu ý theo từng người

- **#1 Hồ sơ**
  - Chỉ dòng `source=real` mới cần phiếu. Synthetic thiếu phiếu là hợp lệ: bản gốc cờ nhầm 21 dòng vì điểm này.
  - `vi_tri` dùng tên cột: `consent_id` hoặc `split`.
  - `ro_ri_nguoi` thì `doi_tuong` = person_id.
  - Ma trận phải duyệt **mọi** ô `hang × cot` trong `muc_tieu.json`, kể cả ô có 0 clip. `vi_tri` dạng `khau_trang|ham`.
  - Sau khi xong TODO-1, **bỏ `hoso_thieu_phieu_co_ban` khỏi `main()`**.
- **#2 DMS**
  - `runs()` trả về chỉ số trong danh sách, không phải số frame. Phải đổi sang cột `frame`.
  - Ngưỡng EAR **tính theo từng clip, từng mắt**: lấy 45% trung vị EAR ở các frame `eye=open`. Đoạn phải dài ≥ 5 frame. Người đeo kính có EAR thấp hơn, nên ngưỡng chung sẽ cờ nhầm cả clip.
- **#3 Bài 3**
  - Trái/phải **tính theo ảnh**: x trung bình của `mattrai` (14–21) phải nhỏ hơn `matphai` (22–29). Tương tự lông mày 0–4 so với 5–9.
  - Dùng `gop_frame()` để báo theo đoạn `a-b`.
- **#4 Mặt nạ**
  - `vi_tri` dạng `ann=<id>`; nhiều id thì nối bằng `;`.
  - Thiếu mặt nạ: cờ `ann=<person>`.
  - Phủ tay: cờ `ann=<mask>;<person>`. Chỉ xét cổ tay (pose 10, 11) **Visible**.
  - Trùng: diện tích chồng > 30% diện tích mặt nạ nhỏ hơn. Vẽ polygon bằng `PIL.ImageDraw` rồi so pixel bằng numpy.
- **#5 Pose**
  - L = số lẻ = bên trái ảnh. Chỉ kiểm vai (`x(7) < x(6)`) và hông (`x(13) < x(12)`). **Không kiểm cổ tay**, vì khoanh tay là hợp lệ.
  - `pose_thieu_scope`: dưới 6 điểm Visible, còn mốc đầu 1–5, mà `scope` khác `UNCERTAIN_SCOPE`.

## Bước 3 · Ghép và chạy lô chấm (#1)

1. Merge đủ 5 branch, chạy lô luyện và gửi kết quả precision/recall vào nhóm.
2. Đạt ngưỡng thì chạy lô chấm:
   ```powershell
   python src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv
   python -m unittest tests/test_qc.py
   ```
3. Commit report và **báo cả nhóm: ĐÓNG BĂNG CODE**. Từ lúc này không sửa script nữa. Nếu buộc phải sửa, chạy lại report và mọi người kiểm lại issue bị ảnh hưởng.

## Bước 4 · Xác nhận cờ: mở ảnh rồi mới quyết

```powershell
python src/xem.py oms lo/CAB-B01 <image_id>
python src/xem.py dms lo/CAB-B01 <clip> <frame>     # cờ theo đoạn: chọn 1 frame nằm trong đoạn
python src/xem.py ear lo/CAB-B01 <clip>
```

- Mỗi người xác nhận cờ phần mình. Tổng cả nhóm phải **≥ 20 cờ**.
- Mọi cờ OMS mức `cao` đều phải có trong danh sách (#4 và #5 chia nhau). Phần còn lại lấy mẫu: hồ sơ khoảng 4, DMS khoảng 4, Bài 3 khoảng 3.
- Thêm vào **một file chung** `ket-qua/issue_list.csv` (copy từ `mau/issue_list.csv`, **xoá 2 dòng ví dụ**). Dùng đúng dải mã issue của mình để không trùng.
- Điền đủ các cột: vị trí, ảnh cắt hoặc tọa độ, điều khoản guideline, quyết định (`loi_that` hoặc hợp lệ), việc cần làm, người xử lý.
- Cờ hồ sơ: ghi tên bảng, khoá dòng và tên cột, ví dụ `phieu_dong_y.csv · C015 · lien_he`.
- Ảnh cắt lưu trong `ket-qua/issue/`. Đường dẫn ghi tương đối từ gốc repo.

**Các ca hợp lệ, đừng kết luận là lỗi:**
- Trẻ có `can_review=true`.
- Trẻ trong ghế trẻ em cùng seat.
- Người lớn bế trẻ.
- Ghi chú "GPS tắt" (không có tọa độ).
- Synthetic không có phiếu.

## Bước 5 · Hoàn thiện và nộp

| Việc | Người | Xong khi |
|---|---|---|
| Ô 4 `report/team/group_report.md` | #4 (+#3 mục rủi ro, #5 hỗ trợ) | Số liệu **khớp report vừa tạo**. Có cách chọn mẫu, precision ước lượng, phần còn lọt. Quyết định lô dẫn mã issue |
| `ket-qua/prompt_ai.md` | #2 | Prompt đủ 4 phần. Thử 5 ca sai ra 5 cờ, 5 ca đúng ra 0 cờ. Ghi chỗ phải sửa code AI |
| `TEAM.md` | #1 | Đủ tên nhóm, lớp, URL fork, MSSV, phần việc, người kiểm chéo (lấy từ bảng trên) |
| Kiểm chéo | Theo cột "Kiểm chéo cho" | Đọc code và 3 issue của người được giao, góp ý trong PR hoặc nhóm chat |
| Soát và push | #1 | `git status --short` sạch, không có `.venv/`, `local/`, `r_luyen.csv`. Push xong báo nhóm |
| Báo cáo cá nhân, Ô 5, nộp URL | **Mỗi người** | File trong `report/team/`, Ô 5 lên LMS, URL fork lên LMS |

## Checklist cuối (#1 tick trước khi báo nộp)

- [ ] Lô luyện: recall ≥ 80%, precision ≥ 70% (ghi số vào nhóm chat)
- [ ] `ket-qua/report_CAB-B01.csv` sinh từ **đúng** code đang ở commit cuối
- [ ] `ket-qua/issue_list.csv` có ≥ 20 dòng, đủ mọi cờ OMS mức cao, không còn dòng ví dụ
- [ ] `report/team/group_report.md` khớp số liệu report
- [ ] `ket-qua/prompt_ai.md` đầy đủ
- [ ] `TEAM.md` đầy đủ, 5 báo cáo cá nhân trong `report/team/`
- [ ] Fork **public**, đúng tên `K5-<Level>-DAY23-<TenNhom>-CabinDataQC`
- [ ] 5/5 người đã nộp URL fork và Ô 5 trên LMS
