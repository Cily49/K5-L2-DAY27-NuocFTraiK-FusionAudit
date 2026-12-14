# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- Tên nhóm: Nước F Trái K · L2
- Nhánh thực hiện: C
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md)

## 2. Tóm tắt ngưỡng và kết quả kiểm định

Nhóm đo 41 track trên bốn sequence. Ngưỡng đề xuất giữ tiêu chí calibration ở 0,5°, đặt chênh xe chạy–xe đỗ ở 6,0 px và tốc độ nhảy ID ở 50 m/s. Sáu luật báo 8 cờ, theo thứ tự sequence 01–04 là 2, 0, 4 và 2. Mức nền của sequence 02 và lý do từng ngưỡng nằm trong [bảng kiểm tra](../../ket-qua/check_report.md) và [ngưỡng đề xuất](../../ket-qua/thresholds.yaml).

Ở 01/cam03, frame 8–19, xe đỗ và xe chạy cùng lệch (18,71 và 20,53 px), phù hợp nghi vấn calibration. Ở 03/cam05, frame 0–9, xe đỗ lệch 1,93 px còn xe chạy lệch 12,48 px, phù hợp nghi vấn đồng bộ. CUSUM báo ở frame 9 của 01/cam03 sau khi tích lũy từ frame 8. Hồi quy trên 03/cam05 cho dốc +1,98 px/(m/s). Các giá trị lấy từ detection 2D mô phỏng. Nhóm cần đối chiếu trên CVAT để xác nhận và tính recall.

Bốn task CVAT đã nạp tại localhost. [Nhật ký](../../ket-qua/audit_log.csv) chưa có lượt xem được ghi (0/30). Nhóm có danh sách 16 mẫu để kiểm toàn bộ cờ và mẫu nền.

## 3. Kết quả sequence kiểm tra (sequence 05)

Chờ xác nhận T3 và tag `lock-d27`, sau đó mới nhận gói hold-out của coach và chạy sequence 05 đúng một lần.

## 4. Quyết định bàn giao và điều kiện

Tạm Hold 15 tổ hợp camera × sequence. Ưu tiên cam03 của sequence 01 từ frame 8, cam05 của sequence 03 trong frame 0–9 và các track nêu trong [quyết định bàn giao](../../ket-qua/decision.md). [Phiếu QC 6](../../ket-qua/qc6.csv) ghi điều kiện mở Hold cho từng camera.

## 5. Tổng hợp đóng góp và phần nâng cao (nếu có)

Mỗi thành viên bổ sung phần việc thực tế và Exit ticket trong báo cáo cá nhân sau lượt kiểm. Các số đo được tổng hợp với hỗ trợ của AI trên JSON số liệu và mã nguồn. Nhóm sẽ kiểm lại trên CVAT local bằng danh sách mẫu và chỉ ghi kết quả quan sát vào nhật ký.
