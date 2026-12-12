import argparse
import json
from collections import defaultdict


def summarize(rows, cpu_limit):
    stats = defaultdict(lambda: {"count": 0, "peak": 0.0, "memory": 0.0})
    for row in rows:
        name = str(row["process"])
        cpu = float(row["cpu"])
        memory = float(row["memory_mb"])
        item = stats[name]
        item["count"] += 1
        item["peak"] = max(item["peak"], cpu)
        item["memory"] += memory
    alerts = 0
    for name in sorted(stats):
        item = stats[name]
        average_memory = item["memory"] / item["count"]
        status = "alert" if item["peak"] >= cpu_limit else "ok"
        if status == "alert":
            alerts += 1
        print(f"{name}: samples={item['count']} peak_cpu={item['peak']:.1f} "
              f"avg_memory_mb={average_memory:.1f} status={status}")
    return alerts


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("samples", type=argparse.FileType("r", encoding="utf-8"))
    parser.add_argument("--cpu", type=float, default=90.0)
    args = parser.parse_args()
    rows = [json.loads(line) for line in args.samples if line.strip()]
    return 1 if summarize(rows, args.cpu) else 0


if __name__ == "__main__":
    raise SystemExit(main())
