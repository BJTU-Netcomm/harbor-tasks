"""Compare /app/answer.json against expected.json; write reward.txt (1 or 0)."""
import json, os, sys
from datetime import datetime

def norm(s):
    return str(s).strip().lower().replace(" ", "_").replace("-", "_")

def parse_ts(s):
    return datetime.fromisoformat(str(s).replace("Z", "+00:00"))

def window_iou(a_s, a_e, b_s, b_e):
    start = max(a_s, b_s)
    end = min(a_e, b_e)
    if end <= start:
        return 0.0
    inter = (end - start).total_seconds()
    union = (max(a_e, b_e) - min(a_s, b_s)).total_seconds()
    return inter / union if union > 0 else 0.0

def main():
    ans_path, exp_path = sys.argv[1], sys.argv[2]
    try:
        answer = json.load(open(ans_path))
        answer = answer if isinstance(answer, dict) else {}
    except Exception as e:
        print(f"could not read {ans_path}: {e}")
        answer = {}
    expected = json.load(open(exp_path))

    # 1) attack target（必须精确匹配）
    got = norm(answer.get("attack_target", ""))
    exp = norm(expected["attack_target"])
    target_ok = got == exp
    print(f"{'PASS' if target_ok else 'FAIL'} attack_target: got={got!r} expected={exp!r}")

    # 2) attack type（宽松：接受含 spoof 的变体）
    got_t = norm(answer.get("attack_type", ""))
    exp_t = norm(expected["attack_type"])
    type_ok = (got_t == exp_t) or ("spoof" in got_t and "spoof" in exp_t)
    print(f"{'PASS' if type_ok else 'FAIL'} attack_type: got={got_t!r} expected={exp_t!r}")

    # 3) attack window（任一窗口与真值窗口 IoU >= 0.5）
    ew = expected["attack_windows"][0]
    exp_s, exp_e = parse_ts(ew["start_utc"]), parse_ts(ew["end_utc"])
    win_ok = False
    for w in answer.get("attack_windows") or []:
        try:
            s, e = parse_ts(w["start_utc"]), parse_ts(w["end_utc"])
        except Exception:
            continue
        iou = window_iou(s, e, exp_s, exp_e)
        print(f"  window {w.get('start_utc')}..{w.get('end_utc')} IoU={iou:.3f}")
        if iou >= 0.5:
            win_ok = True
    print(f"{'PASS' if win_ok else 'FAIL'} attack_windows (IoU>=0.5)")

    reward = 1 if (target_ok and type_ok and win_ok) else 0
    log_dir = os.environ.get("VERIFIER_LOG_DIR", "/logs/verifier")
    os.makedirs(log_dir, exist_ok=True)
    with open(os.path.join(log_dir, "reward.txt"), "w") as f:
        f.write(str(reward))
    print("reward", reward)

if __name__ == "__main__":
    main()
