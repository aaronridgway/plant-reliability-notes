---
title: The six big losses: examples, how to measure them and what to fix first
description: The six big losses behind OEE explained with shop floor examples, how to capture each one, and a simple way to decide which loss to attack first.
date: 2026-12-19
---

OEE tells you how far from perfect a machine is running. The six big losses tell you where the gap went. Most improvement programs stall because they track OEE but never split it into losses, so nobody knows what to work on.

If you need the OEE calculation itself, start with [how to calculate OEE](/how-to-calculate-oee/).

## The six losses at a glance

| OEE factor | Loss | What it looks like on the floor |
|---|---|---|
| Availability | 1. Equipment failure | Gearbox fails, drive faults, a jam that needs a fitter |
| Availability | 2. Setup and adjustment | Changeovers, size changes, warm up, first-off approval |
| Performance | 3. Idling and minor stops | Sensor trips, blocked chutes, missing labels, stops under about 5 minutes |
| Performance | 4. Reduced speed | Running below rated speed because the line is "happier slower" |
| Quality | 5. Process defects | Scrap and rework during steady running |
| Quality | 6. Reduced yield | Scrap from startup until the process stabilises |

## How to capture each one

**1. Equipment failure.** Log every stop that needs maintenance, with start time, end time and a reason code. Your CMMS work orders should line up with these. If they don't, see [MTBF and MTTR](/mtbf-mttr-how-to-calculate/) for how to close the gap.

**2. Setup and adjustment.** Time from last good unit of the old product to first good unit at full rate on the new one. Measure it, don't estimate it. Most sites underestimate changeovers by a third.

**3. Minor stops.** These are rarely logged manually. Either count them automatically from the PLC (stop events and durations), or run a one week tally sheet on the line. Expect dozens per shift.

**4. Reduced speed.** Compare actual output per running minute with the ideal rate. If you don't log minor stops separately, minor stops and slow running end up mixed together in the performance loss.

**5. Process defects.** Count rejects and rework by reason during steady running.

**6. Reduced yield.** Count startup scrap separately from steady state scrap. It points at different fixes: startup procedures and settings rather than process control.

## Worked example

A packing line, one week, 100 planned hours.

| Loss | Hours lost | Share of total loss |
|---|---|---|
| Equipment failure | 6.0 | 22% |
| Setup and adjustment | 7.5 | 27% |
| Minor stops | 6.5 | 24% |
| Reduced speed | 4.5 | 16% |
| Process defects | 2.0 | 7% |
| Reduced yield | 1.0 | 4% |
| **Total** | **27.5** | **100%** |

OEE is 72.5%. Breakdowns get the attention, but changeovers and minor stops together are more than half the loss.

## What to fix first

Rank losses by hours, then ask three questions for the top two:

1. **Is it within our control this month?** Changeovers and minor stops usually are. A chronic design fault may not be.
2. **What does it cost to fix?** Minor stops are often fixed with sensor brackets, guides and cleaning standards that cost almost nothing.
3. **Who owns it?** Changeovers sit with production, breakdowns with maintenance, minor stops with both. Name an owner.

Typical first moves:

| Loss | Typical first fix |
|---|---|
| Setup and adjustment | SMED: separate external from internal tasks, kit parts and tools before the stop |
| Minor stops | Tally the top 5 causes for a week, fix the top one, repeat |
| Equipment failure | Failure codes on work orders, then target the most frequent mode |
| Reduced speed | Find why the line is slowed, fix the cause, then restore rated speed |
| Process and startup defects | Standard settings and first-off checks |

## Tools

Our [OEE Calculator and Loss Tree](https://ridgwayresilience.gumroad.com/l/otcgk) splits OEE into the six losses per shift and draws the Pareto for you. For live shift-by-shift tracking with stop reasons, try [LineLog](https://linelog.ridgwayresilience.com/app.html?demo=1).

## Summary

- The six losses split the OEE gap into availability, performance and quality causes.
- Measure changeovers and minor stops properly. They're usually bigger than breakdowns.
- Rank by hours lost, pick the top one or two you can fix this month, and name an owner.
