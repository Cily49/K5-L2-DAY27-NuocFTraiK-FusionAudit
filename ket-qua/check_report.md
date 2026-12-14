# Kiểm tra cờ trên sequence 01–04

## Kết quả tự động và xác nhận CVAT

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| calib_step | 01 | 1 | 1 | 1 | 0 | 1/1 |
| moving_only | 03 | 1 | 1 | 1 | 0 | 1/1 |
| size_plausible | 04 | 1 | 1 | 1 | 0 | 1/1 |
| size_drift | 01, 03 | 2 | 2 | 2 | 0 | 2/2 |
| implied_speed | 03 | 2 | 2 | 2 | 0 | 2/2 |
| no_support | 04 | 1 | 1 | 1 | 0 | 1/1 |
| **Tổng** | **01–04** | **8** | **8** | **8** | **0** | **8/8** |

Bản mặc định và bản ngưỡng của nhóm đều cho 8 cờ giống nhau. Sequence 02 báo 0 cờ. Chênh xe chạy trừ xe đỗ lớn nhất theo frame là 4,48 px ở cam03 frame 1. Mức 6,0 px nằm trên giá trị này và dưới chênh tối thiểu 6,28 px của 03/cam05 đoạn 0–9. Nhóm tăng `moving_speed_ms` từ 1,0 lên 2,0 m/s vì 24 track xe đỗ ở 0,36–0,75 m/s, 1 track ở 0 m/s và 16 track xe chạy bắt đầu ở 6,77 m/s. Phân nhóm và 8 cờ giữ nguyên. Sequence 02 cần kiểm một mẫu nền trên từng camera trước khi đề xuất Release.

## Calibration và đồng bộ thời gian

Đo khoảng cách tâm hình chiếu cuboid tới tâm detection 2D gần nhất. Bảng dùng trung vị của các cặp ghép trong đoạn, phân loại xe theo tốc độ trung vị của track với ngưỡng 2,0 m/s. Số trong ngoặc là số cặp ghép.

| Sequence / camera | Frame | Xe đỗ (px) | Xe chạy (px) | Nhận định từ số liệu |
| --- | --- | ---: | ---: | --- |
| 01 / cam03 | 0–7 | 1,37 (32) | 2,89 (32) | Nền trước bước nhảy |
| 01 / cam03 | 8–19 | 18,71 (48) | 20,53 (37) | Hai nhóm cùng lệch từ frame 8. Nghi calibration, mã SNS nếu được xác nhận |
| 03 / cam05 | 0–9 | 1,93 (50) | 12,48 (35) | Xe chạy lệch nhiều hơn. Nghi đồng bộ, mã SNS nếu được xác nhận |
| 03 / cam05 | 10–19 | 2,13 (50) | 4,98 (26) | Chênh giảm, cần xem vùng tiếp giáp |
| 02 / cam01 | 0–19 | 1,70 (100) | 2,31 (70) | Mẫu nền |
| 02 / cam03 | 0–19 | 1,60 (60) | 3,06 (71) | Mẫu nền |
| 02 / cam05 | 0–19 | 2,07 (80) | 2,50 (60) | Mẫu nền |

Cờ calibration đạt trung vị 1,10° quy đổi từ residual theo frame. Cờ đồng bộ đạt chênh trung vị theo frame 9,7 px, dùng trung vị của các chênh theo frame. Khi soi, kiểm tra cả xe đỗ lẫn xe chạy trên cùng ảnh và ưu tiên xe ở xa mép ảnh để giảm nhầm ghép.

## Nhánh C · CUSUM và hồi quy theo tốc độ

| seq | cam | xe đỗ px (n) | xe chạy px (n) | chạy − đỗ | CUSUM bắt đầu / báo | a (px) | b (px per m/s) |
| --- | --- | ---: | ---: | ---: | --- | ---: | ---: |
| 01 | cam01 | 2.4 (120) | 2.0 (69) | -0.4 | — | 2.8 | -0.00 |
| 01 | cam03 | 15.8 (80) | 13.3 (69) | -2.6 | 8 / 9 | 13.2 | -0.13 |
| 01 | cam05 | 2.4 (100) | 2.2 (60) | -0.3 | — | 2.7 | +0.00 |
| 02 | cam01 | 1.7 (100) | 2.3 (70) | +0.6 | — | 2.1 | +0.06 |
| 02 | cam03 | 1.6 (60) | 3.1 (71) | +1.5 | — | 2.1 | +0.11 |
| 02 | cam05 | 2.1 (80) | 2.5 (60) | +0.4 | — | 2.5 | +0.03 |
| 03 | cam01 | 2.2 (120) | 1.7 (69) | -0.5 | — | 2.8 | -0.04 |
| 03 | cam03 | 2.1 (80) | 2.2 (69) | +0.2 | — | 2.2 | +0.04 |
| 03 | cam05 | 2.1 (100) | 9.6 (61) | +7.5 | — | 1.3 | +1.98 |
| 04 | cam01 | 2.6 (120) | 2.1 (76) | -0.5 | — | 4.1 | -0.08 |
| 04 | cam03 | 1.8 (60) | 2.9 (76) | +1.1 | — | 2.3 | +0.09 |
| 04 | cam05 | 3.1 (80) | 2.3 (63) | -0.8 | — | 4.0 | -0.12 |

Tạo lại: `python scripts/fusion_stats.py --seq ../day27_practice/sequence_01 ../day27_practice/sequence_02 ../day27_practice/sequence_03 ../day27_practice/sequence_04 --thresholds ket-qua/thresholds.yaml`. n là số cặp (frame, track) khớp được detection.

CUSUM trên 01/cam03 bắt đầu tích lũy tại frame 8 và báo ở frame 9. Hồi quy toàn đoạn cho hệ số chặn 13,2 px với dốc −0,13 px/(m/s). Với 03/cam05, hệ số chặn là 1,3 px và hệ số dốc +1,98 px/(m/s). Hai tín hiệu cùng hỗ trợ cách phân biệt ở bảng trên. Recall chờ số lỗi nhóm xác nhận, hiện chưa có mẫu số.

## Kiểm tra đã ghi nhận

P1 đã xác nhận trên CVAT hai cờ seq01: calib_step cam03 (frame 7 và 8, track 4) và size_drift track 3 (frame 2 và 15). P4 đã mở mẫu nền seq02 frame 1 trên ba camera; 0 cờ và hình chiếu khớp.

P3 kiểm tra các cờ còn lại trên ảnh, cuboid và LiDAR: seq03 moving_only cam05, yaw_flip track 2, implied_speed track 4 và 6; seq04 size_plausible track 5 và no_support track 90. Cả 6 cờ phù hợp finding của luật. Nhật ký có 13 dòng lượt/track, trong đó 12 ảnh mới; frame 12 cam01 seq03 dùng chung để kiểm hai track đổi ID. Precision các cờ là 8/8; recall chưa tính vì chưa có nhãn lỗi chuẩn độc lập.

## 16 lượt đề xuất trên CVAT

Người xem ghi mỗi bộ sequence, frame, camera thực mở vào [nhật ký](audit_log.csv), kèm bí danh và điều quan sát được. Danh sách dưới đây bao phủ 8 cờ, mốc trước hoặc sau và mẫu nền. T1 ở sequence 01 frame 0 là lượt làm quen riêng. Hiện đã ghi 7/30 lượt.

| Sequence | Frame | Camera | Track ghi log | Kiểm gì |
| --- | ---: | --- | ---: | --- |
| [01](http://localhost:8080/tasks/12) | 7 | cam03 | 4 | Nền trước bước nhảy. So xe đỗ track 4 với xe chạy track 7 |
| 01 | 8 | cam03 | 4 | Mốc bắt đầu. So xe đỗ track 4 (18,97 px) với xe chạy track 7 (23,64 px) |
| 01 | 19 | cam03 | 7 | Cuối đoạn. Xem hai nhóm còn lệch cùng hướng hay không |
| 01 | 6 | cam01 | 3 | Cuboid dài 4,35 m trước lỗi, xem mũi và đuôi |
| 01 | 12 | cam01 | 3 | Cuboid dài 5,44 m trong đoạn nghi size drift 10–19 |
| [02](http://localhost:8080/tasks/13) | 1 | cam01 | 7 | Mẫu nền xe chạy, đối chiếu với xe đỗ |
| 02 | 1 | cam03 | 7 | Frame có chênh xe chạy–xe đỗ 4,48 px, gần ngưỡng nhất của seq 02 |
| 02 | 1 | cam05 | 7 | Mẫu nền cùng frame trên camera còn lại |
| [03](http://localhost:8080/tasks/14) | 4 | cam05 | 7 | Xe chạy track 7 (11,11 px) so với xe đỗ track 4 (2,30 px) |
| 03 | 9 | cam05 | 7 | Kiểm độ lệch còn tồn tại ở cuối đoạn cờ |
| 03 | 10 | cam05 | 7 | Qua ranh giới. Đối chiếu xe đỗ và xe chạy khi chênh nhóm xuống 4,08 px |
| 03 | 7 | cam03 | 2 | So dấu hướng đầu xe và hình chiếu trong đoạn nghi lật yaw 6–9 |
| 03 | 11 | cam01 | 4 | Ghi vị trí cả track 4 và 6 trước bước nhảy ID |
| 03 | 12 | cam01 | 6 | Kiểm hai ID có đổi chỗ hay chỉ một cuboid nhảy. Hai cờ khoảng 84 m/s |
| [04](http://localhost:8080/tasks/15) | 8 | cam01 | 5 | Đối chiếu cuboid dài 9,50 m với thân xe và điểm LiDAR |
| 04 | 8 | cam05 | 90 | Kiểm vùng box có xe thật không. Số điểm phía trên nền trong box bằng 0 |

## Kiểm lại số liệu

Claude và Codex hỗ trợ xử lý số liệu và mã nguồn. Nhóm sẽ xem các mẫu trên CVAT local, ghi tìm thấy bằng chữ và so lại với số đo trước khi chốt từng cờ.
