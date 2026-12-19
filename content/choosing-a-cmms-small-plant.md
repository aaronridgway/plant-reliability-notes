---
title: Choosing a CMMS for a small or mid-sized plant: a practical checklist
description: How to pick a CMMS that your technicians will actually use. Requirements, a scoring checklist, trial plan and the vendors worth shortlisting.
date: 2026-12-19
---

Most CMMS projects don't fail because the software was wrong. They fail because nobody enters work orders after month three. When you're choosing a system for a plant with one to twenty maintainers, the question isn't "which has the most features", it's "which one will my crew use on a phone, with greasy hands, at 2 am".

This is the checklist I'd use to pick one.

## Step 1: write down what you actually need

Before you look at a single demo, write a one page requirements list. Keep it short. For most small plants it looks like this:

| Need | Why it matters | Must have or nice to have |
|---|---|---|
| Work orders from a phone, including photos | If techs can't close jobs on the floor, they won't close them | Must have |
| Preventive maintenance schedules by calendar and by meter | Your PM program lives here | Must have |
| Asset register with parent and child hierarchy | Needed for any failure history by asset | Must have |
| Work requests from operators without a paid licence | Stops requests arriving by text message | Must have |
| Spare parts with min and max levels | Most small plants run out of the same 20 parts | Must have |
| Failure codes (problem, cause, remedy) | Without them you can't do any reliability analysis later | Must have |
| Data export to Excel or CSV | You own your data, and you'll want to analyse it | Must have |
| Meter readings and condition monitoring integrations | Useful once the basics are running | Nice to have |
| Purchasing and invoicing | Often duplicated by your ERP | Nice to have |
| ERP integration | Expensive, only worth it at scale | Nice to have |

If a vendor can't do every "must have" in the standard plan, cross it off.

## Step 2: shortlist three

These are the systems most often shortlisted by small and mid-sized plants. All offer a free trial or demo, so you can test them against your own list rather than relying on anyone's review, including this one.

| System | Known for | Worth a look if |
|---|---|---|
| [Limble CMMS](https://limblecmms.com/) | Simple, mobile-first interface and quick setup | You want the crew productive within weeks and have no dedicated CMMS admin |
| [UpKeep](https://upkeep.com/) | Mobile-first work orders and asset tracking | Most of your work is reactive today and you want to get it logged first |
| [MaintainX](https://www.getmaintainx.com/) | Work orders, checklists and team messaging in one app | You run lots of procedure-based inspections and want digital checklists |
| [Fiix](https://fiixsoftware.com/) (Rockwell Automation) | Broad feature set and links into the Rockwell ecosystem | You're already a Rockwell site and plan to connect PLC data later |
| [eMaint](https://www.emaint.com/) (Fluke Reliability) | Configurable, with condition monitoring links to Fluke tools | You're building a condition-based program and use Fluke hardware |

Pricing changes often and most vendors price per user per month with feature tiers, so check their current pricing pages. Watch for the features in your "must have" list that only appear in the upper tiers. That's where the real cost sits.

## Step 3: run a two week trial properly

A sales demo shows you the best path through the software. A trial shows you yours. Here's a trial plan that takes about four hours of setup:

1. **Load 20 real assets**, including one with child components (a conveyor with motor, gearbox and drive).
2. **Load five real PMs**, with at least one meter-based schedule.
3. **Give two technicians and one operator logins.** Choose your most sceptical tech on purpose.
4. **Run every reactive job through it for two weeks.** No paper.
5. **At the end, try to export everything** to a spreadsheet: assets, work order history and parts usage.

Then ask the three people who used it: "Would you keep using this if I didn't make you?" Their answer matters more than any feature comparison.

## Step 4: score it

Score each system 1 to 5 against these, and weight them. Mobile usability should carry the most weight.

| Criterion | Weight |
|---|---|
| Technicians can create, update and close a work order on a phone in under a minute | 30% |
| PM scheduling (calendar and meter) works the way your plant works | 20% |
| Operators can raise requests easily | 15% |
| Reporting and data export | 15% |
| Parts and inventory | 10% |
| Total cost over three years, including the tier you actually need | 10% |

## Mistakes to avoid

- **Buying for the reliability program you'll have in three years.** Buy for the one you have now and check the system can grow.
- **Loading your entire asset register before go live.** Start with your critical assets. Add the rest as work orders touch them.
- **Skipping failure codes.** Set up a short list (10 to 15 problem codes) from day one. Retrofitting them to two years of history is miserable.
- **Letting the migration become the project.** Old paper history rarely justifies the effort of loading it.

## Before you go live

Not sure your PM program is ready to load? Take the [free PM program self-check (3 minutes)](https://www.ridgwayresilience.com/pm-self-check) first.

Your CMMS is only as good as the PM program you load into it. If your PM schedule is a mix of OEM manuals and "we've always done it", sort that out first. Our [PM Schedule Builder](https://ridgwayresilience.gumroad.com/l/okrkkw) is an Excel workbook that structures tasks by asset, frequency and trade, balances labour hours across weeks, and exports in a layout most CMMS imports accept.

## Summary

- Write a one page requirements list and kill any vendor that can't meet the must haves in its standard plan.
- Shortlist three and run a real two week trial with your own assets and your most sceptical technician.
- Weight mobile usability above everything else.
- Clean up your PM program before you load it.
