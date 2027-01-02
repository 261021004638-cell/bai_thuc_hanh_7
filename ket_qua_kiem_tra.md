| *STT* | *Dữ liệu kiểm thử* | *Kết quả mong đợi* | *Kết quả thực tế* | *Trạng thái* | *Ghi chú* |
| ----- | ----- | ----- | ----- | ----- | ----- |
| 1 | `tinh_phi_the_va_hoa_don("B", 120000)` | `208000` | `208000` | Pass | Phí thẻ B 100.000 + hóa đơn sau giảm 108.000 |
| 2 | `tinh_tien_thua("A", 120000, 100000)` | `10000` | `10000` | Pass | Cần trả 90.000, khách đưa 100.000 (thừa 10.000) |
| 3 | `tinh_tien_thua("A", 120000, 50000)` | `-40000` | `-40000` | Pass | Cần trả 90.000, khách đưa 50.000 (thiếu 40.000) |
| 4 | `goi_y_hang_the_toi_uu(500000)` | `"Không đăng ký"` | `"Không đăng ký"` | Pass | Đăng ký thẻ A hay B đều lỗ |
| 5 | `goi_y_hang_the_toi_uu(2000000)` | `"Nên đăng ký thẻ hạng A"` | `"Nên đăng ký thẻ hạng A"` | Pass | Hạng A tiết kiệm nhiều nhất (300.000đ) |
| 6 | `kiem_tra_hop_le_so_tien(-50000)` | `False` | `False` | Pass | Số tiền âm không hợp lệ |
| 7 | `kiem_tra_hop_le_so_tien(0)` | `True` | `True` | Pass | Số tiền bằng 0 hợp lệ |
| 8 | `kiem_tra_hop_le_so_tien(50000)` | `True` | `True` | Pass | Số tiền dương hợp lệ |
| 9 | `tinh_so_tien_duoc_giam("A", 120000)` | `30000` | `30000` | Pass | Hạng A giảm 25% của 120.000 |
| 10 | `tinh_so_tien_duoc_giam("B", 120000)` | `12000` | `12000` | Pass | Hạng B giảm 10% của 120.000 |
| 11 | `tinh_tien_loi_khi_dang_ki("A", 1000000)` | `50000` | `50000` | Pass | Có lợi (giảm 250.000 - phí 200.000) |
| 12 | `tinh_tien_loi_khi_dang_ki("A", 800000)` | `0` | `0` | Pass | Hòa vốn (giảm 200.000 - phí 200.000) |
| 13 | `tinh_tien_loi_khi_dang_ki("A", 500000)` | `-75000` | `-75000` | Pass | Bị lỗ (giảm 125.000 - phí 200.000) |
| 14 | `tinh_tien_loi_khi_dang_ki("A", 0)` | `-200000` | `-200000` | Pass | Hóa đơn 0đ, tốn phí thẻ A |
| 15 | `tinh_tien_loi_khi_dang_ki("B", 2000000)` | `100000` | `100000` | Pass | Có lợi (giảm 200.000 - phí 100.000) |
| 16 | `tinh_tien_loi_khi_dang_ki("B", 1000000)` | `0` | `0` | Pass | Hòa vốn (giảm 100.000 - phí 100.000) |
| 17 | `tinh_tien_loi_khi_dang_ki("B", 500000)` | `-50000` | `-50000` | Pass | Bị lỗ (giảm 50.000 - phí 100.000) |
| 18 | `tinh_tien_loi_khi_dang_ki("B", 0)` | `-100000` | `-100000` | Pass | Hóa đơn 0đ, tốn phí thẻ B |
| 19 | `tinh_tien_loi_khi_dang_ki("A", -100000)` | `0` | `0` | Pass | Hóa đơn âm |
| 20 | `tinh_tien_loi_khi_dang_ki("B", -50000)` | `0` | `0` | Pass | Hóa đơn âm |
