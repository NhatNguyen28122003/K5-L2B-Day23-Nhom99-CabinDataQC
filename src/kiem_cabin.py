"""kiem_cabin.py — script QC lô cabin, Day 23 · GĐ2 (bản học viên).

Chạy:   python src/kiem_cabin.py lo/CAB-B01 --out report.csv
Chấm thử trên lô luyện:  python src/kiem_cabin.py luyen/CAB-L01 --out r.csv
                         python src/cham_report.py r.csv luyen/dap_an_CAB-L01.csv

Mỗi dòng report là MỘT CÂU HỎI cho người kiểm, chưa phải kết luận (Day 21).
Cột report: phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet
  phan      : hoso | dms | oms
  doi_tuong : hoso -> tên file / consent_id / person_id / "ma_tran"
              dms  -> mã clip        oms -> image_id
  vi_tri    : dms  -> "start-end" (frame, tính cả hai đầu), để trống nếu cấp clip
              oms  -> "ann=<id>[;<id>...]"
              hoso -> tên cột liên quan: file | ghi_chu | consent_id | split; ô ma trận: "<phu_kien>|<light>"
  muc       : cao | tb | thap

Đã có sẵn (lấy từ script trong video Day 21, 22, 23):
  hoso_danh_tinh_co_ban, hoso_thieu_phieu_co_ban, dms_bang_su_kien, oms_bai1_co_ban
Phần TODO-1 … TODO-7 là phần bắt buộc của Lab. Phần TUỲ CHỌN (+) có điểm cộng.
Được nhờ trợ lý AI viết code, nhưng: quy tắc lấy từ guideline, không để AI đoán;
chạy thử trên dòng sai cố ý và dòng đúng trước khi tin; không dán ảnh mặt vào AI.
"""
import argparse, csv, json, math, os, re, statistics
from collections import Counter, defaultdict

from cabin_chuan import (GIA_TRI, SU_KIEN, SO_FRAME_TOI_THIEU, SKELETON, SKELETON_CUA_DIEM, EAR_DIEM, GHE,
                         THUOC_TINH_PERSON, CAP_POSE, MOC_DAU, NGUONG_POSE_VISIBLE,
                         doc_csv, ear_mat, mar, runs, doc_coco)

FLAGS = []
def flag(phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet):
    FLAGS.append(dict(phan=phan, doi_tuong=str(doi_tuong), vi_tri=vi_tri, quy_tac=quy_tac,
                      muc=muc, bai=bai, chi_tiet=chi_tiet))

def gop_frame(frames, gap=1):
    """[3,4,5,9,10] -> [[3,5],[9,10]]: gộp frame liền nhau để báo theo đoạn."""
    out = []
    for f in sorted(set(frames)):
        if out and f - out[-1][1] <= gap: out[-1][1] = f
        else: out.append([f, f])
    return out

# =====================================================================
# Nạp lô — đã viết sẵn, không cần sửa
# =====================================================================
def nap_lo(lo):
    L = {}
    hd, dd, od = (os.path.join(lo, x) for x in ("hoso", "dms", "oms"))
    L["manifest"] = doc_csv(os.path.join(hd, "manifest.csv"))
    L["nguoi"] = {r["person_id"]: r for r in doc_csv(os.path.join(hd, "nguoi_tham_gia.csv"))}
    L["phieu"] = {r["consent_id"]: r for r in doc_csv(os.path.join(hd, "phieu_dong_y.csv"))}
    L["chia_tap"] = {r["file"]: r["split"] for r in doc_csv(os.path.join(hd, "chia_tap.csv"))}
    L["kich_ban"] = {r["scenario"]: r for r in doc_csv(os.path.join(hd, "kich_ban.csv"))}
    L["muc_tieu"] = json.load(open(os.path.join(hd, "muc_tieu.json"), encoding="utf-8"))
    # DMS
    L["frames"] = defaultdict(list)                    # clip -> list dòng frames.csv (đã sắp theo frame)
    for r in doc_csv(os.path.join(dd, "frames.csv")):
        L["frames"][r["clip"]].append(r)
    for c in L["frames"]:
        L["frames"][c].sort(key=lambda r: int(r["frame"]))
    L["events"] = defaultdict(list)                    # clip -> list dòng events.csv
    for r in doc_csv(os.path.join(dd, "events.csv")):
        L["events"][r["clip"]].append(r)
    L["diem"] = defaultdict(list)                      # (clip, frame) -> list dòng face_points.csv
    with open(os.path.join(dd, "face_points.csv"), newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            L["diem"][(r["clip"], int(r["frame"]))].append(r)
    # OMS
    L["coco"], L["ten_lop"] = doc_coco(os.path.join(od, "instances_default.json"))
    L["anh"] = defaultdict(list)                       # image_id -> list annotation
    for a in L["coco"]["annotations"]:
        L["anh"][a["image_id"]].append(a)
    L["pose"] = defaultdict(dict)                      # person_ann_id -> {point: dòng pose_points.csv}
    for r in doc_csv(os.path.join(od, "pose_points.csv")):
        L["pose"][int(r["person_ann_id"])][int(r["point"])] = r
    L["vung_ghe"] = json.load(open(os.path.join(od, "so_do_ghe.json"), encoding="utf-8"))["vung"]
    return L

def diem_dung_duoc(L, clip, frame):
    """dict point_id -> (x, y) cho các điểm có toạ độ và không Outside."""
    return {int(p["point_id"]): (float(p["x"]), float(p["y"]))
            for p in L["diem"][(clip, frame)] if p["x"] != "" and p["outside"] == "0"}

# =====================================================================
# ĐÃ CÓ SẴN — bản cơ bản theo video
# =====================================================================
def hoso_danh_tinh_co_ban(L):
    """Video Day 23 · chặng 2: check_danh_tinh.py. Chỉ bắt dạng Ho_Ten và chữ GPS."""
    bt = re.compile(r"[A-Z][a-z]+_[A-Z][a-z]+|GPS|gps")
    for r in L["manifest"]:
        if bt.search(r["file"] + " " + r["ghi_chu"]):
            flag("hoso", r["file"], "file+ghi_chu", "danh_tinh", "cao", "Ô 2", "DANH TINH")

def hoso_thieu_phieu_co_ban(L):
    """Video: ai chưa có mã phiếu thì in THIEU PHIEU. (Bản này còn ngây thơ — xem TODO-1.)"""
    for r in L["manifest"]:
        if not r["consent_id"]:
            flag("hoso", r["file"], "consent_id", "thieu_phieu", "cao", "Ô 2", "THIEU PHIEU")

def dms_bang_su_kien(L):
    """Video Day 21 · chặng 5: check_events.py (đã sửa: nhắm mắt <= 15 frame là quá ngắn)."""
    for clip, evs in L["events"].items():
        for e in evs:
            s, t, ten = int(e["start"]), int(e["end"]), e["event"]
            if t < s:
                flag("dms", clip, f"{t}-{s}", "end_nho_hon_start", "cao", "DMS", f"dòng {e['row']}: end < start")
                continue
            if t - s + 1 < SO_FRAME_TOI_THIEU.get(ten, 1):
                flag("dms", clip, f"{s}-{t}", "su_kien_qua_ngan", "cao", "DMS", f"dòng {e['row']}: {ten} {t-s+1} frame")

def oms_bai1_co_ban(L):
    """Video Day 22 (kiem_oms.py) + Day 23 (check_oms.py đã sửa: chỉ đếm person, trừ 1 người lớn + 1 trẻ)."""
    ten = L["ten_lop"]
    for img, anns in L["anh"].items():
        ghe = defaultdict(list)
        for a in anns:
            if ten[a["category_id"]] != "person":
                continue
            at = a.get("attributes", {})
            thieu = [k for k in ("seat", "age", "belt") if not at.get(k)]
            if thieu:
                flag("oms", img, f"ann={a['id']}", "thieu_thuoc_tinh", "cao", "Bài 1", "THIEU " + ",".join(thieu))
            if at.get("age") == "child" and at.get("seat") == "S1":
                flag("oms", img, f"ann={a['id']}", "tre_ghe_lai", "cao", "Bài 1", "TRE O GHE LAI")
            if at.get("seat"):
                ghe[at["seat"]].append(a)
        for s, ps in ghe.items():
            tuoi = [p.get("attributes", {}).get("age") or "chua_gan" for p in ps]
            if len(ps) > 1 and not (len(ps) == 2 and {"adult", "child"} == set(tuoi)):
                flag("oms", img, "ann=" + ";".join(str(p["id"]) for p in ps), "trung_ghe", "cao", "Bài 1", f"ghế {s}: {tuoi}")

# =====================================================================
# Hồ sơ: danh tính (thay bản cơ bản)
# =====================================================================
# Họ phổ biến, dùng cho dạng tên viết thường nối bằng dấu chấm/gạch dưới: tran.thi.binh_...
HO_PHO_BIEN = ("nguyen|tran|le|pham|hoang|huynh|phan|vu|vo|dang|bui|do|ho|ngo|duong|ly|dinh|"
               "truong|lam|mai|trinh|cao|luong|ta|ha|quach|doan|kieu|chu")
RE_TEN_HOA = re.compile(r"[A-Z][a-z]+_[A-Z][a-z]+")                       # Le_Thi_Hoa
RE_TEN_THUONG = re.compile(rf"(?<![a-z])(?:{HO_PHO_BIEN})[._][a-z]+[._][a-z]+", re.I)  # tran.thi.binh
RE_TOA_DO = re.compile(r"-?\d{1,3}\.\d{3,}\s*[,;]\s*-?\d{1,3}\.\d{3,}")  # 21.0285,105.8542
RE_BIEN_SO = re.compile(r"\b\d{2}[A-Z]{1,2}\d?-\d{3}\.?\d{2}\b")         # 30A-512.34

def hoso_danh_tinh(L):
    """Ô 2 · danh tính. Thay hoso_danh_tinh_co_ban:
    - tên thật trong tên file hoặc ghi chú (Ho_Ten hoặc ho.ten.dem chữ thường);
    - toạ độ (cặp số thập phân) trong ghi chú, có hay không có chữ GPS;
      chữ 'GPS' đứng một mình (vd 'GPS tắt khi thu') KHÔNG lộ vị trí -> không cờ;
    - biển số xe (+, quy tắc nâng cao)."""
    for r in L["manifest"]:
        for cot in ("file", "ghi_chu"):
            v = r[cot]
            m = RE_TEN_HOA.search(v) or RE_TEN_THUONG.search(v)
            if m:
                flag("hoso", r["file"], cot, "danh_tinh_ten", "cao", "Ô 2", f"tên thật trong {cot}: {m.group(0)}")
        if RE_TOA_DO.search(r["ghi_chu"]):
            flag("hoso", r["file"], "ghi_chu", "danh_tinh_gps", "cao", "Ô 2", "toạ độ trong ghi chú")
        if RE_BIEN_SO.search(r["ghi_chu"]):
            flag("hoso", r["file"], "ghi_chu", "danh_tinh_bien_so", "cao", "Ô 2", "biển số xe trong ghi chú")

# =====================================================================
# TODO — BẮT BUỘC
# =====================================================================
O_TICK = ("muc_dich", "du_lieu", "thoi_han", "rut_lai", "lien_he", "don_vi")

def todo1_hoso_phieu(L):
    """TODO-1 (Ô 2). Kiểm phiếu đồng ý cho từng clip THẬT trong manifest (synthetic không cần phiếu)."""
    for r in L["manifest"]:
        if r["source"] != "real":
            continue
        cid = r["consent_id"].strip()
        if not cid:
            flag("hoso", r["file"], "consent_id", "thieu_phieu", "cao", "Ô 2",
                 f"clip thật của {r['person_id']} không có consent_id" + (f" (ghi chú: {r['ghi_chu']})" if r["ghi_chu"] else ""))
            continue
        p = L["phieu"].get(cid)
        if p is None:
            flag("hoso", r["file"], "consent_id", "phieu_khong_ton_tai", "cao", "Ô 2", f"{cid} không có trong phieu_dong_y.csv")
            continue
        if p["person_id"] != r["person_id"]:
            flag("hoso", r["file"], "consent_id", "phieu_sai_nguoi", "cao", "Ô 2",
                 f"{cid} là phiếu của {p['person_id']}, clip của {r['person_id']}")
        loi = [f"thiếu tick {k}" for k in O_TICK if p[k].strip() != "1"]
        if p["nguoi_tick"].strip() != "nguoi_tham_gia":
            loi.append(f"nguoi_tick={p['nguoi_tick']} (không phải người tham gia tự tick)")
        if p["trang_thai"].strip() == "da_rut":
            loi.append(f"đã rút ngày {p['ngay_rut']}")
        if loi:
            flag("hoso", r["file"], "consent_id", "phieu_khong_hop_le", "cao", "Ô 2", f"{cid}: " + "; ".join(loi))

def todo2_hoso_chia_tap_ma_tran(L):
    """TODO-2 (Ô 1, Ô 3). Chia tập (synthetic ở test, rò rỉ người) và ma trận phủ clip thật."""
    man = {r["file"]: r for r in L["manifest"]}
    tap_nguoi = defaultdict(lambda: defaultdict(list))   # person_id -> split -> [file]
    for f, split in L["chia_tap"].items():
        r = man.get(f)
        if r is None:
            continue
        if split == "test" and r["source"] != "real":
            flag("hoso", f, "split", "synth_trong_test", "cao", "Ô 3", "dữ liệu synthetic nằm ở tập test")
        tap_nguoi[r["person_id"]][split].append(f)
    for pid, taps in tap_nguoi.items():
        if "train" in taps and "test" in taps:
            flag("hoso", pid, "split", "ro_ri_nguoi", "cao", "Ô 3",
                 f"{pid}: {len(taps['train'])} clip train, {len(taps['test'])} clip test (vd {taps['test'][0]})")
    mt = L["muc_tieu"]
    dem = Counter()
    for r in L["manifest"]:
        if r["source"] != "real":
            continue
        pk = L["nguoi"].get(r["person_id"], {}).get("phu_kien", "")
        dem[(pk, r["light"])] += 1
    for pk in mt["hang"]:
        for light in mt["cot"]:
            n = dem[(pk, light)]
            if n < mt["muc_tieu_moi_o"]:
                flag("hoso", "ma_tran", f"{pk}|{light}", "o_thieu", "tb", "Ô 1",
                     f"ô {pk} × {light}: {n} clip thật < mục tiêu {mt['muc_tieu_moi_o']}")

# Nhãn frame ứng với mỗi sự kiện và độ dài tối thiểu của đoạn cần có sự kiện
NHAN_SU_KIEN = {"eyes_closed": ("eye", "closed"), "yawn": ("mouth", "yawn"), "phone": ("gaze", "phone")}

def _khoang_su_kien(e):
    s, t = int(e["start"]), int(e["end"])
    return min(s, t), max(s, t)

def todo3_dms_su_kien_vs_frame(L):
    """TODO-3 (DMS). Đối chiếu hai chiều events.csv <-> nhãn frame, giá trị ngoài tập, sự kiện chồng."""
    for clip, fr in L["frames"].items():
        so = [int(r["frame"]) for r in fr]
        nhan = {int(r["frame"]): r for r in fr}
        evs = L["events"].get(clip, [])
        # a) sự kiện -> frame
        for e in evs:
            ten = e["event"]
            if ten not in NHAN_SU_KIEN:
                continue
            s, t = _khoang_su_kien(e)
            if t - s + 1 < SO_FRAME_TOI_THIEU[ten]:
                continue                     # đã báo su_kien_qua_ngan, sự kiện này sẽ bị xoá
            cot, gt = NHAN_SU_KIEN[ten]
            trong = [nhan[f] for f in range(s, t + 1) if f in nhan]
            if not trong:
                continue
            if ten == "eyes_closed":
                mo = [int(x["frame"]) for x in trong if x["eye"] == "open"]
                for a, b in gop_frame(mo):
                    flag("dms", clip, f"{a}-{b}", "su_kien_vs_frame", "cao", "DMS",
                         f"dòng {e['row']}: trong eyes_closed {s}-{t} có eye=open {a}-{b}")
            else:
                dung = sum(x[cot] == gt for x in trong)
                if dung * 2 < len(trong):
                    flag("dms", clip, f"{s}-{t}", "su_kien_vs_frame", "cao", "DMS",
                         f"dòng {e['row']}: {ten} {s}-{t} chỉ {dung}/{len(trong)} frame {cot}={gt}")
        # b) frame -> sự kiện
        for ten, (cot, gt) in NHAN_SU_KIEN.items():
            cung_loai = [_khoang_su_kien(e) for e in evs if e["event"] == ten]
            for i, j in runs([r[cot] == gt for r in fr]):
                a, b = so[i], so[j]
                n = b - a + 1
                if n < SO_FRAME_TOI_THIEU[ten]:
                    continue
                phu = max((max(0, min(b, t) - max(a, s) + 1) for s, t in cung_loai), default=0)
                if phu * 2 < n:
                    flag("dms", clip, f"{a}-{b}", "frame_thieu_su_kien", "cao", "DMS",
                         f"{cot}={gt} liên tục {n} frame nhưng không có sự kiện {ten} phủ ≥ 1/2")
        # c) giá trị ngoài GIA_TRI (kể cả ô trống)
        for cot, hop_le in GIA_TRI.items():
            sai = [int(r["frame"]) for r in fr if r[cot] not in hop_le]
            for a, b in gop_frame(sai):
                gt = sorted({nhan[f][cot] for f in range(a, b + 1) if f in nhan})
                flag("dms", clip, f"{a}-{b}", "gia_tri_khong_hop_le", "cao", "DMS", f"{cot}={gt} không thuộc {hop_le}")
        # d) hai sự kiện cùng loại chồng nhau
        for x in range(len(evs)):
            for y in range(x + 1, len(evs)):
                e1, e2 = evs[x], evs[y]
                if e1["event"] != e2["event"]:
                    continue
                (s1, t1), (s2, t2) = _khoang_su_kien(e1), _khoang_su_kien(e2)
                if max(s1, s2) <= min(t1, t2):
                    flag("dms", clip, f"{min(s1, s2)}-{max(t1, t2)}", "chong_lan", "cao", "DMS",
                         f"dòng {e1['row']} ({s1}-{t1}) và dòng {e2['row']} ({s2}-{t2}) cùng {e1['event']} chồng nhau")

TI_LE_EAR = 0.45
DOAN_EAR_TOI_THIEU = 5

def todo4_dms_ear(L):
    """TODO-4 (DMS × Bài 3). EAR đối chiếu nhãn eye — ngưỡng theo từng clip, từng mắt."""
    for clip, fr in L["frames"].items():
        ear = {m: [] for m in EAR_DIEM}
        for r in fr:
            d = diem_dung_duoc(L, clip, int(r["frame"]))
            for m in EAR_DIEM:
                ear[m].append(ear_mat(d, m))
        thap = [False] * len(fr)
        muc = {}
        for m, ds in ear.items():
            mo = [v for v, r in zip(ds, fr) if v is not None and r["eye"] == "open"]
            if len(mo) < 10:
                continue
            muc[m] = statistics.median(mo)
            for i, (v, r) in enumerate(zip(ds, fr)):
                if r["eye"] == "open" and v is not None and v < TI_LE_EAR * muc[m]:
                    thap[i] = True
        for i, j in runs(thap):
            if j - i + 1 < DOAN_EAR_TOI_THIEU:
                continue
            a, b = int(fr[i]["frame"]), int(fr[j]["frame"])
            chi = ", ".join(f"{m}: min {min(v for v in ear[m][i:j + 1] if v is not None):.3f} / mức mở {muc[m]:.3f}"
                            for m in muc if any(v is not None for v in ear[m][i:j + 1]))
            flag("dms", clip, f"{a}-{b}", "ear_vs_nhan", "cao", "DMS × Bài 3",
                 f"eye=open nhưng EAR < {TI_LE_EAR:.0%} mức mở của clip ({chi}) — nhãn sai hay điểm sai?")

def todo5_bai3_cau_truc(L):
    """TODO-5 (Bài 3). Trùng Point ID, thiếu skeleton, Occluded+Outside, đảo trái/phải theo ảnh."""
    gom = defaultdict(lambda: defaultdict(list))   # (clip, quy_tac) -> frame -> [mô tả]
    # Frame có box mặt trong frames.csv nhưng không có dòng điểm nào -> thiếu mọi skeleton
    # (vòng lặp bên dưới chỉ duyệt frame đã có điểm nên sẽ bỏ lọt ca này).
    for clip, fr in L["frames"].items():
        for r in fr:
            if not L["diem"].get((clip, int(r["frame"]))):
                gom[(clip, "thieu_skeleton")][int(r["frame"])].append("không có điểm nào dù có box mặt")
    for (clip, f), ds in list(L["diem"].items()):
        theo_group = defaultdict(list)
        for p in ds:
            theo_group[p["group"]].append(p)
        for g, ps in theo_group.items():
            c = Counter(int(p["point_id"]) for p in ps)
            lap = sorted(k for k, n in c.items() if n > 1)
            if lap:
                gom[(clip, "trung_point_id")][f].append(f"{g}: Point ID lặp {lap}")
            co = set(c)
            for sk, ids in SKELETON.items():
                if not co & set(ids):
                    gom[(clip, "thieu_skeleton")][f].append(f"{g}: thiếu skeleton {sk}")
            oo = sorted(int(p["point_id"]) for p in ps if p["occluded"] == "1" and p["outside"] == "1")
            if oo:
                gom[(clip, "occ_va_out")][f].append(f"{g}: điểm {oo} vừa occluded vừa outside")
            xs = defaultdict(list)
            for p in ps:
                if p["x"] != "" and p["outside"] == "0":
                    xs[SKELETON_CUA_DIEM.get(int(p["point_id"]))].append(float(p["x"]))
            for trai, phai in (("mattrai", "matphai"), ("longmaytrai", "longmayphai")):
                if xs[trai] and xs[phai] and statistics.mean(xs[trai]) >= statistics.mean(xs[phai]):
                    gom[(clip, "dao_trai_phai")][f].append(f"{g}: x({trai}) >= x({phai})")
    for (clip, qt), theo_frame in sorted(gom.items()):
        for a, b in gop_frame(theo_frame):
            mau = theo_frame[a][0]
            flag("dms", clip, f"{a}-{b}", qt, "cao", "Bài 3", f"{b - a + 1} frame, vd frame {a}: {mau}")

# ---------- OMS: tiện ích ----------
def _hien(r):
    """Điểm pose Visible: có toạ độ, không occluded, không outside."""
    return r["x"] != "" and r["occluded"] == "0" and r["outside"] == "0"

def _co_anh(L, img):
    for im in L["coco"]["images"]:
        if im["id"] == img:
            return int(im["width"]), int(im["height"])
    return 1280, 960

def _mat_na(L, img, ann):
    """Ảnh nhị phân (numpy bool) của polygon segmentation."""
    import numpy as np
    from PIL import Image, ImageDraw
    w, h = _co_anh(L, img)
    im = Image.new("1", (w, h), 0)
    dr = ImageDraw.Draw(im)
    for poly in ann.get("segmentation") or []:
        if len(poly) >= 6:
            dr.polygon([(poly[i], poly[i + 1]) for i in range(0, len(poly) - 1, 2)], fill=1)
    return np.array(im, dtype=bool)

def todo6_bai2_mat_na(L):
    """TODO-6 (Bài 2, mặt nạ dây an toàn)."""
    ten = L["ten_lop"]
    for img, anns in L["anh"].items():
        nguoi = [a for a in anns if ten[a["category_id"]] == "person"]
        day = [a for a in anns if ten[a["category_id"]] == "seatbelt"]
        mn = {d["id"]: _mat_na(L, img, d) for d in day}
        cheo = [d for d in day if d.get("attributes", {}).get("part") == "diagonal"]
        # thiếu mặt nạ dây chéo: person belt=fastened mà không có mặt nạ diagonal nào cho người đó.
        # Mặt nạ "cho người đó" = cùng seat, hoặc nằm phần lớn trong box người (seat gán lệch là lỗi khác).
        # Nếu cả hai vai không Visible thì không nhìn thấy dây để tô -> đó là câu hỏi belt có căn cứ không
        # (belt_khong_can_cu), không phải thiếu mặt nạ.
        for p in nguoi:
            at = p.get("attributes", {})
            if at.get("belt") != "fastened" or not at.get("seat"):
                continue
            pts = L["pose"].get(p["id"], {})
            if pts and not any(_hien(pts[k]) for k in (6, 7) if k in pts):
                continue
            x, y, w, h = (int(round(v)) for v in p["bbox"])
            co = any(d.get("attributes", {}).get("seat") == at["seat"]
                     or mn[d["id"]][max(y, 0):y + h, max(x, 0):x + w].sum() > 0.5 * mn[d["id"]].sum()
                     for d in cheo)
            if not co:
                flag("oms", img, f"ann={p['id']}", "thieu_mat_na", "cao", "Bài 2",
                     f"{at['seat']} belt=fastened, thấy vai nhưng không có mặt nạ part=diagonal")
        if not day:
            continue
        # cổ tay Visible nằm trong mặt nạ dây chéo
        for d in day:
            if d.get("attributes", {}).get("part") != "diagonal":
                continue
            m = mn[d["id"]]
            for p in nguoi:
                for k in (10, 11):
                    r = L["pose"].get(p["id"], {}).get(k)
                    if r is None or not _hien(r):
                        continue
                    x, y = int(round(float(r["x"]))), int(round(float(r["y"])))
                    if 0 <= y < m.shape[0] and 0 <= x < m.shape[1] and m[y, x]:
                        flag("oms", img, f"ann={d['id']};{p['id']}", "mat_na_phu_tay", "cao", "Bài 2",
                             f"cổ tay {k} (Visible) của ann {p['id']} nằm trong mặt nạ dây chéo {d['id']}")
                        break
        # hai mặt nạ trùng > 30% diện tích mặt nạ nhỏ hơn
        for i in range(len(day)):
            for j in range(i + 1, len(day)):
                a, b = mn[day[i]["id"]], mn[day[j]["id"]]
                nho = min(a.sum(), b.sum())
                if nho and (a & b).sum() > 0.3 * nho:
                    flag("oms", img, f"ann={day[i]['id']};{day[j]['id']}", "mat_na_trung", "cao", "Bài 2",
                         f"chồng {(a & b).sum() / nho:.0%} diện tích mặt nạ nhỏ hơn")

def todo7_bai4_pose(L):
    """TODO-7 (Bài 4, pose 17 điểm, L = trái ảnh = số lẻ)."""
    ten = L["ten_lop"]
    for img, anns in L["anh"].items():
        for p in anns:
            if ten[p["category_id"]] != "person":
                continue
            v = f"ann={p['id']}"
            pts = L["pose"].get(p["id"], {})
            if not pts:
                flag("oms", img, v, "thieu_pose", "cao", "Bài 4",
                     f"person {p.get('attributes', {}).get('seat', '?')} không có skeleton pose")
                continue
            oo = sorted(k for k, r in pts.items() if r["occluded"] == "1" and r["outside"] == "1")
            if oo:
                flag("oms", img, v, "pose_occ_out", "cao", "Bài 4", f"điểm {oo} vừa occluded vừa outside")
            hien = [k for k, r in pts.items() if _hien(r)]
            scope = {r.get("scope", "").strip() for r in pts.values()} - {""}
            if (len(hien) < NGUONG_POSE_VISIBLE and any(k in hien for k in MOC_DAU)
                    and "UNCERTAIN_SCOPE" not in scope):
                flag("oms", img, v, "pose_thieu_scope", "cao", "Bài 4",
                     f"chỉ {len(hien)}/17 điểm Visible mà không ghi UNCERTAIN_SCOPE")
            dao = []
            for r_id, l_id in ((6, 7), (12, 13)):
                r, l = pts.get(r_id), pts.get(l_id)
                if r and l and r["x"] != "" and l["x"] != "" and float(l["x"]) >= float(r["x"]):
                    dao.append(f"x({l_id})={float(l['x']):.0f} >= x({r_id})={float(r['x']):.0f}")
            if dao:
                flag("oms", img, v, "pose_dao_lr", "cao", "Bài 4", "đảo L/R theo ảnh: " + "; ".join(dao))

# =====================================================================
# TUỲ CHỌN (+)
# =====================================================================
def tuychon_dms_mar_kich_ban(L):
    """(+) Số sự kiện theo kich_ban.csv khác số sự kiện đã gán -> cờ cấp clip (vi_tri trống);
    MAR môi trong cao >= 10 frame mà mouth không phải yawn."""
    man = {os.path.splitext(r["file"])[0]: r for r in L["manifest"]}
    for clip in L["frames"]:
        r = man.get(clip)
        kb = L["kich_ban"].get(r["scenario"]) if r else None
        if kb is None:
            continue
        ky_vong = Counter()
        for phan in kb["su_kien_ky_vong"].split(";"):
            if "=" in phan:
                k, n = phan.split("=")
                ky_vong[k.strip()] = int(n)
        # Số lần hành vi THỰC SỰ có trong clip = số đoạn nhãn frame đủ dài (không dùng events.csv,
        # vì sự kiện thiếu/lệch đã có quy tắc riêng). Khác kịch bản -> diễn viên không làm đúng kịch bản.
        fr = L["frames"][clip]
        xay_ra = Counter({ten: sum(j - i + 1 >= SO_FRAME_TOI_THIEU[ten] for i, j in runs([x[cot] == gt for x in fr]))
                          for ten, (cot, gt) in NHAN_SU_KIEN.items()})
        if any(ky_vong[k] != xay_ra[k] for k in SU_KIEN):
            flag("dms", clip, "", "lech_kich_ban", "tb", "DMS",
                 f"kịch bản {r['scenario']} kỳ vọng {dict(ky_vong) or '-'}, nhãn frame cho thấy "
                 f"{ {k: n for k, n in xay_ra.items() if n} or '-'}")
    for clip, fr in L["frames"].items():
        ms = [mar(diem_dung_duoc(L, clip, int(x["frame"]))) for x in fr]
        nen = [m for m, x in zip(ms, fr) if m is not None and x["mouth"] == "closed"]
        if len(nen) < 10:
            continue
        nguong = max(0.5, 4 * statistics.median(nen))
        cao = [m is not None and m > nguong and x["mouth"] not in ("yawn", "occluded") for m, x in zip(ms, fr)]
        for i, j in runs(cao):
            if j - i + 1 >= 10:
                flag("dms", clip, f"{fr[i]['frame']}-{fr[j]['frame']}", "mar_vs_nhan", "tb", "DMS × Bài 3",
                     f"MAR > {nguong:.2f} trong {j - i + 1} frame mà mouth không phải yawn")

def _trong(x, y, box):
    return box[0] <= x <= box[2] and box[1] <= y <= box[3]

def tuychon_oms_nang_cao(L):
    """(+) seat theo hông; belt=fastened mà không thấy vai; trẻ trong ghế trẻ em khác seat;
    ghế trẻ em không có trẻ (mức thấp, phải mở ảnh)."""
    ten = L["ten_lop"]
    for img, anns in L["anh"].items():
        nguoi = [a for a in anns if ten[a["category_id"]] == "person"]
        ghe_tre = [a for a in anns if ten[a["category_id"]] == "child_seat"]
        for p in nguoi:
            at = p.get("attributes", {})
            pts = L["pose"].get(p["id"], {})
            h = [pts.get(k) for k in (12, 13)]
            if all(r is not None and r["x"] != "" for r in h) and at.get("seat"):
                x = (float(h[0]["x"]) + float(h[1]["x"])) / 2
                y = (float(h[0]["y"]) + float(h[1]["y"])) / 2
                vung = [s for s, b in L["vung_ghe"].items() if _trong(x, y, b)]
                if vung and at["seat"] not in vung:
                    flag("oms", img, f"ann={p['id']}", "seat_theo_hong", "tb", "Bài 1 × Bài 4",
                         f"seat={at['seat']} nhưng trung điểm hông ({x:.0f},{y:.0f}) nằm trong {vung[0]}")
            if at.get("belt") == "fastened" and pts and not any(_hien(pts[k]) for k in (6, 7) if k in pts):
                flag("oms", img, f"ann={p['id']}", "belt_khong_can_cu", "tb", "Bài 1",
                     "belt=fastened nhưng cả hai vai không Visible — nên là unknown?")
        for g in ghe_tre:
            sg = g.get("attributes", {}).get("seat")
            x, y, w, h = g["bbox"]
            tre = [p for p in nguoi if p.get("attributes", {}).get("age") == "child"]
            ben_trong = [p for p in tre if _trong(p["bbox"][0] + p["bbox"][2] / 2, p["bbox"][1] + p["bbox"][3] / 2,
                                                  (x, y, x + w, y + h))]
            for p in ben_trong:
                if p.get("attributes", {}).get("seat") != sg:
                    flag("oms", img, f"ann={g['id']};{p['id']}", "ghe_tre_lech", "tb", "Bài 1",
                         f"trẻ ann {p['id']} nằm trong ghế trẻ em {sg} nhưng seat={p['attributes'].get('seat')}")
            if not any(p.get("attributes", {}).get("seat") == sg for p in tre) and not ben_trong:
                flag("oms", img, f"ann={g['id']}", "ghe_tre_khong_tre", "thap", "Bài 1",
                     f"ghế trẻ em {sg} không có person child — ghế trống hay thiếu nhãn trẻ? mở ảnh")

def _tb_x(d, sk):
    xs = [d[k][0] for k in SKELETON[sk] if k in d]
    return statistics.mean(xs) if xs else None

def tuychon_bai3_vi_tri(L):
    """(+) điểm ngoài hộp mặt; skeleton nhảy > 10% bề rộng mặt giữa hai frame liền nhau.
    Không làm 'thứ tự dọc': mặt ngửa với camera táp-lô là hợp lệ, quy tắc chỉ sinh cờ nhầm."""
    for clip, fr in L["frames"].items():
        ngoai, nhay = defaultdict(list), defaultdict(list)
        truoc = None
        for r in fr:
            f = int(r["frame"])
            x1, y1, x2, y2 = (float(r[k]) for k in ("face_x1", "face_y1", "face_x2", "face_y2"))
            d = diem_dung_duoc(L, clip, f)
            for k, (x, y) in d.items():
                if not _trong(x, y, (x1, y1, x2, y2)):
                    ngoai[f].append(k)
            dao = (_tb_x(d, "mattrai") or 0) >= (_tb_x(d, "matphai") or 1e9)
            if truoc is not None:
                ft, d_t, dao_t = truoc
                if f == ft + 1 and dao == dao_t:      # đổi trạng thái đảo L/R đã có cờ dao_trai_phai
                    for sk, ids in SKELETON.items():
                        dc = [math.dist(d[k], d_t[k]) for k in ids if k in d and k in d_t]
                        # trung vị: cả skeleton dịch, không phải một điểm lạc (điểm lạc -> diem_ngoai_hop)
                        if len(dc) >= 2 and statistics.median(dc) > 0.1 * (x2 - x1):
                            nhay[f].append(sk)
            truoc = (f, d, dao)
        for a, b in gop_frame(ngoai):
            flag("dms", clip, f"{a}-{b}", "diem_ngoai_hop", "thap", "Bài 3", f"điểm {sorted(set(ngoai[a]))} ngoài hộp mặt")
        for a, b in gop_frame(nhay):
            flag("dms", clip, f"{a}-{b}", "nhay_diem", "thap", "Bài 3", f"skeleton {sorted(set(nhay[a]))} nhảy > 10% bề rộng mặt")

# =====================================================================
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lo"); ap.add_argument("--out", default="report.csv")
    a = ap.parse_args()
    L = nap_lo(a.lo)
    # hoso_danh_tinh thay hoso_danh_tinh_co_ban (bản cơ bản cờ nhầm 'GPS tắt', bỏ sót toạ độ không có chữ GPS);
    # todo1_hoso_phieu thay hoso_thieu_phieu_co_ban (bản cơ bản cờ nhầm mọi dòng synthetic).
    for fn in (hoso_danh_tinh, dms_bang_su_kien, oms_bai1_co_ban,
               todo1_hoso_phieu, todo2_hoso_chia_tap_ma_tran, todo3_dms_su_kien_vs_frame, todo4_dms_ear,
               todo5_bai3_cau_truc, todo6_bai2_mat_na, todo7_bai4_pose,
               tuychon_dms_mar_kich_ban, tuychon_oms_nang_cao, tuychon_bai3_vi_tri):
        fn(L)
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["phan", "doi_tuong", "vi_tri", "quy_tac", "muc", "bai", "chi_tiet"])
        w.writeheader(); w.writerows(FLAGS)
    c = Counter((x["phan"], x["quy_tac"]) for x in FLAGS)
    print(f"{len(FLAGS)} cờ -> {a.out}")
    for (p, q), n in sorted(c.items()):
        print(f"  {p:5s} {q:22s} {n}")

if __name__ == "__main__":
    main()
