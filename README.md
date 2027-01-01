# Chương Trình Quản Lý & Tính Tiền Thẻ Thành Viên Quán Cà Phê

## 1. Thành viên nhóm
- **Họ và tên:** Tạ Quang Minh (Trưởng nhóm) **MSV:** 261021004638
- **Họ và tên:** Phạm Tiến Mạnh **MSV:** 261021003765

## 2. Mô tả bài toán
- **Mục tiêu:** Xây dựng chương trình Python hỗ trợ tính toán hóa đơn theo hạng thẻ thành viên, tính tiền thừa trả khách và gợi ý phương án đăng ký thẻ có lợi nhất.
  - **Hạng A:** Phí 200.000 đồng/năm, giảm **25%** trên mỗi hóa đơn.
  - **Hạng B:** Phí 100.000 đồng/năm, giảm **10%** trên mỗi hóa đơn.
- **Đầu vào (Input):**
  - Hạng thẻ thành viên (`"A"` hoặc `"B"`).
  - Tổng tiền hóa đơn (số nguyên không âm, đơn vị: đồng).
  - Số tiền khách hàng đưa để thanh toán (đơn vị: đồng).
- **Đầu ra (Output):**
  - Kết quả kiểm tra tính hợp lệ của hóa đơn.
  - Số tiền được giảm, số tiền hóa đơn sau giảm (không gồm phí thẻ) và tổng tiền gồm cả phí đăng ký thẻ năm đầu.
  - Số tiền thừa cần trả lại khách (trả về số âm nếu khách đưa chưa đủ).
  - Tính xem nếu đăng ký thẻ ngay thì khách hàng được lợi gì.
  - Gợi ý hạng thẻ tối ưu nhất cho khách hàng (`"Không đăng ký"`, `"Nên đăng ký thẻ hạng A"`, hoặc `"Nên đăng ký thẻ hạng B"`).

---

## 3. Cấu trúc thư mục dự án
```text
th07-the-thanh-vien/
├── the_thanh_vien.py    # Chứa toàn bộ các hàm theo yêu cầu đề bài
├── thanh_vien.py        # Chứa toàn 6 hàm xây dựng thêm (Mạnh 3 hàm đầu, Minh 3 hàm sau)
├── kiem_tra.py          # Tệp kiểm thử độc lập các hàm trong thanh_vien.py
├── main.py              # Chạy toàn bộ dự án
├── .gitignore           # Bỏ qua file .env, __pycache__, file log
└── README.md            # Tài liệu hướng dẫn và đặc tả dự án
