# Nhóm Day 23 · Cabin Data QC

- Tên nhóm: Nhóm 99
- Level/lớp: L2B
- URL fork public: https://github.com/NhatNguyen28122003/K5-L2B-Day23-Nhom99-CabinDataQC

Mã TV1–TV5 dùng trong `ket-qua/issue_list.csv` (cột `nguoi_xu_ly`) và `PHAN_CONG.md`.

| Mã | MSSV | Họ và tên | Phần việc | Người kiểm chéo |
| --- | --- | --- | --- | --- |
| TV1 | 2A202603273 | Nguyễn Văn Nhất | Hồ sơ: TODO-1, TODO-2, danh tính · tích hợp script, chạy report, soát fork | TV2 (Nguyễn Quốc Hưng) |
| TV2 | 2A202603324 | Nguyễn Quốc Hưng | DMS sự kiện: TODO-3, TODO-4, MAR/kịch bản · `ket-qua/prompt_ai.md` | TV3 (Nguyễn Ngọc Đồng) |
| TV3 | 2A202603291 | Nguyễn Ngọc Đồng | Bài 3 điểm mặt: TODO-5, vị trí Bài 3 · mục rủi ro Ô 4 | TV4 (Đặng Thu Thúy) |
| TV4 | 2A202603263 | Đặng Thu Thúy | OMS Bài 2 mặt nạ dây: TODO-6 · Ô 4 và quyết định lô | TV5 (Trần Đức Kỳ) |
| TV5 | 2A202603277 | Trần Đức Kỳ | OMS Bài 4 pose: TODO-7, OMS nâng cao · ảnh bằng chứng `ket-qua/issue/` | TV1 (Nguyễn Văn Nhất) |

| Việc | Người phụ trách | Bằng chứng |
| --- | --- | --- |
| Setup và tích hợp script | Nguyễn Văn Nhất | `src/kiem_cabin.py`. Lô luyện đạt precision 100%, recall 100% (26/26) phần bắt buộc |
| Đối chiếu cờ DMS, OMS và hồ sơ | Nhất (hồ sơ), Hưng và Đồng (DMS), Thúy và Kỳ (OMS) | `ket-qua/issue_list.csv` 49 dòng, `ket-qua/issue/*.jpg` |
| Tổng hợp Ô 4 và quyết định lô | Đặng Thu Thúy | `report/team/group_report.md`: HOLD |
| Soát fork và hồ sơ nộp | Nguyễn Văn Nhất | `git status` sạch, `ket-qua/report_CAB-B01.csv` khớp code ở commit cuối |

Báo cáo cá nhân nằm trong `report/team/<MSSV>_<HoTen>.md`. Ô 5 (`tu_cham_<MSSV>.csv`) mỗi người tự nộp riêng trên LMS, không đưa lên repo.
