from the_thanh_vien import (
    gioi_thieu_hang_the,
    tinh_tien_sau_giam,
)
def kiem_tra_hop_le_so_tien(tong_tien): # Hàm này Mạnh làm
    """Kiểm tra xem giá trị hóa đơn có phải là số không âm hay không.

    Args:
        tong_tien (int): Giá trị hóa đơn cần kiểm tra.

    Returns:
        bool: True nếu tong_tien >= 0, ngược lại False.
    """
    while True:
        tong_tien = input("Nhập tổng tiền hóa đơn (đồng): ")
        if tong_tien.startswith('-') and tong_tien[1:].isdigit():
            print('Lỗi: Tổng tiền không được là số âm. Vui lòng nhập lại')
        elif tong_tien.isdigit():
                tong_tien = int(tong_tien)
                break
        else:
            print('Lỗi: Sai định dạng! Vui lòng nhập số nguyên hợp lệ')
    return tong_tien


def tinh_so_tien_duoc_giam(hang, tong_tien): # Hàm này Mạnh làm
    """Tính riêng số tiền khách hàng được giảm trên hóa đơn.

    Gọi hàm lay_ty_le_giam(hang) để lấy tỷ lệ giảm giá, làm tròn đến đồng.

    Args:
        hang (str): Hạng thẻ ("A" giảm 25%, "B" giảm 10%).
        tong_tien (int): Tổng hóa đơn không âm, đơn vị đồng.

    Returns:
        int: Số tiền được giảm (đồng).
    """
    if hang == "A":
        return round(tong_tien * 0.25)
    elif hang == "B":
        return round(tong_tien * 0.10)
    else:
        return 0

def tinh_tien_loi_khi_dang_ki(hang, tong_tien): #Hàm này Mạnh làm
    """Tính số tiền khách hàng tiết kiệm được(hoặc phải trả thêm) nếu đăng kí thẻ ngay
    Lấy tổng hóa đơn ban đầu trừ đi tổng chi phí gồm phí thẻ và hóa đơn sau giảm.
    Args:
        hang (str): Hạng thẻ dự định đăng kí ("A" hoặc "B").
        tong_tien (int): tổng hóa đơn không âm, đơn vị đồng.
    Returns:
        int: số tiền chênh lệch (đồng). số dương là có lợi (tiết kiệm được)
             số âm là bị lỗ thêm tiền so với không đăng kí.
    """
    if tong_tien < 0:
        return 0
    if hang == "A":
        phi_the = 200000
    elif hang == "B":
        phi_the = 100000
    tien_sau_giam = tinh_tien_sau_giam(hang, tong_tien)
    tong_chi_phi = phi_the + tien_sau_giam
    
    return tong_tien - tong_chi_phi

def tinh_phi_the_va_hoa_don(hang, tong_tien): #Hàm này Minh làm
    """Tính tổng tiền gồm hóa đơn sau giảm và phí đăng ký thẻ năm đầu.

    Phí thẻ: Hạng A là 200.000 đồng/năm, Hạng B là 100.000 đồng/năm.

    Args:
        hang (str): Hạng thẻ đăng ký mới ("A" hoặc "B")
        tong_tien (int): Tổng hóa đơn không âm, đơn vị đồng/
    Returns:
        int: Tổng số tiền cần thanh toán bao gồm cả phí thẻ (đồng).
    """
    phi_the = 0
    giam_gia = 0
    if hang == "A":
        phi_the = 200000
        giam_gia = 0.25
    elif hang == "B":
        phi_the = 100000
        giam_gia = 0.1
    
    tong_thanh_toan = phi_the + int(round(tong_tien * (1 - giam_gia)))
    return tong_thanh_toan


def tinh_tien_thua(hang, tong_tien, tien_khach_dua, dang_ky_moi = False): # Hàm này Minh làm
    """Tính số tiền thừa cần trả lại cho khách hàng sau khi thanh toán hóa đơn đã giảm giá.

    Gọi hàm tinh_tien_sau_giam(hang, tong_tien) để lấy số tiền khách phải trả.

    Args:
        hang (str): Hạng thẻ ("A" giảm 25%, "B" giảm 10%).
        tong_tien (int): Tổng hóa đơn không âm, đơn vị đồng.
        tien_khach_dua (int): Số tiền khách hàng đưa để thanh toán (đồng).

    Returns:
        int: Số tiền thừa trả lại khách (đồng). Trả về số âm nếu khách đưa chưa đủ tiền.
    """
    if dang_ky_moi and hang in ("A","B"):
        tien_phai_tra = tinh_phi_the_va_hoa_don(hang, tong_tien)
    else:
        tien_phai_tra = tinh_tien_sau_giam(hang, tong_tien)
    tien_thua = tien_khach_dua - tien_phai_tra
    return tien_thua


def goi_y_hang_the_toi_uu(tong_tien): # Hàm này Minh làm
    """Gợi ý phương án thanh toán có lợi nhất cho khách hàng dựa trên tổng hóa đơn.

    So sánh tổng chi phí giữa việc không đăng ký thẻ, đăng ký Hạng A và đăng ký Hạng B
    (gọi hàm tinh_phi_the_va_hoa_don để lấy tổng tiền cần trả của từng hạng).

    Args:
        tong_tien (int): Tổng hóa đơn không âm, đơn vị đồng.

    Returns:
        str: Phương án tối ưu nhất ("A", "B", hoặc "Khong dang ky").
    """
    chi_phi_khong_the = tong_tien
    chi_phi_A = tinh_phi_the_va_hoa_don("A", tong_tien)
    chi_phi_B = tinh_phi_the_va_hoa_don("B", tong_tien)
    if chi_phi_khong_the < chi_phi_A and chi_phi_khong_the < chi_phi_B:
        return "Không đăng ký"
    elif chi_phi_A <= chi_phi_B:
        return "Nên đăng ký thẻ hạng A"
    else:
        return "Nên đăng ký thẻ hạng B"


