# Bảng đúng/sai của bộ kiểm tra · Day 27

> **Trạng thái:** cột *Đã xem / Đúng / Sai / Precision* còn chờ nhóm xem trên CVAT và ghi `audit_log.csv`. Các số px dưới đây tính bằng script (`scripts/fusion_checks_l2.py`, `scripts/fusion_stats.py`), không mở ảnh.

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | 01 | 1 | | | | | cam03 frame 8–19, trung vị 1,10° (≈ 19 px) |
| moving_only | 03 | 1 | | | | | cam05 frame 0–9, xe chạy − xe đỗ = 9,7 px |
| size_plausible | 04 | 1 | | | | | track 5 frame 0–19, l = 9,50 m (khoảng hợp lệ 3–6 m) |
| size_drift | 01, 03 | 2 | | | | | seq01 track 3 frame 10–19 dài thêm 25 %; seq03 track 2 yaw lật 180° frame 6–9 |
| implied_speed | 03 | 2 | | | | | seq03 track 4 và track 6 nhảy 84 m/s ở frame 11→12 (nghi đổi ID) |
| no_support | 04 | 1 | | | | | track 90 frame 4–11, 0 điểm LiDAR (mọi track khác ≥ 336 điểm/frame) |

Tổng 8 cờ trên 4 sequence. Mỗi luật có ít hơn 3 cờ nên phải xem **tất cả** 8 cờ.

## Sequence sạch và ngưỡng

`sequence_02` không có cờ nào. Nhóm kiểm xem ngưỡng có quá lỏng không bằng cách đo khoảng cách từ seq02 tới từng ngưỡng:

| Đại lượng (seq02) | Giá trị lớn nhất | Ngưỡng | Kết luận |
| --- | ---: | ---: | --- |
| Độ lệch trung vị theo camera | 4,1 px (≈ 0,23°) | 0,5° ≈ 9 px | còn cách gần 2 lần |
| Xe chạy − xe đỗ theo frame | 4,5 px, chỉ 1 frame | 6 px trong 3 frame | không đủ dài |
| `size_cv` | 0 | 0,05 | không có trôi |
| `max_yaw_jump_deg` | 0° | 120° | không lật |

Kết luận: seq02 sạch thật chứ không phải ngưỡng lỏng. Hạ `moving_px` xuống 4,5 thì seq02 cũng không ra cờ vì cần 3 frame liên tiếp, nhưng sẽ sát đuôi nhiễu của các camera sạch (4,5 px), nên giữ 6,0.

Điều chỉnh duy nhất so với mặc định: `moving_speed_ms` 1,0 → 2,0. Lý do: 24 track xe đỗ (không tính box ma seq04 t90) có tốc độ 0,36–0,75 m/s, 16 track xe chạy 6,77–13,36 m/s. Ở 1,0 thì xe đỗ chỉ cách ngưỡng 0,25 m/s; ở 2,0 hai nhóm cách ngưỡng xa nhau mà phân loại không đổi (flags_01..04 giống hệt khi chạy với 1,0).

## Phân biệt đồng bộ và calibration

Độ lệch trung vị (px) giữa tâm cuboid chiếu lên ảnh và detection 2D, chia theo xe đỗ (`speed ≤ 2 m/s`) và xe chạy:

| Trường hợp | Đoạn frame | Xe đỗ (track) | Xe chạy (track) | Hệ số chặn a | Hệ số dốc b | Kết luận |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| seq01 cam03 trước lỗi | 0–7 | 1,4 px (2, 4, 5, 6) | 2,9 px (7, 8, 9, 10) | 1,9 px | +0,09 px/(m/s) | sạch |
| **seq01 cam03** | **8–19** | **18,7 px** | **20,5 px** | **20,7 px** | **−0,10** | **calibration**: xe đỗ lệch như xe chạy, không phụ thuộc tốc độ |
| **seq03 cam05** | **0–9** | **1,9 px** (1, 3, 4, 5, 6) | **12,5 px** (7, 8, 9, 10) | **0,5 px** | **+2,17** | **đồng bộ**: xe đỗ khớp, xe chạy lệch theo tốc độ |
| seq03 cam05 sau đó | 10–19 | 2,1 px | 5,0 px | 2,1 px | +1,74 | dưới ngưỡng 6 px nhưng dốc vẫn ≠ 0, cần xem thêm |

- Seq01 cam03 là bước nhảy: trung vị theo frame 3,0 px ở frame 7 rồi 20,3 px ở frame 8 và giữ ~19–20 px tới frame 19. 19 px ≈ 1000·tan(1,1°). CUSUM (tham chiếu = trung vị 3 frame đầu, độ chùng 2 px, ngưỡng báo 27 px) bắt đầu tại frame 8, báo ở frame 9.
- Seq03 cam05: xe chạy lệch 15 px ở frame 0–4, giảm còn 9–10 px ở frame 5–9 và 6–7 px ở frame 10–11; xe đỗ ở 1,5–3,5 px suốt đoạn. CUSUM không báo vì trung vị tất cả xe bị xe đỗ kéo xuống, đúng như chữ ký đồng bộ.
- 0,5° ≈ 9 px tại tâm ảnh (fx = 1000 px).

### Bảng nhánh B · trung vị cả sequence theo camera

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

Tạo lại: `python scripts/fusion_stats.py --seq data/sequence_01 data/sequence_02 data/sequence_03 data/sequence_04 --thresholds ket-qua/thresholds.yaml`. n là số cặp (frame, track) khớp được detection.

Chỉ 2 trên 12 camera lệch khỏi mức nền (a ≤ 4,1 px, |b| ≤ 0,13): seq01 cam03 có a lớn (calibration), seq03 cam05 có b lớn (đồng bộ).

Nhánh C: recall = … / … (mẫu số = số lỗi nhóm xác nhận bằng mắt trên CVAT; điền sau khi xem đủ 8 cờ).

## Dùng AI

Ngưỡng, bảng số và script `fusion_stats.py` do AI (Claude) đề xuất từ số liệu và mã nguồn, không đưa ảnh vào. Nhóm kiểm lại bằng cách: …
