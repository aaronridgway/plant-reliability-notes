---
title: MTBF and MTTR: how to calculate them and what they actually tell you
description: How to calculate MTBF and MTTR from work order history, a worked example, and the common mistakes that make both numbers misleading.
date: 2026-12-19
---

Mean time between failures (MTBF) and mean time to repair (MTTR) are the two reliability numbers most plants report. They're simple to calculate and easy to get wrong. Used properly, they tell you whether an asset is failing more often, taking longer to fix, or both.

## The formulas

| Metric | What it measures | Calculation |
|---|---|---|
| MTBF | How long the asset runs, on average, between failures | Total operating time / Number of failures |
| MTTR | How long it takes, on average, to restore the asset after a failure | Total repair time / Number of repairs |
| Inherent availability | Share of time the asset is available, based only on failures and repairs | MTBF / (MTBF + MTTR) |

## Worked example

A centrifugal pump ran for a quarter. It was scheduled to run 2,016 hours (24 hours a day, 7 days a week, 12 weeks). It failed four times:

| Failure | Downtime (hours) |
|---|---|
| Mechanical seal leak | 6 |
| Coupling failure | 3 |
| Seal leak again | 7 |
| Motor bearing | 8 |

- Total downtime: 24 hours
- Operating time: 2,016 - 24 = 1,992 hours
- **MTBF** = 1,992 / 4 = **498 hours**
- **MTTR** = 24 / 4 = **6 hours**
- **Inherent availability** = 498 / (498 + 6) = **98.8%**

The headline numbers look fine. The useful finding sits underneath: two of the four failures were seals. That's where the next action is.

## What counts as a failure

Decide this before you calculate anything, and write it down. A workable definition: **any unplanned event that stops the asset or stops it doing its job to the required standard, and needs maintenance to restore it.**

That means:

- Planned PMs and planned shutdowns are not failures.
- A trip that an operator resets without maintenance usually isn't counted in MTBF, but track these separately. Frequent trips are often an early sign of a real failure.
- A failure found during a PM that needed an unplanned repair is a failure.

## What counts as repair time

MTTR should cover the full time from the failure to the asset being back in service, including waiting for a technician, parts and isolations. Some sites split it:

| Component | Typical cause of delay |
|---|---|
| Response time | Tech on another job, after hours call out |
| Diagnosis | Unclear symptoms, no drawings |
| Waiting for parts | Spare not held, wrong part in store |
| Repair | The actual hands-on work |
| Testing and handover | Waiting for production to restart |

The hands-on repair is often the smallest part. If MTTR is high, look at parts and response first.

## Common mistakes

**1. Calculating MTBF across a whole fleet of different assets.** A site-wide MTBF averages pumps, conveyors and PLCs into a number nobody can act on. Calculate it per asset or per group of identical assets.

**2. Using calendar time instead of operating time.** If a line only runs one shift, using 24 hour days triples the MTBF.

**3. Too few failures.** With one or two failures in the period, MTBF is mostly noise. Use a longer window or look at the trend over several periods.

**4. Treating MTBF as a life expectancy.** An MTBF of 500 hours doesn't mean the asset will last 500 hours. Most failures of complex equipment happen at random, so MTBF tells you the average rate, not when the next one will happen.

**5. Missing failure records.** If techs don't raise work orders for quick fixes, MTBF is overstated. Compare operator downtime logs with work orders to find the gaps.

## Where the data comes from

Your CMMS work order history is the source. You need, for each corrective job: asset, failure start, return to service, and a failure code. If any of those are missing, fix the work order process first. See [choosing a CMMS for a small or mid-sized plant](/choosing-a-cmms-small-plant/) for what to look for.

## Using it

- Track MTBF and MTTR per critical asset each month and plot the trend.
- When MTBF drops, look at failure codes to find the mode, then fix the cause or adjust the PM.
- When MTTR rises, break it into the components above and attack the biggest.

If your PM program needs rework off the back of this, our [PM Schedule Builder](https://ridgwayresilience.gumroad.com/l/okrkkw) structures tasks by asset, frequency and trade with a labour loading view.

## Summary

- MTBF = operating time / failures. MTTR = total repair time / repairs.
- Define what counts as a failure and as repair time before you calculate.
- Calculate per asset, using operating time, over enough failures to mean something.
- The value is in the trend and the failure codes, not the headline number.
