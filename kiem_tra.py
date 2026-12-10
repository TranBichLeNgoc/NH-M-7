def nhap_ma_phim(ds_phim):
    """Kiểm tra mã phim tồn tại trong kho, nhập sai bắt nhập lại."""
    ds_ma = []
    for p in ds_phim:
        ds_ma.append(p["ma"])
    while True:
        ma = input("Nhập mã phim (hoặc 0 để hủy): ").strip().upper()
        if ma == "0" or ma in ds_ma:
            return ma
        print("Lỗi: Mã '" + ma + "' không tồn tại trong kho. Vui lòng nhập lại!")
def nhap_diem_ca_nhan():
    """Kiểm tra điểm cá nhân từ 1 đến 5, nhập sai bắt nhập lại."""
    while True:
        diem = input("Nhập điểm đánh giá cá nhân (1 - 5): ").strip()
        if diem.isdigit() and 1 <= int(diem) <= 5:
            return int(diem)
        print("Lỗi: Điểm phải là số nguyên từ 1 đến 5. Vui lòng nhập lại!")
def nhap_nhieu_the_loai(ds_phim):
    """Hiển thị danh sách thể loại, kiểm tra lựa chọn hợp lệ (nhập sai bắt nhập lại)."""
    tat_ca_tl = []
    for p in ds_phim:
        for tl in p["the_loai"]:
            if tl not in tat_ca_tl:
                tat_ca_tl.append(tl)
    tat_ca_tl.sort()
    print("\n--- Danh sách thể loại ---")
    for i in range(len(tat_ca_tl)):
        print(str(i + 1) + ". " + tat_ca_tl[i])
    while True:
        nhap = input("Chọn các số thứ tự thể loại (cách nhau dấu phẩy, vd: 1, 3): ").strip()
        if nhap == "":
            print("Lỗi: Không được để trống!")
            continue
        cac_so = nhap.split(",")
        tap_chon = set()
        hop_le = True
        for s in cac_so:
            s = s.strip()
            if not s.isdigit() or int(s) < 1 or int(s) > len(tat_ca_tl):
                print("Lỗi: '" + s + "' không hợp lệ (chỉ nhập từ 1 đến " + str(len(tat_ca_tl)) + ").")
                hop_le = False
                break
            tap_chon.add(tat_ca_tl[int(s) - 1])
        if hop_le:
            return tap_chon