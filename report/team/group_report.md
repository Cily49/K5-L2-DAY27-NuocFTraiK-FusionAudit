# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- Tên nhóm: Nước F Trái K · L2
- Nhánh thực hiện: C
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md)

## 2. Tóm tắt ngưỡng và kết quả kiểm định

Nhóm đo 41 track trên bốn sequence. Ngưỡng đề xuất giữ tiêu chí calibration ở 0,5°, đặt chênh xe chạy–xe đỗ ở 6,0 px và tốc độ nhảy ID ở 50 m/s. Sáu luật báo 8 cờ, theo thứ tự sequence 01–04 là 2, 0, 4 và 2. Mức nền của sequence 02 và lý do từng ngưỡng nằm trong [bảng kiểm tra](../../ket-qua/check_report.md) và [ngưỡng đề xuất](../../ket-qua/thresholds.yaml).

Ở 01/cam03, frame 8–19, xe đỗ và xe chạy cùng lệch (18,71 và 20,53 px), phù hợp nghi vấn calibration. Ở 03/cam05, frame 0–9, xe đỗ lệch 1,93 px còn xe chạy lệch 12,48 px, phù hợp nghi vấn đồng bộ. CUSUM báo ở frame 9 của 01/cam03 sau khi tích lũy từ frame 8. Hồi quy trên 03/cam05 cho dốc +1,98 px/(m/s). Các giá trị lấy từ detection 2D mô phỏng. Nhóm cần đối chiếu trên CVAT để xác nhận và tính recall.

Bốn task CVAT đã nạp tại localhost. [Nhật ký](../../ket-qua/audit_log.csv) hiện có 13 dòng lượt/track trên 12 ảnh mới (seq01: 4, seq02: 3, seq03: 4 track-lượt trên 3 ảnh, seq04: 2). P1 đã xác nhận hai cờ seq01; P4 kiểm mẫu nền seq02 trên ba camera; P3 rà sáu cờ seq03/04. Precision cờ đã kiểm là 8/8. Recall chưa tính do chưa có danh sách lỗi chuẩn độc lập.

## 3. Kết quả sequence kiểm tra (sequence 05)

Sequence 05 chạy đúng một lần với ngưỡng và mã tại tag `lock-d27` (`6a0971f`). [Bảng hold-out](../../ket-qua/flags_holdout.csv) ghi 3 cờ tự động. Cam01 có cờ calibration 0,75° ở frame 12–19. Track 3 và 8 nhảy lần lượt 95 và 91 m/s khi chuyển từ frame 14 sang 15. P2 xác nhận cả ba cờ trên CVAT. Ở cam01 frame 12, xe đỗ track 2 và xe chạy track 7 cùng lệch. Qua frame 14→15, hai xe vẫn ở gần vị trí cũ và ID 3, 8 đổi chỗ, nên hai cờ tốc độ cùng chỉ một lỗi đổi ID.

## 4. Quyết định bàn giao và điều kiện

Tạm Hold 15 tổ hợp camera × sequence. Ưu tiên cam03 của sequence 01 từ frame 8, cam05 của sequence 03 trong frame 0–9 và các track nêu trong [quyết định bàn giao](../../ket-qua/decision.md). [Phiếu QC 6](../../ket-qua/qc6.csv) ghi điều kiện mở Hold cho từng camera.

## 5. Tổng hợp đóng góp và phần nâng cao (nếu có)

P3 Nam giữ nhật ký, phối hợp đối chiếu cờ, cập nhật báo cáo nhóm và chuẩn bị slide. P2 Ngọc gửi quan sát seq03 vào phòng `lab27` ở tin #152 và phụ trách lần chạy hold-out. Báo cáo cá nhân và Exit ticket của bốn thành viên nằm cùng thư mục. Nhóm dùng AI để tổng hợp JSON số liệu và kiểm mã nguồn, sau đó đối chiếu kết quả trên CVAT.
