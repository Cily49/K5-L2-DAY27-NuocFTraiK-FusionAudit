# Báo cáo cá nhân — Ninh Hải Nam (2A202603276)

## 1. Thông tin

- Họ tên: Ninh Hải Nam
- MSSV: 2A202603276
- Bí danh: P3
- Vai trò: trưởng nhật ký kiểm tra và điều phối báo cáo, 5 slide trình bày; phụ trách CVAT `sequence_04`.
- Email: chưa được cung cấp trong `TEAM.md`.

## 2. Công việc và bằng chứng

Tôi giữ [audit_log.csv](../../ket-qua/audit_log.csv) theo quỹ 30 lượt của nhóm. Sau khi ghép kết quả P1/P4, nhật ký có 13 dòng lượt/track trên 12 ảnh mới: seq01 có 4, seq02 có 3, seq03 có 4 track-lượt trên 3 ảnh, seq04 có 2. Track 90 chiếu lên vùng phần lớn không có xe riêng và không có điểm trên mặt đường, phù hợp box ma; track 5 có 579 điểm LiDAR trải dài 9,52 m, xác nhận kích thước cuboid lớn là có hỗ trợ nhưng nhãn Car vượt dải xe con. Cùng P1/P4, nhóm đã kiểm đủ 8 cờ và checked/correct=yes.

Tôi tổng hợp [báo cáo nhóm](group_report.md) từ `thresholds.yaml`, `flags_01..04.csv` và `check_report.md`. Sau khi nhận `day27_practice.zip`, tôi chạy lại `fusion_checks_l2.py` cho cả 4 sequence; kết quả khớp từng dòng với 4 tệp cờ. Tôi tạo task CVAT seq04 gồm 20 frame, 3 camera và 11 cuboid. Hai cờ seq04 được đối chiếu: track 5 dài **9,50 m** (ngoài dải Car 3–6 m) nhưng LiDAR hỗ trợ chiều dài **9,52 m**; track 90 không có điểm trên mặt đường trong 8 frame, dù frame 4 có 39 điểm nền. Tôi ghi findings vào nhật ký và đánh dấu hai cờ đúng.

Ngưỡng tôi dùng để điều phối là `no_support_frames: 3`: track 90 thiếu điểm trên mặt đường trong 8 frame, vượt điều kiện tối thiểu 3 frame. Ngưỡng do P1 chốt. Sau khi kiểm PCD, tôi đổi giả thuyết về track 5: điểm LiDAR trải suốt 9,52 m trong box dài 9,50 m, nên vấn đề có thể là nhãn lớp Car cho đối tượng dài, thay vì cuboid bị kéo dài.

Dấu hiệu phân biệt tôi tin nhất là so cùng camera giữa xe đỗ và xe chạy: seq01 cam03 lệch tương tự ở hai nhóm (**18,7/20,5 px**), phù hợp calibration; seq03 cam05 xe đỗ **1,9 px** nhưng xe chạy **12,5 px**, phù hợp lệch đồng bộ. P1 xác nhận trên CVAT bước lệch cam03; P3 rà lại chữ ký đồng bộ trên seq03.

## 3. Exit ticket

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?** Ở đồng bộ thời gian giữa LiDAR và camera; xe di chuyển mới tạo sai lệch đáng kể. Mã nguyên nhân có thể là `PRC` nếu lệch do xử lý timestamp, hoặc `SNS` nếu do đồng hồ/cảm biến. Cần kiểm chuỗi frame và timestamp trước khi chốt mã.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?** Để seq05 là phép kiểm độc lập. Nếu sửa ngưỡng sau khi nhìn cờ seq05, kết quả hold-out sẽ bị chọn theo chính bộ kiểm tra và không còn đo được khả năng áp dụng của ngưỡng đã chọn từ seq01–04.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.** Có thể track bị đổi ID giữa hai xe, hoặc cuboid bị đặt sai vị trí ở một frame. Tôi sẽ mở ảnh của frame tại cú nhảy (ví dụ seq03 frame 12, track 4, chọn camera nhìn rõ xe), đối chiếu hình dáng/vị trí với frame 11 và điểm LiDAR: đổi sang xe khác gợi ý lỗi ID; vẫn cùng xe nhưng box lệch gợi ý lỗi gán nhãn vị trí. Lượt mở này chỉ được ghi vào `audit_log.csv` khi thực sự thực hiện trên CVAT.
