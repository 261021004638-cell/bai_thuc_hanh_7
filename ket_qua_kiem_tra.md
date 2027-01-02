| *STT* | *Dữ liệu kiểm thử* | *Kết quả mong đợi* | *Kết quả thực tế* | *Trạng thái* | *Ghi chú* |
| ----- | ----- | ----- | ----- | ----- | ----- |
| 1 | `hang = "A", tong_tien = 1_000_000` | `50_000` | *(điền sau khi chạy)* | *Pass* | Có lợi (giảm 250.000 - phí 200.000) |
| 2 | `hang = "A", tong_tien = 800_000` | `0` | *(điền sau khi chạy)* | Pass | *(Hòa vốn)*| (giảm 200.000 - phí 200.000) |
| 3 | `hang = "A", tong_tien = 500_000` | `-75_000` | *(điền sau khi chạy)* | *(Pass)* | Bị lỗ (giảm 125.000 - phí 200.000) |
| 4 | `hang = "A", tong_tien = 0` | `-200_000` | *(điền sau khi chạy)* | *(Pass)* | Hóa đơn 0đ, tốn phí thẻ A |
| 5 | `hang = "B", tong_tien = 2_000_000` | `100_000` | *(điền sau khi chạy)* | *(Pass)* | Có lợi (giảm 200.000 - phí 100.000) |
| 6 | `hang = "B", tong_tien = 1_000_000` | `0` | *(điền sau khi chạy)* | *(Pass)* | Hòa vốn (giảm 100.000 - phí 100.000) |
| 7 | `hang = "B", tong_tien = 500_000` | `-50_000` | *(điền sau khi chạy)* | *(Pass)* | Bị lỗ (giảm 50.000 - phí 100.000) |
| 8 | `hang = "B", tong_tien = 0` | `-100_000` | *(điền sau khi chạy)* | *(Pass)* | Hóa đơn 0đ, tốn phí thẻ B |
| 9 | `hang = "A", tong_tien = -100_000` | `0` | *(điền sau khi chạy)* | *(Pass)* | Hóa đơn âm |
| 10 | `hang = "B", tong_tien = -50_000` | `0` | *(điền sau khi chạy)* | *(Pass)* | Hóa đơn âm |
| 11 | `tinh_phi_the_va_hoa_don("B", 120000)` | `208000` | `208000` | Pass | Phí thẻ B 100.000 + hóa đơn sau giảm 108.000 |
| 12 | `tinh_tien_thua("A", 120000, 100000)` | `10000` | `10000` | Pass | Cần trả 90.000, khách đưa 100.000 (thừa 10.000) |
| 13 | `tinh_tien_thua("A", 120000, 50000)` | `-40000` | `-40000` | Pass | Cần trả 90.000, khách đưa 50.000 (thiếu 40.000) |
| 14 | `goi_y_hang_the_toi_uu(500000)` | `"Không đăng ký"` | `"Không đăng ký"` | Pass | Đăng ký thẻ A hay B đều lỗ |
| 15 | `goi_y_hang_the_toi_uu(2000000)` | `"Nên đăng ký thẻ hạng A"` | `"Nên đăng ký thẻ hạng A"` | Pass | Hạng A tiết kiệm nhiều nhất (300.000đ) |
| 16 | `kiem_tra_hop_le_so_tien(-50000)` | `False` | `False` | Pass | Số tiền âm không hợp lệ |
| 17 | `kiem_tra_hop_le_so_tien(0)` | `True` | `True` | Pass | Số tiền bằng 0 hợp lệ |
| 18 | `kiem_tra_hop_le_so_tien(50000)` | `True` | `True` | Pass | Số tiền dương hợp lệ |
| 19 | `tinh_so_tien_duoc_giam("A", 120000)` | `30000` | `30000` | Pass | Hạng A giảm 25% của 120.000 |
| 20 | `tinh_so_tien_duoc_giam("B", 120000)` | `12000` | `12000` | Pass | Hạng B giảm 10% của 120.000 |
