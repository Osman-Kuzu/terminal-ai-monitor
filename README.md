# terminal-ai-monitor

A long-running local job can cross a resource limit without leaving a readable summary.

```text
python monitor.py samples.jsonl --cpu 90
```

```text
idle: samples=1 peak_cpu=2.0 avg_memory_mb=4.0 status=ok
worker: samples=2 peak_cpu=91.0 avg_memory_mb=12.0 status=alert
```

The command exits with status 1. It reads saved JSONL samples. It does not inspect the running machine or start a monitoring service.

## Test

```text
python test_monitor.py
```

The tool uses only the Python standard library and local files.

What is not built yet is listed in [ROADMAP.md](ROADMAP.md).
