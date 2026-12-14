# Báo cáo cá nhân — LeTienBinh-2A202603346

## 1. Thông tin thành viên

- Họ tên: Lê Tiến Bình
- MSSV: 2A202603346
- Email: không công khai trong repo (liên hệ qua nhóm)
- Bí danh & vai trò trong nhóm: P1, trưởng guideline (chốt `thresholds.yaml`, ghi lý do từ phân bố). Máy CVAT `sequence_01`. 

**Ghi chú minh bạch về AI:** Bình dùng trợ lý AI (agent) cho phần số liệu và mã nguồn:

- chạy `labkit`/`fusion_stats.py`;
- đề xuất giá trị ngưỡng kèm lý do;
- lập danh sách lượt xem;
- ghi các tệp `ket-qua/` theo lời Bình báo.

## 2. Phần việc phụ trách và đóng góp cụ thể

- **Ngưỡng đã đề xuất và con số làm căn cứ:**
  - `size_cv = 0.05`: 37/41 track có CV bằng 0. Track 3 của seq01 có CV 0,111, chiều dài tăng 4,35 → 5,44 m (+25%). Ngưỡng 2×0,05 = 10% tách drift thật khỏi dao động nhỏ 4,4% của seq03 t4/t6.
  - `moving_speed_ms = 2.0`: 24 track xe đỗ có tốc độ 0,36–0,75 m/s, còn xe chạy từ 6,77 m/s trở lên.
  - `calib_min_frames = 3`: seq01 cam03 lệch khoảng 19 px (1,10°) liên tục 12 frame, từ frame 8 đến 19.
- **Một cờ đã xem trên CVAT:** seq01, cam03, track 4 (xe đỗ), cờ `calib_step`.
  - Ở frame 7, hộp chiếu khớp xe. Ở frame 8, hộp lệch sang phải so với xe.
  - Lệch bắt đầu đúng ở frame mà số liệu báo (trung vị 18,71 px với xe đỗ, 20,53 px với xe chạy), và cả xe đỗ lẫn xe chạy cùng lệch. Kết luận: cờ **đúng**, lỗi nằm ở calibration của camera chứ không ở nhãn.
  - Cờ `size_drift` của track 3 (cam01) cũng **đúng**: ở frame 15 hộp dài thừa so với thân xe, ở frame 2 thì vừa.
- **Một lần đổi ý khi thấy số liệu mới:**
  - Lần đầu mở seq02 frame 1, Bình thấy hai hộp chồng lên nhau và nghĩ là lỗi.
  - Sau đó so với số liệu: seq02 không có cờ nào, chênh xe chạy – xe đỗ lớn nhất chỉ 4,48 px, dưới ngưỡng 6 px. Bình ẩn các track khác để xem riêng từng xe và thấy chỗ chồng là do hai xe đứng sát nhau theo phối cảnh, mỗi hộp vẫn ôm đúng xe của nó.
  - Kết luận đổi thành: mẫu nền khớp.
- **Dấu hiệu tin nhất để phân biệt calibration và đồng bộ:** so xe đỗ với xe chạy trên cùng camera, cùng frame.
  - **Cả hai lệch cùng hướng, cùng cỡ** là lỗi calibration, như seq01 cam03 (18,7 so với 20,5 px).
  - **Chỉ xe chạy lệch, xe đỗ vẫn khớp** là lỗi đồng bộ thời gian, như seq03 cam05 (xe đỗ 1,9 px, xe chạy 12,5 px).

## 3. Bằng chứng

- `ket-qua/thresholds.yaml`: các dòng `# lý do:` của 7 ngưỡng (commit `d02f7dd`).
- `ket-qua/audit_log.csv`: 4 dòng seq01 (frame 7/8 cam03 t4, frame 2/15 cam01 t3) và 3 dòng seq02 frame 1 (cam01/03/05).
- `ket-qua/flags_01.csv`: `checked=yes`, `correct=yes` cho `calib_step` và `size_drift`.
- `ket-qua/check_report.md`: precision `calib_step` 1/1 và `size_drift` (seq01) 1/1.
- Commit `8c47adc` (seq01) và `3bff63f` (seq02).
- Task CVAT local: 56 (seq01) và 57 (seq02), tạo trên CVAT 2.85.0.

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
