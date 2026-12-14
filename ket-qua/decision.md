# Quyết định bàn giao · Day 27

Quyết định tạm thời dựa trên số đo của nhánh C. Sequence 05 đã chạy trên ngưỡng khóa và đang **Hold** để chờ đối chiếu CVAT. Điều kiện dưới đây nêu phạm vi cần kiểm trước khi chuyển sang Release hoặc Rework.

| Sequence | Đơn vị | Quyết định | Bằng chứng định lượng | Điều kiện |
| --- | --- | --- | --- | --- |
| 01 | cam03, frame 8–19 | Hold | 1,10° quy đổi. Xe đỗ 18,71 px, xe chạy 20,53 px | Đối chiếu cả hai nhóm trước và sau frame 8. Nếu cùng lệch, Rework mã SNS và đo lại sau khi hiệu chuẩn, đạt ≤0,5° và khớp ảnh |
| 01 | Track 3, frame 10–19 | Hold | Chiều dài 4,35 → 5,44 m, tăng 25% | So cam01 trước và trong đoạn. Nếu box không ôm thân xe, Rework mã LBL, sửa kích thước rồi so lại đầu, đuôi xe và điểm LiDAR |
| 02 | Mỗi camera | Hold | 0 cờ. Chênh xe chạy–xe đỗ lớn nhất 4,48 px ở cam03 frame 1 | So mẫu frame 1 trên ba camera. Nếu hình chiếu và LiDAR khớp, xét Release từng camera |
| 03 | cam05, frame 0–9 | Hold | Xe đỗ 1,93 px, xe chạy 12,48 px | Xem frame 4, 9 và 10. Nếu xác nhận lệch xe chạy, Rework mã SNS rồi đối chiếu timestamp và chạy lại để chênh về ≤6,0 px |
| 03 | Track 2, frame 6–9 | Hold | Bước nhảy yaw 180°, kích thước ổn định | Đối chiếu hướng đầu xe và cuboid trên cam03. Nếu xác nhận lật, Rework mã LBL và so yaw trước, trong, sau đoạn |
| 03 | Track 4 và 6, ranh frame 11–12 | Hold | Hai tốc độ 84,46 và 84,44 m/s. Tâm track 4 ở frame 12 gần tâm track 6 ở frame 11 và ngược lại | Theo hai xe qua biên bằng cam01. Nếu xác nhận nhầm ID, Rework mã LBL rồi đo lại tốc độ và kiểm lịch sử của hai track từ frame 12 |
| 04 | Track 5, frame 0–19 | Hold | Dài 9,50 m so với giới hạn trên 6,00 m | So thân xe và điểm LiDAR ở cam01. Nếu vượt thân xe, Rework mã LBL rồi kiểm lại chiều dài và độ ôm hộp |
| 04 | Track 90, frame 4–11 | Hold | 0 điểm LiDAR trên nền trong box ở 8 frame liên tiếp | So vùng chiếu trên cam05 và loại khả năng che khuất. Nếu xác nhận box ma, Rework mã LBL hoặc MDL theo nguồn gán rồi kiểm lại vùng đã sửa |
| 01, 03, 04 | Các đoạn và camera còn lại | Hold | Cờ tự động tập trung vào các camera/track bên trên | So mẫu tại các phần chưa kiểm của từng camera trước khi xét Release |
| 05 | cam01, frame 12–19 | Hold | Calibration 0,75° so với giới hạn 0,50° | So một xe đỗ và một xe chạy trước và sau frame 12. Nếu cả hai cùng lệch, xác nhận nguyên nhân SNS và yêu cầu hiệu chuẩn lại |
| 05 | Track 3 và 8, ranh frame 14–15 | Hold | Hai bước nhảy 95 và 91 m/s | Theo hai xe qua cùng ranh frame để phân biệt đổi ID với cuboid bị đặt nhầm |
| 05 | cam03 và cam05 | Hold | 0 cờ gắn riêng với hai camera | Kiểm mẫu hình chiếu từng camera và xác định phạm vi của hai track bị cờ tốc độ trước khi xét Release |

Mã nguyên nhân nêu trên là giả thuyết có điều kiện. [Phiếu QC 6](qc6.csv) để trống mã nguyên nhân trong lúc chờ xác nhận.
