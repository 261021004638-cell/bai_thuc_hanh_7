from thanh_vien import (
    tinh_phi_the_va_hoa_don,
    tinh_tien_thua,
    goi_y_hang_the_toi_uu,
)

test = [
    ('tinh_phi_the_va_hoa_don("B", 120000)', tinh_phi_the_va_hoa_don("B", 120000), 208000),
    ('tinh_tien_thua("A", 120000, 100000)', tinh_tien_thua("A", 120000, 100000), 10000),
    ('tinh_tien_thua("A", 120000, 50000)', tinh_tien_thua("A", 120000, 50000), -40000),
    ("goi_y_hang_the_toi_uu(500000)", goi_y_hang_the_toi_uu(500000), "Không đăng ký"),
    ("goi_y_hang_the_toi_uu(2000000)", goi_y_hang_the_toi_uu(2000000), "Nên đăng ký thẻ hạng A"),
]

for ten_test, thuc_te,mong_doi in test:
    trang_thai = "Đạt" if thuc_te == mong_doi else "Lỗi"
    print(f"[{trang_thai}] {ten_test} -> thực tế: {thuc_te} | mong đợi: {mong_doi}")