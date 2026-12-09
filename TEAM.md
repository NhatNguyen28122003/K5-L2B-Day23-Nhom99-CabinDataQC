# Nhóm Day 23 · Cabin Data QC

- Tên nhóm: Nhóm 99
- Level/lớp: ……
- URL fork public: ……

Mã TV1–TV5 dùng trong `ket-qua/issue_list.csv` (cột `nguoi_xu_ly`) và `PHAN_CONG.md`.

| Mã | MSSV | Họ và tên | Phần việc | Người kiểm chéo |
| --- | --- | --- | --- | --- |
| TV1 | | | Hồ sơ: TODO-1, TODO-2, danh tính · tích hợp script, chạy report, soát fork | TV2 |
| TV2 | | | DMS sự kiện: TODO-3, TODO-4 · `ket-qua/prompt_ai.md` | TV3 |
| TV3 | | | Bài 3 điểm mặt: TODO-5 · mục rủi ro Ô 4 | TV4 |
| TV4 | | | OMS Bài 2 mặt nạ dây: TODO-6 · Ô 4 và quyết định lô | TV5 |
| TV5 | | | OMS Bài 4 pose: TODO-7, OMS nâng cao · ảnh bằng chứng `ket-qua/issue/` | TV1 |

| Việc | Người phụ trách | Bằng chứng |
| --- | --- | --- |
| Setup và tích hợp script | TV1 | `src/kiem_cabin.py`. Lô luyện đạt precision 100%, recall 100% (26/26) phần bắt buộc |
| Đối chiếu cờ DMS, OMS và hồ sơ | TV1 (hồ sơ), TV2 và TV3 (DMS), TV4 và TV5 (OMS) | `ket-qua/issue_list.csv` 49 dòng, `ket-qua/issue/*.jpg` |
| Tổng hợp Ô 4 và quyết định lô | TV4 | `report/team/group_report.md`: HOLD |
| Soát fork và hồ sơ nộp | TV1 | `git status` sạch, `ket-qua/report_CAB-B01.csv` khớp code ở commit cuối |
