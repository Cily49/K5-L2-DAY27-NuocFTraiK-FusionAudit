# Báo cáo cá nhân — TranThuHuyen-2A202603274


## 1. Thông tin thành viên

- Họ tên: Trần Thu Huyền
- MSSV: 2A202603274
- Email: không công khai trong repo (liên hệ qua nhóm)
- Bí danh & vai trò trong nhóm: P4, trưởng QC (`qc6.csv`, `decision.md`, kiểm mỗi nhận định có một con số). Máy CVAT `sequence_02`.

## 2. Phần việc phụ trách và đóng góp cụ thể

- **Ngưỡng đã đề xuất và con số làm căn cứ:** Huyền không đề xuất ngưỡng. Ngưỡng do P1 chốt (`thresholds.yaml`).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): Sequence 02 không có cờ nào (`flags_02.csv` trống), nên nhóm kiểm mẫu nền thay cho cờ. Mẫu được chọn ở frame 1, track 7 (xe chạy) cùng một xe đỗ, trên cả ba camera cam01, cam03, cam05. Frame 1 cam03 là chỗ seq02 gần ngưỡng nhất: chênh xe chạy – xe đỗ 4,48 px so với ngưỡng `moving_px` 6,0 px. Kết quả: hộp chiếu khớp xe trên cả ba camera, không thấy dời. Điều này xác nhận seq02 sạch và là căn cứ đề xuất Release từng camera trong `decision.md`.
- **Một lần đổi ý khi thấy số liệu mới:** Lúc đầu mở seq02 thấy hai hộp chồng nhau, nghĩ là lỗi. Xem số liệu thì seq02 không có cờ nào, độ lệch chỉ 4,48 px, dưới ngưỡng 6 px. Ẩn các xe khác để xem riêng thì thấy chỉ là hai xe đứng sát nhau.
- **Dấu hiệu tin nhất để phân biệt calibration và đồng bộ:** nhìn xe đỗ và xe chạy trên cùng một camera, cùng một frame:
   - **Cả hai lệch cùng hướng, cùng cỡ** là lỗi calibration, như seq01 cam03 (18,7 so với 20,5 px).
   - **Chỉ xe chạy lệch, xe đỗ vẫn khớp** là lỗi đồng bộ thời gian, như seq03 cam05 (xe đỗ 1,9 px, xe chạy 12,5 px).

## 3. Bằng chứng

- Các tệp trong `ket-qua/`:
  - `audit_log.csv`: 3 dòng seq02 frame 1 (cam01/03/05).
  - `qc6.csv` và `decision.md`: thuộc vai P4. Bản hiện tại do Ngọc (P2) soạn trong lúc chờ xác nhận T3.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nằm ở đồng bộ thời gian giữa camera và LiDAR.
     - Calibration sai thì xe đỗ cũng lệch. Ở đây chỉ xe chạy lệch, vì ảnh chụp lệch thời điểm nên xe đã đi thêm một đoạn.
     - Mã nguyên nhân là SNS (cảm biến/đồng bộ), không phải LBL.
     - Kiểm thêm: độ lệch có tỉ lệ với tốc độ xe và nằm theo hướng xe đi không.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để seq05 là phép thử thật trên dữ liệu chưa thấy.
     - Nếu xem seq05 rồi mới chỉnh ngưỡng, ngưỡng sẽ bị "may đo" cho đúng đáp án. Precision đẹp nhưng không nói được ngưỡng có dùng được cho lô sau hay không.
     - Tag `lock-d27` chứng minh ngưỡng được chốt trước.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Có hai nguyên nhân có thể:
     - (a) **Nhầm ID**: hai track đổi chỗ cho nhau ở ranh hai frame, nên tâm "nhảy" sang xe khác.
     - (b) **Cuboid nhảy sai vị trí** ở một frame (lỗi gán), trong khi ID vẫn đúng.
   - Cách phân biệt: mở frame ngay sau bước nhảy, ví dụ seq03 frame 12 cam01. Nếu hộp của track 4 đang ôm chiếc xe trước đó là track 6, và ngược lại, thì là nhầm ID. Nếu hộp nằm ở chỗ không có xe nào thì là cuboid nhảy sai.
