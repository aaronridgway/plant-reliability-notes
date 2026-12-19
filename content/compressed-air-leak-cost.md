---
title: How much are compressed air leaks costing you? A simple way to work it out
description: Estimate the cost of compressed air leaks from a drawdown test or leak survey, with a worked example, and how to run a leak program that stays fixed.
date: 2026-12-19
---

Compressed air is one of the most expensive utilities in a plant per unit of useful energy, and leaks are the easiest saving in it. Energy agencies commonly cite leaks at 20% to 30% of compressor output in plants without a leak program. Most sites never measure theirs, so the cost stays invisible.

Here's how to put a dollar figure on it.

## Method 1: the drawdown or load test (whole system)

Do this when production is stopped but the compressors are running, such as a weekend or shutdown.

1. Make sure no production equipment is using air.
2. Watch the compressor for 15 to 30 minutes. Record how long it spends loaded versus unloaded across several cycles.
3. Leak percentage = Loaded time / (Loaded time + Unloaded time).

If the compressor is loaded 40% of the time with nothing running, about 40% of its capacity is going out through leaks (and any open blow-offs).

**Leak flow** = Compressor rated flow x Leak percentage.

## Method 2: leak survey (leak by leak)

Walk the system with an ultrasonic leak detector, tag every leak, and estimate each one's flow from the detector reading or the manufacturer's tables. This is slower but gives you a repair list, not just a number.

## Turning flow into dollars

**Annual cost** = Leak flow (L/s) x Specific power (kW per L/s) x Hours the system is pressurised per year x Electricity price ($/kWh)

Specific power depends on your compressor. Check the data sheet or the CAGI data sheet if available. As a rough guide, a typical industrial screw compressor needs somewhere around 0.3 to 0.4 kW for every L/s of free air delivered at about 7 bar.

## Worked example

- Compressor rated flow: 100 L/s
- Drawdown test: loaded 35% of the time with no production running, so leak flow is 35 L/s
- Specific power: 0.35 kW per L/s (from the data sheet)
- System pressurised: 6,000 hours a year
- Electricity: $0.25 per kWh

Annual cost = 35 x 0.35 x 6,000 x 0.25 = **$18,375 a year**

Fixing even half of that typically costs a few hundred dollars in fittings, hoses and labour. These are assumptions for illustration. Use your own numbers.

## Where leaks usually are

- Quick connect couplings and push-in fittings
- Hoses, especially near moving equipment
- Filter, regulator and lubricator units
- Condensate drains stuck open
- Pneumatic cylinders and valves with worn seals
- Threaded joints on old pipework
- Disconnected equipment left with the supply on

## Run a program, not a one-off

Leaks come back. A one-off survey without a follow-up program usually loses most of its savings within a year or two.

1. **Survey quarterly** with an ultrasonic detector. It works with background noise, unlike listening or soapy water.
2. **Tag every leak** with a numbered tag and raise a work order for each.
3. **Fix the cheap ones on the spot**, the rest within two weeks.
4. **Repeat the drawdown test** every quarter and trend the leak percentage.
5. **Lower system pressure** once leaks are down. Leak flow rises with pressure, so every bar you can drop reduces both leak losses and compressor energy.

## Equipment

An ultrasonic leak detector is the one tool you need. Basic handheld units are affordable; higher-end units add leak size estimation and reporting. These are affiliate links to Amazon AU search results, not endorsements of a specific model:

- [Ultrasonic leak detectors](https://www.amazon.com.au/s?k=ultrasonic+leak+detector&tag=plantreliabil-22)
- [Leak tags](https://www.amazon.com.au/s?k=air+leak+tags&tag=plantreliabil-22)

Ultrasound also finds early bearing faults. See [condition monitoring for small plants](/condition-monitoring-where-to-start/).

## Summary

- Measure leaks with a drawdown test when production is stopped.
- Cost = leak flow x specific power x hours x electricity price.
- Survey quarterly with an ultrasonic detector, tag and fix, and trend the result.
- Lower the pressure once leaks are under control.
