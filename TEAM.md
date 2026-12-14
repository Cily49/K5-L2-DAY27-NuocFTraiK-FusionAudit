# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): Nước F Trái K (`NUOCFTRAIK`)
- Lớp / Level: L2
- Nhánh thực hiện: A
- Repo nhóm: `K5-L2-DAY27-NuocFTraiK-FusionAudit`

## Thành viên

Danh sách theo Day 26 và bí danh theo Day 25. Email và phân công Day 27 chờ nhóm xác nhận. Dùng bí danh khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Lê Tiến Bình | 2A202603346 | Chờ xác nhận | P1 | Trưởng nhật ký và điều phối, giữ quỹ 30 lượt và tổng hợp slide |
|   2 | Chu Tuấn Ngọc | 2A202603234 | Chờ xác nhận | P2 | Chạy `labkit` và `fusion_checks_l2.py`, quản lý tệp kết quả |
|   3 | Trần Thu Huyền | 2A202603274 | Chờ xác nhận | P3 | Trưởng guideline, chốt ngưỡng và lý do từ phân bố |
|   4 | Ninh Hải Nam | 2A202603276 | Chờ xác nhận | P4 | Trưởng QC, soát bằng chứng và điều kiện bàn giao |

Chia sequence 01–04 cho các máy: một sequence chỉ nằm trên một máy CVAT; ai mở ảnh của sequence nào thì sang máy đó. Trưởng nhật ký là người duy nhất ghi `audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ chọn để đối chiếu là track `4`, tốc độ trung vị 0,36 m/s.
- Xe chạy chọn để đối chiếu là track `7`, tốc độ trung vị 13,05 m/s.
- Độ lệch tâm chiếu so với detection 2D theo thứ tự track `4` / `7` là 1,57 / 0,78 px ở `cam01`, 1,27 / 2,95 px ở `cam03` và 2,94 / 2,27 px ở `cam05`. Chờ nhóm đối chiếu ảnh, điểm LiDAR và cuboid trên CVAT để kết luận T1.

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

Ví dụ: `report/team/2A20260001_NguyenVanAn.md`.
