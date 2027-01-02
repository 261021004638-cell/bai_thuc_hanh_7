## 1. Hàm `kiem_tra_hop_le_hang`

| *STT* | *Dữ liệu kiểm thử* | *Kết quả mong đợi* | *Kết quả thực tế* | *Trạng thái* | *Ghi chú* |
| ----- | ----- | ----- | ----- | ----- | ----- |
| 1 | `kiem_tra_hop_le_hang("A")` | `True` | `True` | Pass | Hạng A hợp lệ |
| 2 | `kiem_tra_hop_le_hang("B")` | `True` | `True` | Pass | Hạng B hợp lệ |
| 3 | `kiem_tra_hop_le_hang("C")` | `False` | `False` | Pass | Hạng C không hợp lệ |
| 4 | `kiem_tra_hop_le_hang("a")` | `False` | `False` | Pass | Chữ thường không hợp lệ |
| 5 | `kiem_tra_hop_le_hang("")` | `False` | `False` | Pass | Chuỗi rỗng không hợp lệ |

## 2. Hàm `kiem_tra_hop_le_so_tien`

| *STT* | *Dữ liệu kiểm thử* | *Kết quả mong đợi* | *Kết quả thực tế* | *Trạng thái* | *Ghi chú* |
| ----- | ----- | ----- | ----- | ----- | ----- |
| 1 | `kiem_tra_hop_le_so_tien(-50000)` | `False` | `False` | Pass | Số tiền âm không hợp lệ |
| 2 | `kiem_tra_hop_le_so_tien(0)` | `True` | `True` | Pass | Số tiền bằng 0 hợp lệ |
| 3 | `kiem_tra_hop_le_so_tien(50000)` | `True` | `True` | Pass | Số tiền dương hợp lệ |

## 3. Hàm `lay_phi_the`

| *STT* | *Dữ liệu kiểm thử* | *Kết quả mong đợi* | *Kết quả thực tế* | *Trạng thái* | *Ghi chú* |
| ----- | ----- | ----- | ----- | ----- | ----- |
| 1 | `lay_phi_the("A")` | `200000` | `200000` | Pass | Phí thẻ hạng A là 200.000đ |
| 2 | `lay_phi_the("B")` | `100000` | `100000` | Pass | Phí thẻ hạng B là 100.000đ |
| 3 | `lay_phi_the("C")` | `0` | `0` | Pass | Hạng không hợp lệ trả về 0 |

## 4. Hàm `tinh_so_tien_duoc_giam`

| *STT* | *Dữ liệu kiểm thử* | *Kết quả mong đợi* | *Kết quả thực tế* | *Trạng thái* | *Ghi chú* |
| ----- | ----- | ----- | ----- | ----- | ----- |
| 1 | `tinh_so_tien_duoc_giam("A", 120000)` | `30000` | `30000` | Pass | Hạng A giảm 25% của 120.000 |
| 2 | `tinh_so_tien_duoc_giam("B", 120000)` | `12000` | `12000` | Pass | Hạng B giảm 10% của 120.000 |

## 5. Hàm `tinh_phi_the_va_hoa_don`

| *STT* | *Dữ liệu kiểm thử* | *Kết quả mong đợi* | *Kết quả thực tế* | *Trạng thái* | *Ghi chú* |
| ----- | ----- | ----- | ----- | ----- | ----- |
| 1 | `tinh_phi_the_va_hoa_don("A", 120000)` | `290000` | `290000` | Pass | Phí thẻ A 200.000 + hóa đơn sau giảm 90.000 |
| 2 | `tinh_phi_the_va_hoa_don("A", 0)` | `200000` | `200000` | Pass | Hóa đơn 0đ, chỉ tính phí thẻ A 200.000 |
| 3 | `tinh_phi_the_va_hoa_don("B", 120000)` | `208000` | `208000` | Pass | Phí thẻ B 100.000 + hóa đơn sau giảm 108.000 |
| 4 | `tinh_phi_the_va_hoa_don("B", 0)` | `100000` | `100000` | Pass | Hóa đơn 0đ, chỉ tính phí thẻ B 100.000 |

## 6. Hàm `tinh_tien_thua`

| *STT* | *Dữ liệu kiểm thử* | *Kết quả mong đợi* | *Kết quả thực tế* | *Trạng thái* | *Ghi chú* |
| ----- | ----- | ----- | ----- | ----- | ----- |
| 1 | `tinh_tien_thua("A", 120000, 100000)` | `10000` | `10000` | Pass | Hạng A cần trả 90.000, khách đưa 100.000 (thừa 10.000) |
| 2 | `tinh_tien_thua("A", 120000, 90000)` | `0` | `0` | Pass | Hạng A cần trả 90.000, khách đưa đúng 90.000 (vừa đủ) |
| 3 | `tinh_tien_thua("A", 120000, 50000)` | `-40000` | `-40000` | Pass | Hạng A cần trả 90.000, khách đưa 50.000 (thiếu 40.000) |
| 4 | `tinh_tien_thua("B", 120000, 120000)` | `12000` | `12000` | Pass | Hạng B cần trả 108.000, khách đưa 120.000 (thừa 12.000) |
| 5 | `tinh_tien_thua("B", 120000, 108000)` | `0` | `0` | Pass | Hạng B cần trả 108.000, khách đưa đúng 108.000 (vừa đủ) |
| 6 | `tinh_tien_thua("B", 120000, 100000)` | `-8000` | `-8000` | Pass | Hạng B cần trả 108.000, khách đưa 100.000 (thiếu 8.000) |

## 7. Hàm `tinh_tien_loi_khi_dang_ki`

| *STT* | *Dữ liệu kiểm thử* | *Kết quả mong đợi* | *Kết quả thực tế* | *Trạng thái* | *Ghi chú* |
| ----- | ----- | ----- | ----- | ----- | ----- |
| 1 | `tinh_tien_loi_khi_dang_ki("A", 1000000)` | `50000` | `50000` | Pass | Có lợi (giảm 250.000 - phí 200.000) |
| 2 | `tinh_tien_loi_khi_dang_ki("A", 800000)` | `0` | `0` | Pass | Hòa vốn (giảm 200.000 - phí 200.000) |
| 3 | `tinh_tien_loi_khi_dang_ki("A", 500000)` | `-75000` | `-75000` | Pass | Bị lỗ (giảm 125.000 - phí 200.000) |
| 4 | `tinh_tien_loi_khi_dang_ki("A", 0)` | `-200000` | `-200000` | Pass | Hóa đơn 0đ, tốn phí thẻ A |
| 5 | `tinh_tien_loi_khi_dang_ki("B", 2000000)` | `100000` | `100000` | Pass | Có lợi (giảm 200.000 - phí 100.000) |
| 6 | `tinh_tien_loi_khi_dang_ki("B", 1000000)` | `0` | `0` | Pass | Hòa vốn (giảm 100.000 - phí 100.000) |
| 7 | `tinh_tien_loi_khi_dang_ki("B", 500000)` | `-50000` | `-50000` | Pass | Bị lỗ (giảm 50.000 - phí 100.000) |
| 8 | `tinh_tien_loi_khi_dang_ki("B", 0)` | `-100000` | `-100000` | Pass | Hóa đơn 0đ, tốn phí thẻ B |
| 9 | `tinh_tien_loi_khi_dang_ki("A", -100000)` | `0` | `0` | Pass | Hóa đơn âm |
| 10 | `tinh_tien_loi_khi_dang_ki("B", -50000)` | `0` | `0` | Pass | Hóa đơn âm |

## 8. Hàm `so_sanh_hang_the`

| *STT* | *Dữ liệu kiểm thử* | *Kết quả mong đợi* | *Kết quả thực tế* | *Trạng thái* | *Ghi chú* |
| ----- | ----- | ----- | ----- | ----- | ----- |
| 1 | `so_sanh_hang_the("A", "B", 1000000)` | `150000` | `150000` | Pass | Hạng A tiết kiệm hơn hạng B 150.000đ |
| 2 | `so_sanh_hang_the("B", "A", 1000000)` | `-150000` | `-150000` | Pass | Hạng B tiết kiệm ít hơn hạng A 150.000đ |
| 3 | `so_sanh_hang_the("A", "A", 1000000)` | `0` | `0` | Pass | Cùng hạng thẻ, không chênh lệch |
| 4 | `so_sanh_hang_the("A", "B", -50000)` | `0` | `0` | Pass | Hóa đơn âm trả về 0 |

## 9. Hàm `goi_y_hang_the_toi_uu`

| *STT* | *Dữ liệu kiểm thử* | *Kết quả mong đợi* | *Kết quả thực tế* | *Trạng thái* | *Ghi chú* |
| ----- | ----- | ----- | ----- | ----- | ----- |
| 1 | `goi_y_hang_the_toi_uu(500000)` | `"Không đăng ký"` | `"Không đăng ký"` | Pass | Đăng ký thẻ A hay B đều lỗ |
| 2 | `goi_y_hang_the_toi_uu(2000000)` | `"Nên đăng ký thẻ hạng A"` | `"Nên đăng ký thẻ hạng A"` | Pass | Hạng A tiết kiệm nhiều nhất (300.000đ) |
