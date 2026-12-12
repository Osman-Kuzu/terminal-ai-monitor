# terminal-ai-monitor

A long-running local job can cross a resource limit without leaving a readable summary.

```text
python monitor.py samples.jsonl --cpu 90
```

```text
idle: samples=1 peak_cpu=2.0 avg_memory_mb=4.0 status=ok
worker: samples=2 peak_cpu=91.0 avg_memory_mb=12.0 status=alert
```

## How it works

The command groups samples by process name, records each process's highest CPU reading, and averages its memory readings. It prints one sorted line per process and returns status 1 when a peak reaches the configured CPU limit. The input is a saved JSONL file, so the same sample set can be checked again during a review.

## Test

```text
python test_monitor.py
```

The tool uses only the Python standard library and local files.

Further work is tracked in [ROADMAP.md](ROADMAP.md).
