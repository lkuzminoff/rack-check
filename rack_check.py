"""Offline comparison of two synthetic rack snapshots. Python 3.10+."""
import json
import sys
from pathlib import Path


def compare(before, after):
    findings = []
    for host in sorted(set(before) | set(after)):
        if host not in after:
            findings.append((host, "missing sample, verify telemetry"))
            continue
        if host not in before:
            findings.append((host, "new host, no baseline"))
            continue
        old, new = before[host], after[host]
        if new["mtu"] != old["mtu"]:
            findings.append((host, f"MTU changed {old['mtu']} -> {new['mtu']}"))
        delta = new["rx_errors"] - old["rx_errors"]
        if delta < 0:
            findings.append((host, "counter reset, compare a fresh interval"))
        elif delta:
            findings.append((host, f"RX errors increased by {delta}"))
    return findings


if __name__ == "__main__":
    sample = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    for host, message in compare(sample["before"], sample["after"]):
        print(f"{host}: {message}")
