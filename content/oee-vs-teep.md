---
title: OEE vs TEEP vs availability: which number should you report?
description: The difference between OEE, TEEP, OOE and availability, with a worked example, and which one to use for improvement, capacity planning and management reporting.
date: 2026-12-19
---

Plants report a confusing mix of availability, uptime, OEE and TEEP, often without saying which. The numbers answer different questions. Mixing them up leads to bad capacity decisions and pointless arguments in production meetings.

## The short version

| Metric | Measured against | Answers the question | Use it for |
|---|---|---|---|
| Availability | Planned production time | When we planned to run, how much did we actually run? | Maintenance and breakdown performance |
| OEE | Planned production time | When we planned to run, how much good product did we make versus the ideal? | Improving the asset and the process |
| OOE (operations effectiveness) | Operating time, including breaks and meetings | How well do we use the time the plant is staffed? | Labour and shift pattern decisions |
| TEEP | All calendar time (24/7/365) | How much of the asset's total possible capacity do we use? | Capacity planning and capital decisions |

## Formulas

- **OEE** = Availability x Performance x Quality
- **Utilisation** (sometimes called loading) = Planned production time / Calendar time
- **TEEP** = OEE x Utilisation

See [how to calculate OEE](/how-to-calculate-oee/) for the three OEE factors in detail.

## Worked example

A line runs two 8 hour shifts, five days a week, with a 30 minute break per shift.

- Calendar time per week: 168 hours
- Planned production time: 2 shifts x 7.5 hours x 5 days = 75 hours
- Utilisation: 75 / 168 = **44.6%**
- OEE (measured): **68%**
- TEEP: 0.68 x 0.446 = **30.3%**

The line looks reasonable on OEE and poor on TEEP. Both are true. OEE says the line runs at 68% of its potential when scheduled. TEEP says the asset is producing about 30% of what it could if it ran around the clock.

## When TEEP matters

TEEP is the number to look at before you **buy another machine**. If a line has a TEEP of 30%, adding a third shift or weekend running may get you the capacity for the cost of labour, without capital. If TEEP is already 80% or more, you're genuinely short of equipment.

TEEP is the wrong number for judging the maintenance or production team. They don't control the shift pattern.

## When availability misleads

Availability on its own ignores slow running, small stops and scrap. A line can show 95% availability and 60% OEE. If the maintenance team reports availability and production reports OEE, they will never agree on where the losses are. Split the gap with the [six big losses](/six-big-losses/) instead.

## Which to report

| Audience | Report |
|---|---|
| Line team and shift meetings | OEE by shift, with the top three losses |
| Maintenance meeting | Availability, breakdown hours, MTBF and MTTR by critical asset |
| Monthly management report | OEE trend, TEEP and utilisation for the bottleneck |
| Capital request | TEEP and utilisation, with the cost of extra shifts as the alternative |

## Tools

The [OEE Calculator and Loss Tree](https://ridgwayresilience.gumroad.com/l/otcgk) calculates OEE per shift and rolls up to weekly figures. [LineLog](https://linelog.ridgwayresilience.com/app.html?demo=1) tracks OEE and stop reasons live, by line.

## Summary

- OEE is measured against planned time and is the number to improve.
- TEEP = OEE x utilisation and is the number for capacity and capital decisions.
- Availability alone hides speed and quality losses.
- Say which metric you're reporting, every time.
