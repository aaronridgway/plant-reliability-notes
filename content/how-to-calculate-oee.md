---
title: How to calculate OEE properly (with a worked example)
description: A plain-English guide to calculating OEE from shift data, the six big losses, and the mistakes that make OEE numbers meaningless.
date: 2026-12-19
---

Overall Equipment Effectiveness (OEE) is the single most quoted number in plant performance, and one of the most often fudged. Done properly it tells you how much of your planned production time actually turned into good product. Done badly it becomes a vanity metric that drifts upward every quarter while the plant gets no better.

This guide walks through the calculation, a worked example from a single shift, and the traps that catch most sites.

## The formula

OEE is three ratios multiplied together:

**OEE = Availability x Performance x Quality**

| Factor | What it measures | Calculation |
|---|---|---|
| Availability | Did the machine run when it was meant to? | Run time / Planned production time |
| Performance | When it ran, did it run at full speed? | (Ideal cycle time x Total count) / Run time |
| Quality | Of what it made, how much was good first time? | Good count / Total count |

Each factor is a percentage. Multiply them and you get OEE.

## Worked example: one 8 hour shift

A filling line is scheduled for an 8 hour shift (480 minutes) with a 30 minute meal break.

- **Planned production time:** 480 - 30 = 450 minutes
- **Unplanned downtime:** a 35 minute jam and a 25 minute changeover overrun = 60 minutes
- **Run time:** 450 - 60 = 390 minutes
- **Ideal cycle time:** 1.0 second per unit (60 units per minute nameplate)
- **Total count:** 19,500 units
- **Rejects:** 420 units, so good count is 19,080

Now the three factors:

- **Availability** = 390 / 450 = **86.7%**
- **Performance** = (1.0 s x 19,500) / (390 x 60 s) = 19,500 / 23,400 = **83.3%**
- **Quality** = 19,080 / 19,500 = **97.8%**

**OEE** = 0.867 x 0.833 x 0.978 = **70.6%**

A useful sanity check: OEE should also equal good output against what was theoretically possible. 19,080 good units / (450 minutes x 60 units per minute = 27,000) = 70.7%. Same answer, rounding aside. If your two methods don't agree, your data has a hole in it.

## The six big losses

OEE becomes useful when you split the gap into causes. The classic structure is six losses, two under each factor.

| Factor | Loss | Typical examples |
|---|---|---|
| Availability | Breakdowns | Motor failure, jams needing maintenance, electrical faults |
| Availability | Setups and adjustments | Changeovers, tool changes, warm up |
| Performance | Small stops | Sensor trips, blocked infeed, stops under 5 minutes |
| Performance | Reduced speed | Running below nameplate because "it runs better slower" |
| Quality | Startup rejects | Scrap while the process stabilises |
| Quality | Production rejects | Scrap and rework during steady running |

In the example above, the biggest single loss is performance (16.7 points), not the jam everyone remembers. That's typical. Small stops and slow running rarely get logged because nobody walks out to the line for a 40 second stop, so they hide inside the performance number.

## Mistakes that make OEE meaningless

**1. Using a "realistic" cycle time instead of the ideal.** If you set the ideal cycle time to what the line usually achieves, performance will hover near 100% and you've hidden your speed losses. Use nameplate or the best demonstrated rate, and leave it alone.

**2. Excluding changeovers from planned time.** Changeovers are a loss. Removing them from planned production time flatters availability and kills any SMED effort before it starts.

**3. Counting reworked product as good.** Quality is good first time. If it went back through, it wasn't.

**4. Comparing OEE between different machines.** OEE is a tool for improving one asset over time. A 65% OEE on a high-mix packing line and an 85% OEE on a continuous extruder say nothing about which team is doing better.

**5. Chasing the world class 85% figure.** That number comes from a specific context. Your target should be your own baseline plus a defined improvement, attached to a specific loss.

## Where to get the data

You don't need an MES to start. A shift log sheet with planned time, stop reasons and durations, counts and rejects is enough for the first month. Once you know which losses matter, automate collection for those.

If you have a CMMS, breakdown durations should already be in your work order history. Pull them and compare with what operators logged. The gap between the two is usually your first finding.

## Tools

For a quick one-off check, the free [LineLog OEE calculator](https://linelog.ridgwayresilience.com/oee-calculator.html) works in the browser. To track OEE shift by shift, [LineLog](https://linelog.ridgwayresilience.com/app.html?demo=1) logs downtime and counts per line.

If you'd rather not build the spreadsheet yourself, our [OEE Calculator and Loss Tree](https://ridgwayresilience.gumroad.com/l/otcgk) does the calculation per shift, rolls it up by week, and breaks the gap into the six losses with a Pareto. It's a plain Excel file with no macros, so it works on locked-down site laptops.

## Summary

- OEE = Availability x Performance x Quality, calculated against planned production time.
- Check it against good output divided by theoretical output.
- Use the ideal cycle time, count changeovers as losses, and count only good-first-time product.
- Use OEE to improve one asset over time, not to rank sites.
- The biggest losses are usually small stops and slow running, because nobody logs them.
