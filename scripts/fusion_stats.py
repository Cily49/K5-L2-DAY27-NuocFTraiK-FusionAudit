"""Day 27 · số liệu tách calibration / đồng bộ (nhánh B + C). Chỉ đọc số, không mở ảnh.

Usage:
  python scripts/fusion_stats.py --seq data/sequence_01 data/sequence_02 --thresholds ket-qua/thresholds.yaml

In ra cho từng sequence × camera:
  - độ lệch trung vị (px) của xe đỗ và xe chạy (bảng nhánh B);
  - CUSUM một phía trên chuỗi trung vị theo frame -> frame bắt đầu lệch (nhánh C);
  - hồi quy px = a + b·speed trên mọi (frame, track): a ≠ 0 -> calibration, b ≠ 0 -> đồng bộ (nhánh C).
"""
import argparse
import sys
from pathlib import Path

import numpy as np
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fusion_checks_l2 import DEFAULTS, load_context  # noqa: E402


def cusum_start(series, ref, slack, limit):
    """One-sided CUSUM on a per-frame series. Returns (start_frame, alarm_frame) or (None, None)."""
    s, start = 0.0, None
    for frame, value in series:
        prev = s
        s = max(0.0, s + value - ref - slack)
        if prev == 0.0 and s > 0.0:
            start = frame
        if s == 0.0:
            start = None
        if s > limit:
            return start, frame
    return None, None


def per_cam(ctx, cam):
    rows = [r for r in ctx["residuals"] if r["cam"] == cam]
    if not rows:
        return None
    still = [r["px"] for r in rows if not r["moving"]]
    move = [r["px"] for r in rows if r["moving"]]
    frames = sorted({r["frame"] for r in rows})
    series = [(f, float(np.median([r["px"] for r in rows if r["frame"] == f]))) for f in frames]
    # tham chiếu = trung vị 3 frame đầu; slack 2 px; báo động khi cộng dồn > 3·9 px (0,5° ba frame)
    ref = float(np.median([v for _, v in series[:3]]))
    start, alarm = cusum_start(series, ref, 2.0, 27.0)
    speed = np.array([ctx["speeds"][r["track_id"]] for r in rows])
    px = np.array([r["px"] for r in rows])
    slope, intercept = np.polyfit(speed, px, 1)
    return {
        "n_still": len(still), "still_px": float(np.median(still)) if still else float("nan"),
        "n_move": len(move), "move_px": float(np.median(move)) if move else float("nan"),
        "cusum_start": start, "cusum_alarm": alarm,
        "intercept": float(intercept), "slope": float(slope), "n": len(rows),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seq", nargs="+", required=True)
    parser.add_argument("--thresholds", required=True)
    args = parser.parse_args()
    th = {**DEFAULTS, **(yaml.safe_load(Path(args.thresholds).read_text(encoding="utf-8")) or {})}
    print("| seq | cam | xe đỗ px (n) | xe chạy px (n) | chạy − đỗ | CUSUM bắt đầu / báo | hệ số chặn a (px) | hệ số dốc b (px per m/s) |")
    print("| --- | --- | ---: | ---: | ---: | --- | ---: | ---: |")
    for seq in args.seq:
        ctx = load_context(seq, th)
        for cam in sorted(ctx["calib"]["intrinsic"]):
            st = per_cam(ctx, cam)
            if st is None:
                continue
            cus = "—" if st["cusum_alarm"] is None else f"{st['cusum_start']} / {st['cusum_alarm']}"
            print(f"| {ctx['seq'][-2:]} | {cam} | {st['still_px']:.1f} ({st['n_still']}) | {st['move_px']:.1f} ({st['n_move']}) "
                  f"| {st['move_px'] - st['still_px']:+.1f} | {cus} | {st['intercept']:.1f} | {st['slope']:+.2f} |")


if __name__ == "__main__":
    main()
