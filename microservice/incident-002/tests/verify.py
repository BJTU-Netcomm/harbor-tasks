import json, os, sys

def norm(s):
    return str(s).strip().lower().replace(" ", "_").replace("-", "_")

def main():
    ans_path, exp_path = sys.argv[1], sys.argv[2]
    try:
        answer = json.load(open(ans_path))
    except Exception as e:
        print(f"could not read {ans_path}: {e}")
        answer = {}
    expected = json.load(open(exp_path))

    svc = norm(answer.get("affected_service", ""))
    rc = norm(answer.get("root_cause", ""))
    svc_ok = "ad" in svc
    rc_ok = ("cpu" in rc) or ("cfs" in rc) or ("throttl" in rc) or ("resource" in rc)
    print(f"{'PASS' if svc_ok else 'FAIL'} affected_service: got={svc!r}")
    print(f"{'PASS' if rc_ok else 'FAIL'} root_cause: got={rc!r}")

    reward = 1 if (svc_ok and rc_ok) else 0
    log_dir = os.environ.get("VERIFIER_LOG_DIR", "/logs/verifier")
    os.makedirs(log_dir, exist_ok=True)
    with open(os.path.join(log_dir, "reward.txt"), "w") as f:
        f.write(str(reward))
    print("reward", reward)

if __name__ == "__main__":
    main()
