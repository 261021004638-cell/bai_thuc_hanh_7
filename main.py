"""Điều phối toàn bộ luồng thanh toán và tư vấn thẻ thành viên cho khách hàng.

    Quy trình thực hiện:
        1. Nhập và kiểm tra tổng số tiền hóa đơn:
           - Yêu cầu người dùng nhập tổng tiền hóa đơn (đồng).
           - Gọi `kiem_tra_hop_le_so_tien(tong_tien)` để xác thực. Nếu không hợp lệ
             (số âm hoặc sai định dạng), thông báo lỗi và yêu cầu nhập lại cho đến khi đúng.

        2. Lựa chọn hạng thẻ thành viên hiện có:
           - Gọi `gioi_thieu_hang_the()` để hiển thị thông tin ưu đãi các hạng thẻ.
           - Hỏi người dùng chọn hạng thẻ ("A", "B" hoặc không có thẻ / bỏ qua).

        3. Xử lý theo lựa chọn của khách hàng:
           - Trường hợp đã chọn thẻ ("A" hoặc "B"):
             + Gọi `tinh_so_tien_duoc_giam(hang, tong_tien)` và hiển thị số tiền được giảm.
             + Gọi `tinh_tien_sau_giam(hang, tong_tien)` để tính số tiền khách cần thanh toán.
             + Nhập số tiền khách đưa, gọi `tinh_tien_thua(hang, tong_tien, tien_khach_dua)`
               để tính và hiển thị tiền thừa trả lại (hoặc thông báo số tiền còn thiếu nếu âm).

           - Trường hợp không chọn thẻ:
             + Gọi `goi_y_hang_the_toi_uu(tong_tien)` để tư vấn phương án có lợi nhất cho khách.
             + Hỏi khách hàng có muốn đăng ký thẻ mới hay không:
               * Nếu CÓ: Gọi `chon_hang_the()` để khách chọn hạng muốn đăng ký ("A" hoặc "B"),
                 sau đó gọi `tinh_phi_the_va_hoa_don(hang, tong_tien)` để tính tổng tiền gồm
                 phí thẻ năm đầu và hóa đơn sau giảm. Tiếp tục nhập tiền khách đưa và tính tiền thừa.
               * Nếu KHÔNG: Giữ nguyên tổng tiền hóa đơn ban đầu (không giảm giá), nhập tiền
                 khách đưa và tính tiền thừa trả lại.

    Args:
        Không có.

    Returns:
        None: Chỉ thực hiện tương tác nhập/xuất thông tin và thanh toán trên console.
    """

from thanh_vien import(
    kiem_tra_hop_le_so_tien,
    tinh_phi_the_va_hoa_don,
    tinh_so_tien_duoc_giam,
    tinh_tien_sau_giam,
    tinh_tien_thua,
    tinh_tien_loi_khi_dang_ki,
    goi_y_hang_the_toi_uu
)
from the_thanh_vien import(
    tinh_tien_sau_giam,
    chon_hang_the
)
# nhập tổng tiền và kiểm tra hợp lệ
tong_tien =0
tong_tien = kiem_tra_hop_le_so_tien(tong_tien)

while True:
    hang = input(f'Chọn hạng thẻ hiện có (A, B, nhập "khong" nếu không có thẻ: ').strip().upper()
    if hang in ("A", "B", "K","KO","KHONG"): # kiểm tra nếu hạng thẻ hợp lệ hoặc không có thẻ
        break
    print(f'Lỗi: Chỉ được nhập "A", "B" hoặc "khong" nếu không có thẻ')

if hang in ("K","KO","KHONG"): # kiểm tra nếu không có thẻ thì hiện thông báo không có thẻ và tổng tiền
    print(f"Bạn chọn không có thẻ. Tổng tiền hóa đơn: {tong_tien:,} VNĐ.")
else: # nếu có thẻ thì thông báo hạng thẻ và tổng hóa đơn
    print(f"Bạn đã chọn hạng thẻ {hang}. Tổng tiền hóa đơn: {tong_tien:,} VNĐ.")

if isinstance(hang, str): # kiểm tra hạng thẻ có phải là chuỗi không
    hang = hang.strip().upper()
if hang == "A" or hang == "B": # kiểm tra nếu hạng A hoặc B thì tính tiền được giảm và tiền khách cần thanh toán
    so_tien_giam = tinh_so_tien_duoc_giam(hang, tong_tien)
    print(f"Số tiền được giảm (hạng {hang}): {so_tien_giam:,.0f} VNĐ")

    tien_can_tra = tinh_tien_sau_giam(hang, tong_tien)
    print(f"Số tiền khách cần thanh toán: {tien_can_tra:,.0f} VNĐ")

    tien_khach_dua = float(input("Nhập số tiền khách đưa: "))
    tien_thua = tinh_tien_thua(hang, tong_tien, tien_khach_dua)

    if tien_thua >= 0: 
        print(f"Tiền thừa trả lại khách: {tien_thua:,.0f} VNĐ")
    else:
        print(f"Số tiền khách còn thiếu: {abs(tien_thua):,.0f}")

else: # nếu không có thẻ thì gợi ý hạng thẻ tối ưu và tính tiền lời khi đăng ký thẻ
    goi_y = goi_y_hang_the_toi_uu(tong_tien)
    print(f"Gợi ý tối ưu:\n {goi_y}")
    for i in ("A","B"): # kiểm tra từng hạng thẻ A và B để tính tiền lời khi đăng ký thẻ
        chenh_lech = tinh_tien_loi_khi_dang_ki(i, tong_tien)
        if chenh_lech > 0:
            print(f"Khi đăng ký hạng {i}, tiết kiệm được {chenh_lech:,.0f} VNĐ")
        elif chenh_lech < 0:
            print(f"Khi đăng ký hạng {i}, tốn thêm {abs(chenh_lech):,.0f} VNĐ")
        else:
            print(f"Khi đăng ký hạng {i}, hòa vốn (0 VNĐ)")
    while True: # hỏi khách có muốn đăng ký thẻ mới không và xử lý theo lựa chọn
        dang_ky = input("Bạn có muốn đăng ký thẻ mới không? (YES/NO): ").strip().lower()
        if dang_ky in ("co","c","y","yes"): # kiểm tra khách có đăng ký thẻ mới thì gọi hàm chon_hang_the() để chọn hạng thẻ và tính tiền phải trả
            hang_moi = chon_hang_the()
            if isinstance(hang_moi, str): # kiểm tra hạng thẻ mới có phải là chuỗi không
                hang_moi = hang_moi.strip().upper()
                if hang_moi == "A" or hang_moi == "B": # kiểm tra nếu hạng A hoặc B thì tính tiền được giảm và tiền khách cần thanh toán
                    so_tien_giam = tinh_so_tien_duoc_giam(hang_moi, tong_tien)
                    print(f"Số tiền được giảm (hạng {hang_moi}): {so_tien_giam:,.0f} VNĐ")
                    tong_thanh_toan = tinh_phi_the_va_hoa_don(hang_moi, tong_tien)
                    print(f"Tổng tiền thanh toán (Gồm phí thẻ và hóa đơn sau giảm): {tong_thanh_toan:,.0f}")
                    tien_khach_dua = float(input("Nhập số tiền khách đưa: "))
                    tien_thua = tinh_tien_thua(hang_moi, tong_tien, tien_khach_dua, dang_ky_moi=True)

                    if tien_thua >= 0:
                        print(f"Tiền thừa trả lại khách: {tien_thua:,.0f} VNĐ")
                    else:
                        print(f"Số tiền khách còn thiếu: {abs(tien_thua):,.0f}")
                    break
                else: # khách không chọn thẻ thì giữ nguyên hóa đơn ban đầu và tính tiền thừa
                    print("Chưa chọn hạng thẻ hợp lệ, giữ nguyên hóa đơn ban đầu.")
                    tong_thanh_toan = tong_tien
                    print(f"Tổng tiền khách cần thanh toán: {tong_thanh_toan:,.0f}")        
                    tien_khach_dua = float(input("Nhập số tiền khách đưa: "))
                    tien_thua = tinh_tien_thua(hang, tong_thanh_toan, tien_khach_dua)
            
                    if tien_thua >= 0:
                        print(f"Tiền thừa trả lại khách: {tien_thua:,.0f} VNĐ")
                    else:
                        print(f"Số tiền khách còn thiếu: {abs(tien_thua):,.0f}")
                break
        elif dang_ky in ("n", "no","k","ko","khong"): # nếu khách không đăng ký thì giữ nguyên hóa đơn ban đầu và tính tiền thừa
            print("Số tiền được giảm giá: 0 VNĐ")
            tien_khach_dua = float(input("Nhập số tiền khách đưa: "))
            tong_thanh_toan = tong_tien
            tien_thua = tinh_tien_thua(hang, tong_thanh_toan, tien_khach_dua)
            if tien_thua >= 0:
                print(f"Tiền thừa trả lại khách: {tien_thua:,.0f} VNĐ")
            else:
                print(f"Số tiền khách còn thiếu: {abs(tien_thua):,.0f}")
            break
                
