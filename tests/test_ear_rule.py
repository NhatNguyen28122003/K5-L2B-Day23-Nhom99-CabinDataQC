"""Bộ thử 5 SAI / 5 ĐÚNG cho quy tắc ear_vs_nhan (TODO-4), nộp kèm ket-qua/prompt_ai.md.

Chạy: python -m unittest tests/test_ear_rule.py -v
Dữ liệu là toạ độ giả lập (không có ảnh, không có người thật).
"""
import sys
import unittest
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import kiem_cabin as qc

N = 60  # frame mỗi clip giả


def mat(cx, cy, rong, cao, ids):
    """8 điểm mắt: khoé trái, 3 điểm mí trên, khoé phải, 3 điểm mí dưới (đúng thứ tự Bài 3)."""
    k1, t1, t2, t3, k2, d3, d2, d1 = ids
    h = rong / 2
    return {k1: (cx - h, cy), t1: (cx - h / 2, cy - cao), t2: (cx, cy - cao), t3: (cx + h / 2, cy - cao),
            k2: (cx + h, cy), d3: (cx + h / 2, cy + cao), d2: (cx, cy + cao), d1: (cx - h / 2, cy + cao)}


def tao_clip(cao_trai, cao_phai, nhan_eye):
    """cao_* , nhan_eye: list độ dài N. Trả về dữ liệu L tối thiểu cho todo4_dms_ear."""
    L = {"frames": {"c": []}, "diem": defaultdict(list)}
    for f in range(N):
        L["frames"]["c"].append({"clip": "c", "frame": str(f), "eye": nhan_eye[f]})
        pts = {**mat(300, 200, 40, cao_trai[f], range(14, 22)), **mat(400, 200, 40, cao_phai[f], range(22, 30))}
        for pid, (x, y) in pts.items():
            L["diem"][("c", f)].append({"point_id": str(pid), "x": f"{x:.1f}", "y": f"{y:.1f}",
                                        "occluded": "0", "outside": "0"})
    return L


def chay(L):
    qc.FLAGS.clear()
    qc.todo4_dms_ear(L)
    return [f for f in qc.FLAGS if f["quy_tac"] == "ear_vs_nhan"]


MO, NHAM = 6.0, 0.8           # nửa chiều cao mắt (px): mở / nhắm
KINH = 3.0                    # người đeo kính: EAR lúc mở ~0,15 (mắt mở ~0,30)
OPEN = ["open"] * N


def doan(nen, gia_tri, a, b):
    return [gia_tri if a <= i <= b else nen for i in range(N)]


SAI = {  # mỗi ca phải ra đúng 1 cờ
    "nham 10 frame ma ghi open": (doan(MO, NHAM, 20, 29), doan(MO, NHAM, 20, 29), OPEN),
    "nham dung 5 frame (nguong)": (doan(MO, NHAM, 30, 34), doan(MO, NHAM, 30, 34), OPEN),
    "chi mat trai sup (loa kinh)": (doan(MO, NHAM, 10, 25), [MO] * N, OPEN),
    "chi mat phai sup": ([MO] * N, doan(MO, NHAM, 40, 50), OPEN),
    "nguoi deo kinh nham ma ghi open": (doan(KINH, 0.5, 15, 24), doan(KINH, 0.5, 15, 24), OPEN),
}
DUNG = {  # mỗi ca phải ra 0 cờ
    "mo binh thuong": ([MO] * N, [MO] * N, OPEN),
    "chop mat 3 frame": (doan(MO, NHAM, 20, 22), doan(MO, NHAM, 20, 22), OPEN),
    "nham 4 frame (duoi nguong 5)": (doan(MO, NHAM, 20, 23), doan(MO, NHAM, 20, 23), OPEN),
    "nham va ghi closed": (doan(MO, NHAM, 20, 35), doan(MO, NHAM, 20, 35), doan("open", "closed", 20, 35)),
    "deo kinh, EAR mo thap ca clip": ([KINH] * N, [KINH] * N, OPEN),
}


class EarRuleTest(unittest.TestCase):
    def test_5_ca_sai_ra_5_co(self):
        for ten, (t, p, e) in SAI.items():
            with self.subTest(ten):
                self.assertEqual(len(chay(tao_clip(t, p, e))), 1)

    def test_5_ca_dung_ra_0_co(self):
        for ten, (t, p, e) in DUNG.items():
            with self.subTest(ten):
                self.assertEqual(chay(tao_clip(t, p, e)), [])

    def test_nguong_chung_02_co_nham_nguoi_deo_kinh(self):
        """Đối chứng: EAR lúc mở của người đeo kính ~0,15 < 0,2 -> ngưỡng chung sẽ cờ nhầm cả clip."""
        L = tao_clip([KINH] * N, [KINH] * N, OPEN)
        d = qc.diem_dung_duoc(L, "c", 0)
        self.assertLess(qc.ear_mat(d, "mattrai"), 0.2)


if __name__ == "__main__":
    unittest.main()
