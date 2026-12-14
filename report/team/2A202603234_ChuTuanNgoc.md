# Báo cáo cá nhân · Chu Tuấn Ngọc

## 1. Thông tin thành viên

- Chu Tuấn Ngọc · MSSV 2A202603234 · Nhóm Nước F Trái K · Lớp L2
- Bí danh P2. Phụ trách kiểm sequence 03, chạy bộ luật và xử lý hold-out.

## 2. Đóng góp và nhận xét

Tôi đối chiếu ngưỡng chung `moving_px = 6,0` với mẫu nền và đoạn bị cờ. Chênh lệch lớn nhất ở sequence 02 là 4,48 px. Trên cam05 của sequence 03, chênh lệch trung vị theo frame là 9,7 px trong đoạn cờ 0–9. Hai kết quả giúp giải thích vì sao nhóm chọn ngưỡng 6,0 px.

| Cờ | Mẫu đã xem | Điều quan sát được |
| --- | --- | --- |
| `moving_only` | Cam05, frame 4, 9 và 10 | Frame 4, viền cuboid xe chạy track 7 lệch trái và xe đỗ track 5 khớp. Frame 9 và 10, tôi không thấy độ lệch rõ bằng mắt. |
| `yaw_flip` | Track 2, frame 9→10 | Trong khung LiDAR, vạch đỏ chuyển từ một đầu sang đầu đối diện của cùng cuboid. Số liệu yaw lần lượt là 0° và −180°. |
| `implied_speed` | Cam01, track 4 và 6, frame 11→12 | Hai xe đỗ vẫn ở gần vị trí cũ trong khi `track_id` 4 và 6 đổi chỗ. Hai cờ ở khoảng 84 m/s cùng chỉ một lỗi đổi ID. |

Sau khi so thêm frame 9 và 10, tôi thu hẹp kết luận bằng mắt xuống frame 4. Kết quả ở frame này ủng hộ nghi vấn đồng bộ, còn ranh giới cuối đoạn 0–9 lấy từ số đo của bộ luật. Dấu hiệu tôi tin nhất là so xe đỗ với xe chạy trong cùng camera và cùng frame. Nếu cả hai cùng lệch sau một mốc, tôi kiểm calibration. Nếu xe đỗ khớp và xe chạy lệch, tôi kiểm timestamp và cách ghép frame.

## 3. Hold-out sequence 05

Codex hỗ trợ chạy bộ luật đúng một lần với ngưỡng khóa tại tag `lock-d27` (commit `6a0971f`). Bộ luật báo calibration **0,75°** trên cam01 ở frame 12–19, cùng hai cờ tốc độ **95 m/s** cho track 3 và **91 m/s** cho track 8 qua frame 14→15. Tôi xem cam01 ở frame 11 và 12. Từ frame 12, cả cuboid xe đỗ track 2 và xe chạy track 7 cùng lệch so với khối màu, phù hợp lỗi calibration. Qua frame 14 sang 15, hai xe vẫn ở gần vị trí cũ nhưng thuộc tính `track_id` 3 và 8 đổi chỗ. Tôi xác nhận cả ba cờ. Hai cờ tốc độ cùng chỉ một lỗi đổi ID.

## 4. Bằng chứng

Kết quả xem sequence 03 đã gửi ở tin #152 trong phòng `lab27`. [Cờ sequence 03](../../ket-qua/flags_03.csv) · [Báo cáo kiểm tra](../../ket-qua/check_report.md) · [Cờ hold-out](../../ket-qua/flags_holdout.csv)

## 5. Exit ticket

1. **Xe đỗ khớp ảnh, xe chạy lệch 10 px.** Tôi nghi lệch đồng bộ camera–LiDAR. Dùng mã `SNS` nếu lệch do đồng hồ hoặc timestamp của cảm biến, hoặc `PRC` nếu bước xử lý ghép nhầm frame.
2. **Vì sao khóa ngưỡng trước khi chạy sequence 05?** Để sequence 05 đánh giá được bộ luật trên dữ liệu giữ lại. Nếu dùng kết quả hold-out để chỉnh ngưỡng, phần đánh giá sẽ thiên lệch vì chính dữ liệu đó đã tham gia vào việc lựa chọn ngưỡng.
3. **Cờ tốc độ 80 m/s có thể do đâu?** ID có thể nhảy sang xe khác hoặc cuboid có thể bị đặt sai tâm trên cùng một xe. Tôi dùng một lượt mở ảnh tại frame sau cú nhảy, chọn camera thấy cả hai vị trí và đối chiếu với tâm hộp trong LiDAR trước cú nhảy. ID đi theo xe khác gợi ý đổi ID. Hộp lệch khỏi thân xe mà ID vẫn theo đúng xe gợi ý đặt sai cuboid.
