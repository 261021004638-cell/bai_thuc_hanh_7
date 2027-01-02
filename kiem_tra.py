from thanh_vien import (
    kiem_tra_hop_le_so_tien,
    tinh_phi_the_va_hoa_don,
    tinh_tien_thua,
    goi_y_hang_the_toi_uu,
    tinh_so_tien_duoc_giam,
    tinh_tien_loi_khi_dang_ki,
)
# danh sách test các hàm trong thanh_vien.py
test = [ 
    ('tinh_phi_the_va_hoa_don("B", 120000)', tinh_phi_the_va_hoa_don("B", 120000), 208000),
    ('tinh_phi_the_va_hoa_don("A", 120000)', tinh_phi_the_va_hoa_don("A", 120000), 290000),
    ('tinh_tien_thua("A", 120000, 100000)', tinh_tien_thua("A", 120000, 100000), 10000),
    ('tinh_tien_thua("A", 120000, 50000)', tinh_tien_thua("A", 120000, 50000), -40000),
    ('tinh_tien_thua("B", 120000, 100000)', tinh_tien_thua("B", 120000, 100000), 20000),
    ('tinh_tien_thua("B", 120000, 50000)', tinh_tien_thua("B", 120000, 50000), -30000),
    ("goi_y_hang_the_toi_uu(500000)", goi_y_hang_the_toi_uu(500000), "Không đăng ký"),
    ("goi_y_hang_the_toi_uu(2000000)", goi_y_hang_the_toi_uu(2000000), "Nên đăng ký thẻ hạng A"),
    ("kiem_tra_hop_so_tien(-50000)", kiem_tra_hop_le_so_tien(-50000), False),
    ("kiem_tra_hop_so_tien(0)", kiem_tra_hop_le_so_tien(0), True),
    ("kiem_tra_hop_so_tien(50000)", kiem_tra_hop_le_so_tien(50000), True),
    ("tinh_so_tien_duoc_giam('A',120000)", tinh_so_tien_duoc_giam('A',120000), 30000),
    ("tinh_so_tien_duoc_giam('B',120000)", tinh_so_tien_duoc_giam('B',120000), 12000),
    ("tinh_tien_loi_khi_dang_ki('A', 1000000)", tinh_tien_loi_khi_dang_ki('A', 1000000), 50000),
    ("tinh_tien_loi_khi_dang_ki('A',800000)", tinh_tien_loi_khi_dang_ki('A',800000), 0),
    ("tinh_tien_loi_khi_dang_ki('A', 500000)", tinh_tien_loi_khi_dang_ki('A',500000), -25000),
    ("tinh_tien_loi_khi_dang_ki('B', 500000)", tinh_tien_loi_khi_dang_ki('B',500000), 0),
    ("tinh_tien_loi_khi_dang_ki('B', 200000)", tinh_tien_loi_khi_dang_ki('B',200000), -20000),
    ("tinh_tien_loi_khi_dang_ki('B', 100000)", tinh_tien_loi_khi_dang_ki('B',100000), -10000),



]

for ten_test, thuc_te,mong_doi in test: # chạy từng test case và in ra kết quả
    trang_thai = "Đạt" if thuc_te == mong_doi else "Lỗi" # so sánh kết quả thực tế với kết quả mong đợi
    print(f"[{trang_thai}] {ten_test} -> thực tế: {thuc_te} | mong đợi: {mong_doi}")