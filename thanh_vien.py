def kiem_tra_hop_le_so_tien(tong_tien):
    """Kiểm tra xem giá trị hóa đơn có phải là số không âm hay không.

    Args:
        tong_tien (int): Giá trị hóa đơn cần kiểm tra.

    Returns:
        bool: True nếu tong_tien >= 0, ngược lại False.
    """
    pass #thay code vào cái pass này


def tinh_so_tien_duoc_giam(hang, tong_tien):
    """Tính riêng số tiền khách hàng được giảm trên hóa đơn.

    Gọi hàm lay_ty_le_giam(hang) để lấy tỷ lệ giảm giá, làm tròn đến đồng.

    Args:
        hang (str): Hạng thẻ ("A" giảm 25%, "B" giảm 10%).
        tong_tien (int): Tổng hóa đơn không âm, đơn vị đồng.

    Returns:
        int: Số tiền được giảm (đồng).
    """
    pass #thay code vào cái pass này

def tinh_tien_sau_giam(hang, tong_tien):
    """Tính tiền hóa đơn sau giảm giá.

    Không cộng chi phí thẻ thành viên vào hóa đơn.

    Args:
        hang (str): "A" giảm 25%, "B" giảm 10%.
        tong_tien (int): Tổng hóa đơn không âm, đơn vị đồng.

    Returns:
        int: Số tiền phải trả sau giảm, làm tròn đến đồng.
    """
    pass #thay code vào cái pass này

def tinh_phi_the_va_hoa_don(hang, tong_tien):
    """Tính tổng tiền gồm hóa đơn sau giảm và phí đăng ký thẻ năm đầu.

    Phí thẻ: Hạng A là 200.000 đồng/năm, Hạng B là 100.000 đồng/năm.

    Args:
        hang (str): Hạng thẻ đăng ký mới ("A" hoặc "B")
        tong_tien (int): Tổng hóa đơn không âm, đơn vị đồng/
    Returns:
        int: Tổng số tiền cần thanh toán bao gồm cả phí thẻ (đồng).
    """
    pass #thay code vào cái pass này
