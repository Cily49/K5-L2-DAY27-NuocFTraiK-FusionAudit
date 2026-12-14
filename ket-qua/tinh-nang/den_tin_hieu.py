"""Đèn tín hiệu camera + bác sĩ xe đỗ / xe chạy (Day 27, điểm cộng).

Lưới frame × camera cho từng sequence. Mỗi ô tô màu theo độ lệch hình chiếu trung vị
(cuboid chiếu so với detection 2D, cùng phép chiếu CVAT >= v2.84):
  đỏ   = xe đỗ cũng lệch >= ngưỡng góc (calib_deg đổi ra px)      -> nghi calibration
  cam  = xe chạy lệch hơn xe đỗ >= moving_px                      -> nghi đồng bộ
  vàng = một trong hai chỉ số >= nửa ngưỡng
  xanh = còn lại
Cuối mỗi dòng camera có chẩn đoán gợi ý và đoạn frame cần mở trên CVAT.
Chỉ dùng số liệu trong data/ và thresholds.yaml, không đọc ảnh.

Chạy:
  python ket-qua/tinh-nang/den_tin_hieu.py --seq data/sequence_01 data/sequence_02 data/sequence_03 data/sequence_04 \
      --thresholds ket-qua/thresholds.yaml --out ket-qua/tinh-nang/den_tin_hieu.html
"""
import argparse
import html
import math
import sys
from pathlib import Path

import numpy as np
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from fusion_checks_l2 import DEFAULTS, load_context  # noqa: E402

COLORS = {"red": "#d64545", "orange": "#f08c2e", "yellow": "#f2d24b", "green": "#4caf6a", "none": "#e4e4e4"}


def grid(ctx):
    th = ctx["th"]
    calib_px = 1000 * math.tan(math.radians(th["calib_deg"]))  # fx = 1000 px cho cả 3 camera
    cams = sorted(ctx["calib"]["cam_to_velo_by_frame"])
    frames = sorted(f["frame"] for f in ctx["labels"])
    cells = {}
    for cam in cams:
        for fr in frames:
            rows = [r for r in ctx["residuals"] if r["cam"] == cam and r["frame"] == fr]
            park = [r["px"] for r in rows if not r["moving"]]
            move = [r["px"] for r in rows if r["moving"]]
            p = float(np.median(park)) if park else None
            m = float(np.median(move)) if move else None
            gap = (m - p) if (p is not None and m is not None) else None
            if p is None and m is None:
                color = "none"
            elif p is not None and p >= calib_px:
                color = "red"
            elif gap is not None and gap >= th["moving_px"]:
                color = "orange"
            elif (p is not None and p >= calib_px / 2) or (gap is not None and gap >= th["moving_px"] / 2):
                color = "yellow"
            else:
                color = "green"
            cells[(cam, fr)] = (color, p, m, gap)
    return cams, frames, cells, calib_px


def runs(frames, keep, min_len):
    out, cur = [], []
    for f in frames:
        if keep(f):
            cur.append(f)
        else:
            if len(cur) >= min_len:
                out.append((cur[0], cur[-1]))
            cur = []
    if len(cur) >= min_len:
        out.append((cur[0], cur[-1]))
    return out


def diagnose(cam, frames, cells, min_len):
    red = runs(frames, lambda f: cells[(cam, f)][0] == "red", min_len)
    orange = runs(frames, lambda f: cells[(cam, f)][0] == "orange", min_len)
    parts = [f"calibration, frame {a}–{b} (xe đỗ cũng lệch)" for a, b in red]
    parts += [f"đồng bộ, frame {a}–{b} (chỉ xe chạy lệch)" for a, b in orange]
    return parts or ["sạch"], red + orange


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seq", nargs="+", required=True)
    ap.add_argument("--thresholds", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    th = {**DEFAULTS, **(yaml.safe_load(Path(args.thresholds).read_text(encoding="utf-8")) or {})}

    body, summary = [], []
    for seq in args.seq:
        ctx = load_context(seq, th)
        cams, frames, cells, calib_px = grid(ctx)
        body.append(f"<h2>{html.escape(ctx['seq'])}</h2><table><tr><th>cam</th>"
                    + "".join(f"<th>{f}</th>" for f in frames) + "<th>Chẩn đoán gợi ý</th></tr>")
        for cam in cams:
            tds = []
            for f in frames:
                color, p, m, gap = cells[(cam, f)]
                tip = f"frame {f} {cam}: xe đỗ {p:.1f} px" if p is not None else f"frame {f} {cam}: không có xe đỗ"
                tip += f", xe chạy {m:.1f} px" if m is not None else ""
                tds.append(f'<td title="{html.escape(tip)}" style="background:{COLORS[color]}"></td>')
            diag, segs = diagnose(cam, frames, cells, th["calib_min_frames"])
            body.append(f"<tr><th>{cam}</th>{''.join(tds)}<td>{html.escape('; '.join(diag))}</td></tr>")
            summary.append((ctx["seq"], cam, diag, segs))
        body.append("</table>")
        print(f"{ctx['seq']}: " + " | ".join(f"{c}: {'; '.join(d)}" for s, c, d, _ in summary if s == ctx["seq"]))

    legend = ("<p>Đỏ: xe đỗ lệch ≥ %.1f px (calib_deg %.2f°) · Cam: xe chạy − xe đỗ ≥ %.1f px · "
              "Vàng: ≥ nửa ngưỡng · Xanh: dưới nửa ngưỡng · Xám: không có xe khớp. Rê chuột vào ô để xem số.</p>"
              % (1000 * math.tan(math.radians(th["calib_deg"])), th["calib_deg"], th["moving_px"]))
    css = ("body{font-family:sans-serif;margin:20px}table{border-collapse:collapse;margin-bottom:18px}"
           "td,th{border:1px solid #fff;padding:4px 6px;font-size:12px}td[title]{width:22px;height:22px}")
    page = (f"<!DOCTYPE html><html lang='vi'><head><meta charset='utf-8'><title>Đèn tín hiệu camera</title>"
            f"<style>{css}</style></head><body><h1>Đèn tín hiệu camera · Day 27</h1>{legend}{''.join(body)}</body></html>")
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(page, encoding="utf-8")
    print(f"-> {args.out}")


if __name__ == "__main__":
    main()
