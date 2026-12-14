# Xưởng tính năng CVAT · Nhóm NuocFTraiK

Chỉ ghi số tổng hợp. Không dán ảnh, ảnh chụp màn hình hay nhãn gốc.

## Nhật ký chỗ đau khi dùng CVAT

| # | Đang làm gì | Tốn bao nhiêu (click / giây / frame phải lướt) | Mong CVAT làm gì | Bản trả phí có chưa? |
| --- | --- | --- | --- | --- |
| 1 | Mở seq01 trên CVAT 2.82.1 để xem cuboid chiếu lên ảnh | Mở 1 lượt nhưng không thấy hộp nào trên ảnh. Phải nâng cấp lên 2.85.0, mất khoảng 10 phút, rồi tạo lại task (task 52 → 56) | Báo ngay khi task 3D có calibration mà server không chiếu được, thay vì hiện ảnh trơn | không rõ |
| 2 | Xem seq02 frame 1, nhiều xe đứng sát nhau trên ảnh camera | Viền của hai xe chồng lên nhau, dễ tưởng là lỗi. Phải ẩn tất cả rồi hiện lại từng track: khoảng 3 click cho mỗi track, mỗi camera | Nút "chỉ hiện track đang chọn" trên ảnh ngữ cảnh | không rõ |
| 3 | Tìm đoạn camera bị lệch trước khi mở ảnh | 20 frame × 3 camera = 60 ô mỗi sequence. Không có tổng quan nào, phải lướt từng frame | Bảng tổng quan frame × camera tô màu theo độ lệch, bấm vào thì nhảy tới frame đó | không (trang so sánh chỉ nêu *Reports & analytics* chung) |

## Thẻ 1 · Đèn tín hiệu camera + bác sĩ xe đỗ / xe chạy

| Mục | Nội dung |
| --- | --- |
| Nguồn | chỗ đau số 3, lỗi nhãn calib_step và moving_only |
| Lỗi thật hoặc chỗ đau hôm nay | seq 01 · cam03 · frame 8–19 · xe đỗ lệch 18,7 px, xe chạy 20,5 px. Seq 03 · cam05 · frame 0–9 · xe đỗ 1,9 px, xe chạy 12,5 px |
| Họ lỗi | calibration / đồng bộ |
| Người gán nhãn đang khổ ở đâu | Phải lướt 60 ô frame × camera mỗi sequence mới đoán được camera nào lệch từ đâu, và vẫn khó phân biệt calibration với đồng bộ |
| Hành vi mong muốn trong CVAT | Khi mở một task 3D có calibration, CVAT hiện một lưới frame × camera tô màu theo độ lệch hình chiếu, kèm chẩn đoán "xe đỗ cũng lệch → calibration" hoặc "chỉ xe chạy lệch → đồng bộ", để người duyệt mở đúng frame đầu đoạn |
| CVAT hiện có | Từ v2.84.0 chiếu cuboid lên ảnh ngữ cảnh, nhưng chỉ xem từng frame một |
| Còn thiếu | Tổng quan nhiều frame và nhiều camera, tham khảo [cvat#11396](https://github.com/cvat-ai/cvat/issues/11396) và [cvat#5227](https://github.com/cvat-ai/cvat/issues/5227) |
| Tier | ⭐ (đèn tín hiệu) + ⭐⭐ (bác sĩ xe đỗ / xe chạy) |

## Thẻ 2 · Task chỉ chứa frame nghi ngờ

| Mục | Nội dung |
| --- | --- |
| Nguồn | chỗ đau số 3, mọi cờ trong `flags_01..04.csv` |
| Lỗi thật hoặc chỗ đau hôm nay | 8 cờ nằm rải trên 4 task, mỗi task 20 frame. Nhóm dùng 13/30 lượt, nhưng phải tự tra số frame và gõ vào ô frame cho từng lượt |
| Họ lỗi | thao tác CVAT |
| Người gán nhãn đang khổ ở đâu | Tốn thời gian điều hướng giữa 80 frame, dễ mở nhầm frame hoặc camera |
| Hành vi mong muốn trong CVAT | Khi có tệp cờ, CVAT dựng một task chỉ gồm frame đầu, frame giữa và frame ngay trước mỗi đoạn cờ, để người duyệt bấm "tiếp" là sang mẫu cần xem |
| CVAT hiện có | Tạo task từ zip. `build_cvat_task.py` đã có `--frames` (lấy N frame đầu) |
| Còn thiếu | Bộ lọc frame theo danh sách cờ |
| Tier | ⭐⭐ |

## Thẻ 3 · Chỉ hiện track đang chọn trên ảnh ngữ cảnh

| Mục | Nội dung |
| --- | --- |
| Nguồn | chỗ đau số 2 |
| Lỗi thật hoặc chỗ đau hôm nay | seq 02 · track 7 · cam01/03/05 · frame 1: viền các xe đứng sát nhau chồng lên nhau, người xem tưởng lỗi. Khoảng 3 click mỗi track, mỗi camera để tách riêng |
| Họ lỗi | thao tác CVAT |
| Người gán nhãn đang khổ ở đâu | Dễ kết luận nhầm "hộp lệch" khi thật ra đang nhìn hộp của xe bên cạnh |
| Hành vi mong muốn trong CVAT | Khi chọn một track, ảnh ngữ cảnh chỉ tô đậm hộp của track đó và làm mờ các hộp khác, để so hộp với xe không bị nhiễu |
| CVAT hiện có | Ẩn hoặc hiện từng object bằng biểu tượng con mắt |
| Còn thiếu | Chế độ "focus" một chạm cho ảnh ngữ cảnh |
| Tier | ⭐ |

---

## Tính năng đã làm thật: thẻ số 1

**Chạy lại (từ gốc repo):**

```bash
python ket-qua/tinh-nang/den_tin_hieu.py --seq data/sequence_01 data/sequence_02 data/sequence_03 data/sequence_04 --thresholds ket-qua/thresholds.yaml --out ket-qua/tinh-nang/den_tin_hieu.html
```

**Đầu ra:**

- File: `ket-qua/tinh-nang/den_tin_hieu.html`, mở bằng trình duyệt.
- Mỗi sequence là một lưới 3 camera × 20 frame:
  - **đỏ**: xe đỗ lệch ≥ 8,7 px, tức `calib_deg` 0,5° đổi ra px với fx = 1000;
  - **cam**: xe chạy lệch hơn xe đỗ ≥ 6,0 px (`moving_px`);
  - **vàng**: ≥ nửa ngưỡng;
  - **xanh**: dưới nửa ngưỡng.
- Rê chuột vào ô để xem số px. Cột cuối là chẩn đoán gợi ý và đoạn frame. Terminal in cùng chẩn đoán.
- Script dùng lại `load_context()` / `residuals()` của `scripts/fusion_checks_l2.py`, nên cùng phép chiếu với CVAT ≥ 2.84. Không đọc ảnh.

**Số đo trước / sau:**

| Sequence | Trước (cách cũ của nhóm) | Sau (có tính năng) | Ghi chú |
| --- | --- | --- | --- |
| 01 | 60 ô frame × camera phải lướt | 12 ô đỏ, 1 đoạn: "cam03 calibration, frame 8–19". Mở 2 lượt (frame 7 và 8) | Khớp kết quả xem bằng mắt: frame 7 khớp, frame 8 lệch phải |
| 02 | 60 ô | 0 đỏ / 0 cam, 3 vàng, chẩn đoán "sạch" cả 3 camera | Khớp 3 lượt mẫu nền frame 1: khớp xe |
| 03 | 60 ô | 10 ô cam, 1 đoạn: "cam05 đồng bộ, frame 0–9", 3 vàng | Khớp xác nhận của Ngọc ở frame 4 (xe chạy lệch, xe đỗ khớp) |
| 04 | 60 ô | 0 đỏ / 0 cam, 9 vàng, chẩn đoán "sạch" về calibration / đồng bộ | Lỗi của seq04 là nhãn (track 5, track 90), không thuộc họ lỗi tính năng này bắt |

Kết quả: 2/2 đoạn calibration / đồng bộ đã xác nhận được chỉ đúng camera, đúng frame bắt đầu và đúng loại lỗi. Không có báo động đỏ hay cam ở seq02 và seq04. Thời gian chạy 0,2 giây cho 4 sequence.

**Giới hạn đã biết:**

- Chỉ bắt họ lỗi calibration và đồng bộ. Không bắt lỗi nhãn (size, yaw, ID, ghost).
- Ô vàng là vùng "đáng ngờ nhẹ", chưa được kiểm bằng mắt (3 ô ở seq02, 3 ở seq03, 9 ở seq04).
- Ngưỡng px tính theo tâm ảnh, nên gần mép ảnh dễ báo vàng hơn do CVAT bỏ qua méo ống kính.
- Chưa thử trên `sequence_05` hay dữ liệu thật ngoài lab.

**Dùng AI?** Có: trợ lý AI (Claude) viết script và thẻ tính năng theo yêu cầu của Bình (P1). Nhóm kiểm gợi ý bằng cách so chẩn đoán của script với kết quả đã xem trên CVAT trong `audit_log.csv` (seq01 cam03 frame 7/8, seq02 frame 1, seq03 cam05 frame 4).

**Tốn lượt mở ảnh?** Không. Script chỉ dùng số liệu. Phần đối chiếu dùng lại các lượt đã ghi trong `audit_log.csv`.
