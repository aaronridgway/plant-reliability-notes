---
title: Asset criticality ranking: a simple method that works
description: A practical asset criticality ranking method for small and mid-sized plants, with a scoring matrix, worked example and how to use the result.
date: 2026-12-19
---

Every maintenance team has more work than people. Criticality ranking decides where the effort goes. Without it, the asset whose operator complains loudest gets the attention, and the one that will shut the plant down for a week gets a yearly lube.

This is a method you can run in a two hour workshop.

## Step 1: build the asset list

Use your CMMS asset register or a spreadsheet. Rank at the level you maintain: "Line 2 filler" rather than "Line 2", and "filler infeed conveyor" only if it's maintained separately. For a small plant, 100 to 300 assets is typical.

## Step 2: agree the scoring criteria

Keep it to four criteria scored 1 to 5. More criteria take longer and rarely change the result.

| Score | Safety and environment | Production impact | Repair cost and time | Failure frequency |
|---|---|---|---|---|
| 1 | No credible impact | No impact, redundancy or buffer | Under a few hundred dollars, hours | Less than once in 5 years |
| 2 | Minor first aid or minor spill contained on site | Slows production, recovered within shift | Low cost, under a day | Once in 2 to 5 years |
| 3 | Medical treatment or reportable spill | Stops one line for hours | Moderate cost, 1 to 3 days | Once a year |
| 4 | Lost time injury or environmental notice | Stops one line for a shift or more | High cost, up to a week | Several times a year |
| 5 | Serious injury or major environmental incident | Stops the site | Very high cost or long lead time parts | Monthly or more |

Adjust the dollar and time bands to suit your plant, and agree them before scoring.

## Step 3: score it as a group

Get maintenance, production and safety in the room. Score each asset on each criterion. Don't overthink it: if the room disagrees, take the higher score and move on.

## Step 4: calculate criticality

A simple and robust formula:

**Criticality = (Safety x 2 + Production + Repair) x Frequency**

The weighting on safety makes sure a rarely used but dangerous asset still ranks high. Multiplying by frequency pushes assets that fail often up the list.

## Worked example

| Asset | Safety | Production | Repair | Frequency | Score |
|---|---|---|---|---|---|
| Main air compressor (no standby) | 2 | 5 | 4 | 3 | (4 + 5 + 4) x 3 = 39 |
| Boiler feed pump (duty and standby) | 3 | 2 | 3 | 2 | (6 + 2 + 3) x 2 = 22 |
| Palletiser | 3 | 4 | 3 | 4 | (6 + 4 + 3) x 4 = 52 |
| Office HVAC | 1 | 1 | 2 | 2 | (2 + 1 + 2) x 2 = 10 |

The palletiser ranks highest because it stops the line and fails often. The compressor is close behind. The office HVAC is a run to failure candidate.

## Step 5: turn the ranking into a strategy

Split the list into bands and give each a different level of care.

| Band | Share of assets | Strategy |
|---|---|---|
| A: critical | Top 10 to 20% | Full failure mode review, condition monitoring, critical spares held, detailed PMs |
| B: important | Next 30% | Standard PMs, basic condition checks, spares reviewed |
| C: low | The rest | Minimal PM, run to failure where safe and cheap |

## Step 6: use it everywhere

- **Work order priority:** a breakdown on an A asset jumps the queue.
- **Spares:** hold critical spares for A assets with long lead times.
- **Condition monitoring:** start routes on A assets. See [condition monitoring for small plants: where to start](/condition-monitoring-where-to-start/).
- **PM effort:** rebalance hours from C assets to A assets.

Review the ranking every year, and whenever an asset is added, removed or changes duty.

## Check where your PM program stands

The [free PM program self-check (3 minutes)](https://www.ridgwayresilience.com/pm-self-check) shows where your PM program is strong and where it leaks effort.

## Template

Our [PM Schedule Builder](https://ridgwayresilience.gumroad.com/l/okrkkw) includes a criticality sheet that uses this scoring and feeds the result into PM frequencies and labour loading.

## Summary

- Score assets 1 to 5 on safety, production, repair and frequency, as a group.
- Weight safety and multiply by frequency.
- Band the result A, B, C and give each band a different maintenance strategy.
- Use the ranking for work order priority, spares, condition monitoring and PM effort.
