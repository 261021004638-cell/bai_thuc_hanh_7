# Hệ thống tính tiền thẻ thành viên quán cà phê 

## Mô tả bài toán
Chương trình giới thiệu các hạng thẻ thành viên của quán cà phê, cho phép người dùng chọn hạng thẻ, nhập tổng hóa đơn, kiểm tra tính hợp lệ của dữ liệu và tính toán chi tiết số tiền được giảm cũng như số tiền phải trả.

* **Đầu vào:** Hạng thẻ (`A` hoặc `B`), tổng hóa đơn là số nguyên không âm (đồng).
* **Đầu ra:** Thông tin hóa đơn chi tiết gồm số tiền được giảm, số tiền phải trả sau giảm (làm tròn đến đồng), và tổng tiền nếu có cộng phí đăng ký thẻ năm đầu.

## Sơ đồ gọi hàm
```text
Chương trình chính (main)
    ├── chon_hang_the()
    │       └── gioi_thieu_hang_the()
    ├── kiem_tra_hop_le_so_tien(tong_tien)
    ├── tinh_so_tien_duoc_giam(hang, tong_tien)
    │       └── lay_ty_le_giam(hang)
    ├── tinh_tien_sau_giam(hang, tong_tien)
    │       └── lay_ty_le_giam(hang)
    ├── tinh_phi_the_va_hoa_don(hang, tong_tien)
    │       └── tinh_tien_sau_giam(hang, tong_tien)
    ├── hien_thi_hoa_don(hang, tong_tien, tien_giam, phai_tra)
    └── hoi_tiep_tuc()
```

## Chi tiết từng hàm

### 1. Nhóm hàm giới thiệu và chọn thẻ (`the_thanh_vien.py`)

* **`gioi_thieu_hang_the()`**
  * **Nhiệm vụ:** Hiển thị thông tin phí thành viên/năm và mức giảm giá của hai hạng thẻ A (200.000 đồng, giảm 25%) và B (100.000 đồng, giảm 10%).
  * **Tham số (Args):** Không có.
  * **Giá trị trả về (Returns):** `None` (chỉ in thông tin ra màn hình).

* **`chon_hang_the()`**
  * **Nhiệm vụ:** Gọi hàm `gioi_thieu_hang_the()`, yêu cầu người dùng nhập hạng thẻ (`A` hoặc `B`), tự động chuyển thành chữ hoa và hỏi lại nếu nhập sai.
  * **Tham số (Args):** Không có.
  * **Giá trị trả về (Returns):** `str` (`"A"` hoặc `"B"`).

* **`lay_ty_le_giam(hang)`**
  * **Nhiệm vụ:** Tra cứu và trả về tỷ lệ giảm giá tương ứng với hạng thẻ đã chọn.
  * **Tham số (Args):** `hang` (`str`) — `"A"` hoặc `"B"`.
  * **Giá trị trả về (Returns):** `float` (`0.25` cho hạng A, `0.10` cho hạng B).

---

### 2. Nhóm hàm kiểm tra và tính toán (`tinh_toan.py`)

* **`kiem_tra_hop_le_so_tien(tong_tien)`**
  * **Nhiệm vụ:** Kiểm tra xem giá trị hóa đơn người dùng nhập vào có phải là số không âm hay không.
  * **Tham số (Args):** `tong_tien` (`int`) — Giá trị hóa đơn cần kiểm tra.
  * **Giá trị trả về (Returns):** `bool` (`True` nếu `tong_tien >= 0`, ngược lại `False`).

* **`tinh_so_tien_duoc_giam(hang, tong_tien)`**
  * **Nhiệm vụ:** Gọi `lay_ty_le_giam(hang)` để tính riêng số tiền khách hàng được giảm trên hóa đơn, làm tròn đến đồng.
  * **Tham số (Args):** `hang` (`str`), `tong_tien` (`int`, không âm).
  * **Giá trị trả về (Returns):** `int` — Số tiền được giảm (đồng).

* **`tinh_tien_sau_giam(hang, tong_tien)`**
  * **Nhiệm vụ:** Tính số tiền hóa đơn khách phải trả sau khi trừ phần giảm giá (không cộng phí thẻ), làm tròn đến đồng.
  * **Tham số (Args):** `hang` (`str`), `tong_tien` (`int`, không âm).
  * **Giá trị trả về (Returns):** `int` — Số tiền phải trả sau giảm (đồng).

* **`tinh_phi_the_va_hoa_don(hang, tong_tien)`**
  * **Nhiệm vụ:** Tính tổng số tiền khách cần thanh toán nếu đăng ký thẻ mới ngay trong hóa đơn này (gồm tiền hóa đơn sau giảm cộng thêm phí thẻ năm đầu).
  * **Tham số (Args):** `hang` (`str`), `tong_tien` (`int`, không âm).
  * **Giá trị trả về (Returns):** `int` — Tổng tiền gồm cả phí thẻ (đồng).

---

### 3. Nhóm hàm giao diện và điều phối (`giao_dien.py`)

* **`hien_thi_hoa_don(hang, tong_tien, tien_giam, phai_tra)`**
  * **Nhiệm vụ:** In ra hóa đơn hoàn chỉnh và rõ ràng gồm hạng thẻ, tổng tiền gốc, số tiền được giảm và số tiền thực trả.
  * **Tham số (Args):** `hang` (`str`), `tong_tien` (`int`), `tien_giam` (`int`), `phai_tra` (`int`).
  * **Giá trị trả về (Returns):** `None` (chỉ in kết quả ra màn hình).

* **`hoi_tiep_tuc()`**
  * **Nhiệm vụ:** Hỏi người dùng có muốn tiếp tục tính hóa đơn khác không (chỉ chấp nhận `"C"` hoặc `"K"`, hỏi lại nếu nhập sai).
  * **Tham số (Args):** Không có.
  * **Giá trị trả về (Returns):** `bool` (`True` nếu chọn `"C"`, `False` nếu chọn `"K"`).
```
