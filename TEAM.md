# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): NuocFTraiK (NUOCFTRAIK)
- Lớp / Level: L2
- Nhánh thực hiện: C
- Repo nhóm: `K5-L2-DAY27-NuocFTraiK-FusionAudit`
- Phòng điều phối Tailscale: `lab27`

## Thành viên

Dùng cột `Bí danh` (`P1` … `P4`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Lê Tiến Bình | 2A202603346 | — | P1 | Trưởng guideline (chốt ngưỡng `thresholds.yaml`, ghi lý do từ phân bố); máy CVAT `sequence_01` |
|   2 | Chu Tuấn Ngọc | 2A202603234 | — | P2 | Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, `fusion_stats.py`, giữ tên tệp, chạy `sequence_05`); máy CVAT `sequence_03` |
|   3 | Ninh Hải Nam | 2A202603276 | — | P3 | Trưởng nhật ký (`audit_log.csv`, giữ quỹ 30 lượt) kiêm Điều phối (giữ giờ, 5 slide `present.pdf`); máy CVAT `sequence_04` |
|   4 | Trần Thu Huyền | 2A202603274 | — | P4 | Trưởng QC (`qc6.csv`, `decision.md`, kiểm mỗi nhận định có một con số); máy CVAT `sequence_02` |

Chia sequence: seq01 → P1, seq02 → P4, seq03 → P2, seq04 → P3; sequence 05 mở trên máy P2. Ai cần xem ảnh của sequence nào thì sang máy đó. Chỉ P3 ghi `audit_log.csv`.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: 1, 2, 3, 4, 5, 6 (tốc độ 0,36–0,58 m/s theo `track_health_01.csv`)
- Xe chạy track: 7, 8, 9, 10 (tốc độ 6,77–13,36 m/s)
- Chọn track `4` (0,36 m/s) và `7` (13,05 m/s) để đối chiếu. Residual 2D ở frame 0 của hai track lần lượt là 1,57 / 0,78 px trên cam01, 1,27 / 2,95 px trên cam03 và 2,94 / 2,27 px trên cam05. Nhóm sẽ so đủ ảnh camera, điểm LiDAR và cuboid trong job `D27-NUOCFTRAIK-seq01` trước khi kết luận T1.
