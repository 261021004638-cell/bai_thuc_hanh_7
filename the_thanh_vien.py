def gioi_thieu_hang_the():
    """Hiển thị phí thành viên và mức giảm giá.
    Hạng A: 200.000 đồng/năm, giảm 25%
    Hạng B: 100.000 đồng/năm, giảm 10%
    Args:
        Không có
    Returns:
        None: Chỉ hiện thị thông tin
    """
    print("Hạng A: 200.000 đồng/năm, giảm 25%")
    print("Hạng B: 100.000 đồng/năm, giảm 10%")

def chon_hang_the():
    """Gọi gioi_thieu_hang_the(), nhận lựa chọn A hoặc B.
    Hỏi lại nếu lựa chọn không hợp lệ.
    Args: 
        Không có.
    Returns:
        str: "A" hoặc "B"
    """
    gioi_thieu_hang_the()
    hang = input("Mời bạn chọn hạng thẻ (A hoặc B): ")
    while hang != "A" and hang != "B":
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")
        hang = input("Mời bạn chọn hạng thẻ (A hoặc B): ")

    return hang

def tinh_tien_sau_giam(hang, tong_tien):
    """Tính tiền hóa đơn sau giảm giá.
    Args:
        hang (str): "A" giảm 25%, "B" giảm 10%.
        tong_tien (int):Tổng hóa đơn không âm, đơn vị đồng.
    Returns:
        int: Số tiền phải trả, làm tròn đến đồng.
    """
    if hang == "A":
        tien_sau_giam = tong_tien * (1-0.25)
    elif hang == "B":
        tien_sau_giam = tong_tien * (1-0.1)
    else:
        tien_sau_giam = tong_tien
    return round(tien_sau_giam)

hang_da_chon = chon_hang_the()
tong_tien = int(input("Nhập tổng tiền hóa đơn (đồng): "))
phai_tra = tinh_tien_sau_giam(hang_da_chon, tong_tien)
print("Số tiền phải trả là",phai_tra,"đồng")