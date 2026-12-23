# Delivery delays by shift | Day 07

Which shift should an operations team investigate first? The answer depends on whether the goal is to reduce the number of late orders or improve reliability for each customer.

![Late rate and late order count by shift](delays.png)

**Afternoon** had 109 late deliveries out of 480 (22.7%). **Evening** had 83 out of 220 (37.7%). Afternoon had 26 more late orders despite a 15 percentage point lower rate.

For a volume target, investigate afternoon bottlenecks first. For consistency, examine evening dispatch times. With real data, compare distance, staffing and preparation time before changing schedules.

## Reproduce

From this directory with Python 3.10 or newer, run

```sh
python -m pip install "matplotlib>=3.6"
python analysis.py
```

The script generates orders.csv (unique ID, shift, delivery minutes), loads SQLite in memory, runs slots.sql and writes results.csv and delays.png. It checks each SQL count and percentage against independent Python calculations. The checks passed for 1,120 orders across four shifts.

## Assumptions and limits

AI-assisted learning project. All data is synthetic, with random seed 707. Shift volumes and mean delivery times are simulation inputs. Late means strictly over 30 minutes. Only completed deliveries are modeled. These results illustrate a measurement choice and cannot establish causes or describe an actual delivery service.
