import csv
import os
from datetime import date
import config


def doc_kho():
    """Đọc danh sách phim từ kho.csv, trả về list các dict."""
    ds_phim = []
    if not os.path.exists(config.FILE_KHO):
        return ds_phim

    f = open(config.FILE_KHO, mode="r", encoding="utf-8")
    reader = csv.DictReader(f)
    for row in reader:
        row["nam"] = int(row["nam"])
        row["thoi_luong"] = int(row["thoi_luong"])
        row["diem_chung"] = float(row["diem_chung"])
        row["the_loai"] = set(row["the_loai"].split("|"))
        ds_phim.append(row)
    f.close()
    return ds_phim


def doc_nguoi_dung():
    """Đọc hồ sơ người dùng từ nguoidung.csv -> dict {ten: set_the_loai}."""
    ds_user = {}
    if not os.path.exists(config.FILE_NGUOI_DUNG):
        return ds_user

    f = open(config.FILE_NGUOI_DUNG, mode="r", encoding="utf-8")
    reader = csv.DictReader(f)
    for row in reader:
        chuoi_tl = row["the_loai_yeu_thich"].strip()
        if chuoi_tl == "":
            ds_user[row["ten_dang_nhap"]] = set()
        else:
            ds_user[row["ten_dang_nhap"]] = set(chuoi_tl.split("|"))
    f.close()
    return ds_user


def luu_nguoi_dung(ds_user):
    """Lưu toàn bộ hồ sơ người dùng xuống nguoidung.csv."""
    f = open(config.FILE_NGUOI_DUNG, mode="w", encoding="utf-8", newline="")
    writer = csv.writer(f)
    writer.writerow(["ten_dang_nhap", "the_loai_yeu_thich"])
    for ten in ds_user:
        tap_tl = ds_user[ten]
        writer.writerow([ten, "|".join(sorted(tap_tl))])
    f.close()


def doc_danh_gia():
    """Đọc lịch sử đánh giá từ danhgia.csv (có cột ngày), trả về list các dict."""
    ds_dg = []
    if not os.path.exists(config.FILE_DANH_GIA):
        return ds_dg

    f = open(config.FILE_DANH_GIA, mode="r", encoding="utf-8")
    reader = csv.DictReader(f)
    for row in reader:
        row["diem_ca_nhan"] = int(row["diem_ca_nhan"])
        ds_dg.append(row)
    f.close()
    return ds_dg


def luu_danh_gia(ten_user, ma_phim, diem):
    """Ghi thêm 1 lượt đánh giá mới vào cuối danhgia.csv, kèm ngày hôm nay (dạng ngày/tháng/năm)."""
    file_da_co = os.path.exists(config.FILE_DANH_GIA)
    ngay_hom_nay = date.today().strftime("%d-%m-%Y")

    f = open(config.FILE_DANH_GIA, mode="a", encoding="utf-8", newline="")
    writer = csv.writer(f)
    if not file_da_co:
        writer.writerow(["ten_dang_nhap", "ma_phim", "diem_ca_nhan", "ngay"])
    writer.writerow([ten_user, ma_phim, diem, ngay_hom_nay])
    f.close()


def tim_theo_ten(ds_phim, tu_khoa):
    """Tìm theo một phần tên phim, không phân biệt hoa/thường."""
    tu_khoa = tu_khoa.strip().lower()
    ket_qua = []
    for p in ds_phim:
        if tu_khoa in p["ten"].lower():
            ket_qua.append(p)
    return ket_qua


def loc_theo_nam(ds_phim, nam):
    """Lọc phim theo năm phát hành."""
    ket_qua = []
    for p in ds_phim:
        if p["nam"] == nam:
            ket_qua.append(p)
    return ket_qua


def loc_theo_the_loai(ds_phim, the_loai):
    """Lọc phim có chứa thể loại được chọn."""
    ket_qua = []
    for p in ds_phim:
        if the_loai in p["the_loai"]:
            ket_qua.append(p)
    return ket_qua


def tim_theo_dao_dien(ds_phim, ten_dao_dien):
    """Tìm phim theo tên đạo diễn (không phân biệt hoa/thường)."""
    tu_khoa = ten_dao_dien.strip().lower()
    ket_qua = []
    for p in ds_phim:
        if tu_khoa in p["dao_dien"].lower():
            ket_qua.append(p)
    return ket_qua


def goi_y_cung_dao_dien(ma_phim_goc, ds_phim):
    """Tìm các phim khác trong kho có cùng đạo diễn với phim đang xét."""
    phim_goc = None
    for p in ds_phim:
        if p["ma"] == ma_phim_goc:
            phim_goc = p
            break

    if phim_goc is None:
        return []

    dao_dien_goc = phim_goc["dao_dien"].lower()
    ket_qua = []
    for p in ds_phim:
        if p["ma"] != ma_phim_goc and p["dao_dien"].lower() == dao_dien_goc:
            ket_qua.append(p)
    return ket_qua


def thong_ke_ho_so(ten_user, ds_phim, ds_danh_gia):
    """Thống kê hồ sơ: số phim đã xem, điểm trung bình, số phim theo thể loại,
    thể loại xem nhiều nhất và thể loại được chấm điểm cao nhất."""
    cua_toi = []
    for dg in ds_danh_gia:
        if dg["ten_dang_nhap"] == ten_user:
            cua_toi.append(dg)

    if len(cua_toi) == 0:
        return {
            "so_luong": 0,
            "diem_tb": 0.0,
            "the_loai_nhieu_nhat": [],
            "so_theo_the_loai": {},
            "diem_tb_the_loai": {},
            "the_loai_diem_cao_nhat": []
        }

    tong_diem = 0
    for dg in cua_toi:
        tong_diem = tong_diem + dg["diem_ca_nhan"]
    diem_tb = round(tong_diem / len(cua_toi), 2)

    dem_tl = {}
    tong_diem_tl = {}
    for dg in cua_toi:
        for p in ds_phim:
            if p["ma"] == dg["ma_phim"]:
                for tl in p["the_loai"]:
                    if tl in dem_tl:
                        dem_tl[tl] = dem_tl[tl] + 1
                        tong_diem_tl[tl] = tong_diem_tl[tl] + dg["diem_ca_nhan"]
                    else:
                        dem_tl[tl] = 1
                        tong_diem_tl[tl] = dg["diem_ca_nhan"]

    diem_tb_tl = {}
    for tl in dem_tl:
        diem_tb_tl[tl] = round(tong_diem_tl[tl] / dem_tl[tl], 2)

    max_lan = 0
    for tl in dem_tl:
        if dem_tl[tl] > max_lan:
            max_lan = dem_tl[tl]

    tl_nhieu_nhat = []
    for tl in dem_tl:
        if dem_tl[tl] == max_lan:
            tl_nhieu_nhat.append(tl)

    max_diem = 0
    for tl in diem_tb_tl:
        if diem_tb_tl[tl] > max_diem:
            max_diem = diem_tb_tl[tl]

    tl_diem_cao = []
    for tl in diem_tb_tl:
        if diem_tb_tl[tl] == max_diem:
            tl_diem_cao.append(tl)

    return {
        "so_luong": len(cua_toi),
        "diem_tb": diem_tb,
        "the_loai_nhieu_nhat": tl_nhieu_nhat,
        "so_theo_the_loai": dem_tl,
        "diem_tb_the_loai": diem_tb_tl,
        "the_loai_diem_cao_nhat": tl_diem_cao
    }


def bo_dau(chuoi):
    """Chuyển chuỗi tiếng Việt có dấu thành không dấu, viết thường."""
    bang_chuyen = {
        "a": "àáạảãâầấậẩẫăằắặẳẵ",
        "e": "èéẹẻẽêềếệểễ",
        "i": "ìíịỉĩ",
        "o": "òóọỏõôồốộổỗơờớợởỡ",
        "u": "ùúụủũưừứựửữ",
        "y": "ỳýỵỷỹ",
        "d": "đ",
    }
    chuoi = chuoi.lower()
    for chu_goc in bang_chuyen:
        for chu_co_dau in bang_chuyen[chu_goc]:
            chuoi = chuoi.replace(chu_co_dau, chu_goc)
    return chuoi


def tim_khong_dau(ds_phim, tu_khoa):
    """Tìm kiếm tên phim hỗ trợ gõ tiếng Việt không dấu."""
    tu_khoa = bo_dau(tu_khoa.strip())
    ket_qua = []
    for p in ds_phim:
        if tu_khoa in bo_dau(p["ten"]):
            ket_qua.append(p)
    return ket_qua


def xuat_muon_xem(ten_user, ds_phim_chon):
    """Xuất danh sách phim người dùng muốn xem ra tệp CSV riêng."""
    ten_file = "muon_xem_" + ten_user + ".csv"

    f = open(ten_file, mode="w", encoding="utf-8", newline="")
    writer = csv.writer(f)
    writer.writerow(["ma", "ten", "nam", "the_loai", "dao_dien", "thoi_luong", "diem_chung", "mo_ta"])
    for p in ds_phim_chon:
        writer.writerow([
            p["ma"], p["ten"], p["nam"],
            "|".join(sorted(p["the_loai"])),
            p["dao_dien"], p["thoi_luong"], p["diem_chung"], p["mo_ta"]
        ])
    f.close()
    return ten_file