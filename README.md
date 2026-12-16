# Rack Check

An AI-generated practice lab with synthetic data. No production code, names, addresses or logs.
Requires Python 3.10+ and the standard library. Run from this directory.

    python rack_check.py sample.json
    python -m unittest -v

## Scenario

A team reports slower transfers after a configuration rollout. Compare two snapshots of the same interface per host, taken five minutes apart. The input assumes validated, nonnegative integer counters and comparable samples.

Node02 changed from MTU 9000 to 1500 and accumulated six receive errors. These observations are independent. Neither proves the cause of the slowdown. Compare intended path MTU across the host, bridge and switch, inspect interface error categories and correlate timestamps with workload latency. Verify any approved change on one host and compare a fresh interval against a stable peer.

Node03 has a lower cumulative counter. A device reset, restart or wrap could explain it. Re-establish a baseline before calculating rates. A missing sample does not prove a host is down.

## Extensions for the candidate

Add sample timestamps, reject stale samples and report errors per second. Add tests for repeated timestamps and counter resets. Explain why absolute error counts alone can mislead.
