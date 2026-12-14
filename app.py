PHI_MOI_GIO = 8000
SUC_CHUA = 3
GIA_CO_BAN = {"xe_may": 3000, "o_to": 20000}
bai_xe = []
# mỗi xe: {"bien_so": ..., "loai": ..., "gio_vao": ...}

def _tim_xe(bien_so):
    for xe in bai_xe:
        if xe["bien_so"] == bien_so:
            return xe
    return None

def gui_xe(bien_so, loai, gio_vao):
    if len(bai_xe) >= SUC_CHUA:
        return False
    if loai not in GIA_CO_BAN:
        return False
    if _tim_xe(bien_so) is not None:
        return False
    bai_xe.append({"bien_so": bien_so, "loai": loai, "gio_vao": gio_vao})
    return True


def xem_bai_xe():
    for xe in bai_xe:
        print(f"Biển số: {xe['bien_so']} | Loại xe: {xe['loai']} | Giờ vào: {xe['gio_vao']}")
    return SUC_CHUA - len(bai_xe)    

def _tinh_phi(loai, gio_vao, gio_ra):
    so_gio = gio_ra - gio_vao
    phi = GIA_CO_BAN[loai]
    if so_gio > 2:
        phi += (so_gio - 2) * PHI_MOI_GIO
    return phi

def lay_xe(bien_so, gio_ra):
    xe = _tim_xe(bien_so)
    if xe is None or gio_ra < xe["gio_vao"]:
        return -1
    phi = _tinh_phi(xe["loai"], xe["gio_vao"], gio_ra)
    bai_xe.remove(xe)
    return phi


if __name__ == "__main__":
    print("Quản lý nhà gửi xe")