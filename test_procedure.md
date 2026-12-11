# Performance and Quality Test Procedure: Indoor Heater (Gen 2 Concept)

Draft procedure to check the Gen 2 requirements in `next_gen_spec.md`. Run every test on 3 production-representative units. A unit passes only if all 3 pass.

## Setup
- Test room: about 150 sq ft, 8 ft ceiling, doors closed, starting at 60 F (plus or minus 2 F)
- Thermometers: 4 calibrated sensors at 3 ft height, one in each quadrant, logging every 30 seconds
- Sound level meter (A-weighted) at 1 m from the front, room background below 30 dBA
- Mains power at 120V, measured with a power meter

## Performance tests

| ID | Test | Method | Pass criteria | Requirement |
|---|---|---|---|---|
| P1 | Heat output | Run on highest heat for 30 minutes; log watts | 1500W plus or minus 5% | 1 |
| P2 | Room heat-up | From 60 F, run highest heat; average the 4 sensors | Average rise of 5 F or more in 15 minutes | 2 |
| P3 | Temperature hold | Set 70 F; run 2 hours | Room holds 70 F plus or minus 2 F after reaching it | 3 |
| P4 | Noise by setting | Measure dBA at 1 m for every fan speed and heat mode | Sleep mode 40 dBA or lower; publish the full table | 6 |
| P5 | Cooling unchanged | Repeat the Gen 1 cooling airflow test | No worse than Gen 1 | 10 |

## Quality and safety tests

| ID | Test | Method | Pass criteria | Requirement |
|---|---|---|---|---|
| Q1 | Odor | Fresh unit out of the box; run heat for 60 minutes; panel of 5 people rates odor 0 to 3 every 15 minutes | Average 1 or lower at every check | 5 |
| Q2 | Surface temperature | Thermocouple on housing, grille, and handle after 2 hours on high | Within the touch-temperature limits of the applicable safety standard | 8 |
| Q3 | Tip-over switch | Tip the running unit 45 degrees in 4 directions | Heat cuts within 2 seconds every time | 8 |
| Q4 | Overheat cutoff | Block the intake while on high | Unit shuts off before limits are exceeded and does not auto-restart unsafely | 8 |
| Q5 | Durability | Cycle heat on and off 5,000 times; run pivot and oscillation for 500 hours | No failures; heat output within 5% of start | 9 |
| Q6 | Transport drop | Packaged drop test from standard heights | No damage; unit passes P1 and Q3 afterward | 7, 8 |

## Usability test (consumer-first)

| ID | Test | Method | Pass criteria | Requirement |
|---|---|---|---|---|
| U1 | First use | 10 first-time users, no manual: unbox, switch cool to heat, set 70 F | 8 of 10 finish in under 60 seconds | 4 |
| U2 | Carry | Same users carry the unit 30 feet and up 1 flight of stairs | 8 of 10 rate it easy or very easy | 7 |
| U3 | Night use | 5 users sleep with it on sleep mode for 3 nights | 4 of 5 report no sleep disturbance | 6 |

## Reporting
For each test, record the unit serial number, raw data, pass or fail, and photos of any failure. Failures go to the cross-functional team with a root cause and a fix owner before the next build.
