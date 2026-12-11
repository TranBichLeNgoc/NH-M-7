import random

# Khai bao cac hang so va trong so
TRONG_SO_PHU_HOP = 0.6
TRONG_SO_DIEM_CHUNG = 0.4
TRONG_SO_MAC_DINH_CHUA_CHAM = 0.8
SO_MUC_GOI_Y_MAC_DINH = 10
GIOI_HAN_CUNG_THE_LOAI = 3
NGUONG_DIEM_KHAM_PHA = 8.0
def tach_the_loai(chuoi_the_loai):
    """Tach chuoi the loai ngan cach boi dau | thanh tap hop set."""
    if not chuoi_the_loai:
        return set()
    danh_sach = chuoi_the_loai.split("|")
    ket_qua = set()
    for tl in danh_sach:
        tl_sach = tl.strip()
        if tl_sach != "":
            ket_qua.add(tl_sach)
    return ket_qua
def lay_ma_da_xem(ten_dang_nhap, ds_danh_gia):
    """Lay tap hop cac ma phim/sach ma nguoi dung da xem."""
    da_xem = set()
    for dg in ds_danh_gia:
        if dg["ten_dang_nhap"] == ten_dang_nhap:
            da_xem.add(dg["ma"])
    return da_xem
def tieu_chi_sap_xep_cap_2(phan_tu):
    """Tra ve cap gia tri (so the loai trung, diem chung) de sap xep."""
    return (phan_tu["so_trung"], phan_tu["diem_chung"])
def tieu_chi_sap_xep_cap_3(phan_tu):
    """Tra ve diem goi y de sap xep."""
    return phan_tu["diem_goi_y"]
def goi_y_cap_2(kho, nguoi_dung, ds_danh_gia, top_n=SO_MUC_GOI_Y_MAC_DINH):
    """Goi y top N muc chua xem co it nhat 1 the loai yeu thich (Cap 2)."""
    if top_n <= 0:
        return []
    ten_dn = nguoi_dung["ten_dang_nhap"]
    tap_yeu_thich = tach_the_loai(nguoi_dung["the_loai_yeu_thich"])
    da_xem = lay_ma_da_xem(ten_dn, ds_danh_gia)
    ds_ung_vien = []
    for muc in kho:
        if muc["ma"] in da_xem:
            continue
        tap_tl_muc = tach_the_loai(muc["the_loai"])
        the_loai_trung = sorted(tap_tl_muc & tap_yeu_thich)
        so_trung = len(the_loai_trung)
        if so_trung >= 1:
            diem_chung = float(muc["diem_chung"])
            chuoi_trung = ", ".join(the_loai_trung)
            ds_ung_vien.append({
                "muc": muc,
                "so_trung": so_trung,
                "diem_chung": diem_chung,
                "vi_sao": f"Trùng {so_trung} thể loại yêu thích ({chuoi_trung}), điểm chung {diem_chung}/10."})
    ds_ung_vien.sort(key=tieu_chi_sap_xep_cap_2, reverse=True)
    return ds_ung_vien[:top_n]
def hoc_trong_so_the_loai(ten_dang_nhap, kho, ds_danh_gia):
    """Tinh diem danh gia ca nhan trung binh (thang 1-5) theo tung the loai."""
    kho_theo_ma = {}
    for muc in kho:
        kho_theo_ma[muc["ma"]] = muc
    tong_diem = {}
    so_luot = {}
    for dg in ds_danh_gia:
        if dg["ten_dang_nhap"] != ten_dang_nhap:
            continue
        ma_muc = dg["ma"]
        if ma_muc not in kho_theo_ma:
            continue
        diem_ca_nhan = float(dg["diem_ca_nhan"])
        tap_tl = tach_the_loai(kho_theo_ma[ma_muc]["the_loai"])
        for tl in tap_tl:
            if tl not in tong_diem:
                tong_diem[tl] = 0.0
                so_luot[tl] = 0
            tong_diem[tl] = tong_diem[tl] + diem_ca_nhan
            so_luot[tl] = so_luot[tl] + 1
    trong_so_the_loai = {}
    for tl in tong_diem:
        trong_so_the_loai[tl] = tong_diem[tl] / so_luot[tl]
    return trong_so_the_loai
def tinh_diem_goi_y(muc, tap_yeu_thich, trong_so_the_loai):
    """Tinh diem goi y thang 100 va tao cau giai thich ly do."""
    tm = tach_the_loai(muc["the_loai"])
    rm = float(muc["diem_chung"])
    if len(tm) == 0:
        do_phu_hop = 0.0
        trung = []
    else:
        trung = sorted(tm & tap_yeu_thich)
        if len(trung) == 0:
            do_phu_hop = 0.0
        else:
            tong_trong_so = 0.0
            for tl in trung:
                if tl in trong_so_the_loai:
                    tong_trong_so = tong_trong_so + (trong_so_the_loai[tl] / 5.0)
                else:
                    tong_trong_so = tong_trong_so + TRONG_SO_MAC_DINH_CHUA_CHAM
            do_phu_hop = tong_trong_so / len(tm)
    diem_goi_y = (TRONG_SO_PHU_HOP * do_phu_hop + TRONG_SO_DIEM_CHUNG * (rm / 10.0)) * 100
    diem_goi_y = round(diem_goi_y, 2)
    if len(trung) > 0:
        chi_tiet = []
        for tl in trung:
            if tl in trong_so_the_loai:
                diem_tb = round(trong_so_the_loai[tl], 1)
                chi_tiet.append(f"{tl} (bạn chấm TB {diem_tb}/5)")
            else:
                chi_tiet.append(tl)
        vi_sao = f"Hợp gu thể loại {', '.join(chi_tiet)}; điểm chung {rm}/10."
    else:
        vi_sao = f"Ngoài sở thích; điểm đánh giá chung {rm}/10."
    return diem_goi_y, vi_sao
def chon_muc_kham_pha(ds_ngoai_so_thich):
    """Chon ngau nhien 1 muc ngoai so thich co diem chung cao."""
    if len(ds_ngoai_so_thich) == 0:
        return None
    ung_vien = []
    for item in ds_ngoai_so_thich:
        if float(item["muc"]["diem_chung"]) >= NGUONG_DIEM_KHAM_PHA:
            ung_vien.append(item)
    if len(ung_vien) > 0:
        return random.choice(ung_vien)
    return random.choice(ds_ngoai_so_thich)
def goi_y_cap_3(kho, nguoi_dung, ds_danh_gia, top_n=SO_MUC_GOI_Y_MAC_DINH):
    """Goi y top N muc co tinh diem, da dang hoa the loai va them 1 muc kham pha."""
    if top_n <= 0:
        return []
    ten_dn = nguoi_dung["ten_dang_nhap"]
    tap_yeu_thich = tach_the_loai(nguoi_dung["the_loai_yeu_thich"])
    da_xem = lay_ma_da_xem(ten_dn, ds_danh_gia)
    trong_so_the_loai = hoc_trong_so_the_loai(ten_dn, kho, ds_danh_gia)
    ds_cham_diem = []
    ds_ngoai_so_thich = []
    for muc in kho:
        if muc["ma"] in da_xem:
            continue
        tm = tach_the_loai(muc["the_loai"])
        diem, vi_sao = tinh_diem_goi_y(muc, tap_yeu_thich, trong_so_the_loai)
        ban_ghi = {
             "muc": muc,
             "diem_goi_y": diem,
             "vi_sao": vi_sao }
        ds_cham_diem.append(ban_ghi)
        if len(tm & tap_yeu_thich) == 0:
            ds_ngoai_so_thich.append(ban_ghi)
    ds_cham_diem.sort(key=tieu_chi_sap_xep_cap_3, reverse=True)
    muc_kham_pha = chon_muc_kham_pha(ds_ngoai_so_thich)
    da_chon_ma = set()
    dem_don_the_loai = {}
    if muc_kham_pha is not None:
        so_slot_chinh = top_n - 1
        da_chon_ma.add(muc_kham_pha["muc"]["ma"])
        tm_kp = tach_the_loai(muc_kham_pha["muc"]["the_loai"])
        if len(tm_kp) == 1:
            tl_kp = list(tm_kp)[0]
            dem_don_the_loai[tl_kp] = 1
    else:
        so_slot_chinh = top_n
    ket_qua = []
    for ung_vien in ds_cham_diem:
        if len(ket_qua) >= so_slot_chinh:
            break
        muc = ung_vien["muc"]
        ma = muc["ma"]
        if ma in da_chon_ma:
            continue
        tm = tach_the_loai(muc["the_loai"])
        if len(tm & tap_yeu_thich) == 0:
            continue
        if len(tm) == 1:
            tl_duy_nhat = list(tm)[0]
            so_luong = dem_don_the_loai.get(tl_duy_nhat, 0)
            if so_luong >= GIOI_HAN_CUNG_THE_LOAI:
                continue
            dem_don_the_loai[tl_duy_nhat] = so_luong + 1
        ket_qua.append(ung_vien)
        da_chon_ma.add(ma)
    if muc_kham_pha is not None:
        ban_sao_kp = dict(muc_kham_pha)
        ban_sao_kp["vi_sao"] = "[Khám phá] " + ban_sao_kp["vi_sao"]
        ket_qua.append(ban_sao_kp)
    return ket_qua
