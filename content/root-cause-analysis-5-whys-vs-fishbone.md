---
title: "Root cause analysis for maintenance: 5 whys, fishbone or logic tree?"
description: When to use 5 whys, a fishbone (Ishikawa) diagram or a logic tree for maintenance failures, with an example, and how to make RCA actions actually stick.
date: 2026-12-21
---

Most maintenance RCAs end with "bearing failed, replaced bearing" or "operator error, retrained operator". Neither stops the next failure. Picking the right method for the size of the problem, and finishing with actions that change something, makes the difference.

## Which method when

| Method | Best for | Time needed | Watch out for |
|---|---|---|---|
| 5 whys | Simple, single-cause failures; quick team reviews | 15 to 30 minutes | Follows one path and stops at the first plausible answer |
| Fishbone (Ishikawa) | Problems with several possible contributing causes; brainstorming with a group | 1 to 2 hours | Produces a list of possible causes, not proof |
| Logic tree (cause and effect tree) | Costly or repeat failures; anything with safety consequences | Several hours plus evidence gathering | Needs a facilitator and real evidence |

A sensible rule: use 5 whys for any breakdown on a critical asset, and step up to a logic tree when the failure costs more than a set threshold or happens a second time.

## 5 whys: an example

A conveyor gearbox failed.

1. **Why did the gearbox fail?** The output bearing seized.
2. **Why did the bearing seize?** It ran without enough lubricant.
3. **Why was there not enough lubricant?** The oil level was low and nobody noticed.
4. **Why did nobody notice?** The sight glass is behind a guard and isn't on any PM.
5. **Why isn't it on a PM?** The gearbox was installed in a line upgrade and never added to the CMMS PM schedule.

The fix isn't "replace bearing". It's: add the gearbox to the PM schedule, fit a remote sight glass or breather with a level indicator, and check the rest of the upgrade's assets for the same gap.

### Making 5 whys work

- Ask "why" about the physical cause first, then the human, then the system.
- Back each answer with evidence: the failed part, the work order history, a photo.
- Stop when you reach something you can change in your system (a process, a standard, a design), not at a person.

## Fishbone: when there are many suspects

Draw the problem at the head of the fish and use bones for categories. Common maintenance categories are **Machine, Method, Materials, People, Measurement and Environment**. Brainstorm causes under each, then test the likely ones against evidence. The fishbone organises the thinking; it doesn't prove anything on its own.

## Logic trees: for the expensive ones

A logic tree starts from the failure event and branches into every way it could have happened, then rules branches in or out with evidence. It's the method of choice for repeat or high consequence failures because it doesn't stop at the first plausible story. Robert Latino's *Root Cause Analysis: Improving Performance for Bottom-Line Results* is a solid guide to the approach ([find it on Amazon AU](https://www.amazon.com.au/s?k=root+cause+analysis+improving+performance+for+bottom+line+results&tag=plantreliabil-22), affiliate link).

## Make the actions stick

- **Every RCA ends with actions that have an owner and a date.** Put them in the CMMS as work orders so they're tracked.
- **Prefer actions that change the system:** a PM added, a design change, a standard updated. Retraining alone rarely stops a repeat.
- **Check effectiveness.** Thirty to ninety days later, has the failure recurred? Close the RCA only when it hasn't.
- **Share the lesson** across identical assets. One gearbox found without a PM usually means others are missing too.

## Where to get the data

Good RCA depends on good failure history: failure codes, downtime, parts used and what was found on teardown. If your work orders don't capture that, fix it first. See [MTBF and MTTR](/mtbf-mttr-how-to-calculate/) and [choosing a CMMS](/choosing-a-cmms-small-plant/).

## Summary

- 5 whys for simple breakdowns, fishbone for many possible causes, logic trees for costly or repeat failures.
- Back every step with evidence and stop at a system cause, not a person.
- Finish with owned, dated actions in the CMMS, and check they worked.
