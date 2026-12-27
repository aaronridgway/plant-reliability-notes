---
title: How to set min and max levels for maintenance spare parts
description: A practical method for setting reorder points and max levels for maintenance spares, including critical insurance spares, with a worked example.
date: 2026-12-19
---

Most maintenance stores carry too much of the parts nobody uses and not enough of the ones that stop the plant. Usually the min and max levels were set once, by guess, years ago. Here's a simple method that works for a small plant without specialist software.

## Split your parts into three groups first

| Group | What it is | How to set levels |
|---|---|---|
| Regular use | Filters, belts, seals, bearings used every month or two | Min and max from usage and lead time |
| Critical insurance spares | Gearboxes, motors, pump assemblies for critical assets. Rarely used, failure stops the plant, long lead time | Hold 1 (sometimes 2) based on risk, not usage |
| Non-critical, slow moving | Everything else | Don't stock, or hold 1 if lead time is long. Review for disposal |

Use your [asset criticality ranking](/asset-criticality-ranking/) to decide which spares are critical.

## Regular use parts: the formulas

- **Usage during lead time** = Average monthly usage x Lead time in months
- **Safety stock** = extra cover for variation in usage and lead time
- **Min (reorder point)** = Usage during lead time + Safety stock
- **Max** = Min + Order quantity

A simple safety stock rule for small plants: **half of the usage during lead time**, rounded up. Raise it for parts with unreliable suppliers or spiky usage.

The order quantity is usually set by pack size, supplier minimums or price breaks. Without those, use roughly two to three months of usage.

## Worked example

V-belt for a conveyor drive:

- Usage over the last 12 months: 18, so 1.5 a month
- Supplier lead time: 2 weeks (0.5 months)
- Usage during lead time: 1.5 x 0.5 = 0.75
- Safety stock: half of 0.75, rounded up = 1
- Min: 0.75 + 1 = 1.75, rounded up to **2**
- Order quantity: supplier sells packs of 4
- Max: 2 + 4 = **6**

When stock falls to 2, order a pack of 4.

## Critical insurance spares

Usage-based formulas give zero for parts that fail once every few years. That's the wrong answer for a gearbox with a 16 week lead time on your bottleneck line.

Ask three questions:

1. If this part fails, what does the downtime cost while we wait for a replacement?
2. What's the lead time, and can it be expedited?
3. Is the part shared across several identical assets?

If downtime cost over the lead time is many times the part price, hold one. Where several identical assets share a part, one spare covers them all.

Look after insurance spares: rotate motor shafts, keep bearings dry, and record them in your CMMS against the assets they protect.

## Clean up the store

- Pull 24 months of issues from your CMMS. Anything with zero issues and no critical asset attached is a disposal candidate.
- Check for duplicates under different part numbers. They're common.
- Confirm every critical spare is actually on the shelf and in good condition. Surprises here are expensive.

## Review

Recalculate min and max for regular parts every six to twelve months, and whenever a lead time changes. A CMMS with inventory can apply the reorder points automatically. See [choosing a CMMS](/choosing-a-cmms-small-plant/).

## Template

Our [Critical Spares and Min/Max Calculator](https://ridgwayresilience.gumroad.com/l/critical-spares-min-max) is an Excel workbook for up to 400 parts. It sets min and max from usage, lead time, and a target service level, a fuller method than the simple rule above. It also marks each part as stock, insurance spare, or don't stock, and flags what to reorder. No macros.

## Summary

- Split parts into regular use, critical insurance and slow moving.
- Regular parts: Min = usage during lead time + safety stock. Max = Min + order quantity.
- Critical spares: decide on risk and lead time, not usage.
- Clean out dead stock and recheck critical spares regularly.
