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

#Lưu ý nhỏ khi bạn ghép 2 file để chạy:
# Hai file đang có chung hàm `tinh_tien_sau_giam`, bạn chỉ nên giữ lại một bản để tránh trùng lặp[cite: 1, 2].
# Hàm `goi_y_hang_the_toi_uu(tong_tien)` trong file `thanh_vien.py` hiện trả về các chuỗi `"Không đăng ký"`, `"Nên đăng ký thẻ hạng A"`, `
# "Nên đăng ký thẻ hạng B"` (khác một chút so với docstring mô tả trả về `"A"`, `"B"`, `"Khong dang ky"`), bạn chú ý khớp chuỗi nếu có dùng `if/else` kiểm tra kết quả trả về trong hàm `main`[cite: 1].
from thanh_vien import (
    kiem_tra_hop_le_so_tien,
    gioi_thieu_hang_the,
)


def main():
    """Điều phối toàn bộ luồng thanh toán và tư vấn thẻ thành viên cho khách hàng."""

    # Bước 1: Nhập và kiểm tra tổng số tiền hóa đơn
    while True:
        try:
            tong_tien = int(input("Nhập tổng tiền hóa đơn (đồng): "))
            if kiem_tra_hop_le_so_tien(tong_tien):
                break
            else:
                print("Lỗi: Tổng tiền không được là số âm. Vui lòng nhập lại!")
        except ValueError:
            print("Lỗi: Sai định dạng! Vui lòng nhập một số nguyên hợp lệ.")

    # Bước 2: Lựa chọn hạng thẻ thành viên hiện có
    gioi_thieu_hang_the()

    while True:
        hang = input("Chọn hạng thẻ hiện có (A, B hoặc nhấn Enter nếu không có thẻ): ").strip().upper()
        if hang in ("A", "B", ""):
            break
        print("Lỗi: Chỉ được nhập 'A', 'B' hoặc để trống (nhấn Enter). Vui lòng nhập lại!")

    # (Các bước tiếp theo: tính tiền, tư vấn thẻ tối ưu, tính tiền thừa...)
    if hang == "":
        print(f"Bạn chọn không có thẻ. Tổng tiền hóa đơn: {tong_tien:,} đồng.")
    else:
        print(f"Bạn đã chọn hạng thẻ {hang}. Tổng tiền hóa đơn: {tong_tien:,} đồng.")