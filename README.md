# Shark Indoor Heated: Competitive Analysis and Next-Gen Spec

A consumer-first product development exercise on SharkNinja's indoor heated category: how Shark's 2-in-1 and 3-in-1 heaters stack up against Dyson, De'Longhi, Vornado, and Lasko, where the white space is, and what a next-generation product should be.

**Built from public sources only** (retailer specs, published reviews, and customer reviews; see `sources.md`). No SharkNinja internal data. All targets are proposals to validate with consumer testing.

![White space map](charts/white_space_map.png)

## What I compared
6 products across 3 tiers: Shark's premium multi-function heaters (TurboBlade Cool + Heat TH202, Air Purifier 3-in-1 HC452), Dyson's premium 3-in-1 (Purifier Hot+Cool HP07), and 3 single-purpose heaters (Vornado VH200, De'Longhi ceramic tower, Lasko 22-in ceramic tower). See `data/competitive_matrix.csv`.

## Key findings

1. **Shark heats with less power than every competitor.** TurboBlade Cool + Heat runs at 1400W and the 3-in-1 at 1000W. Every other product here runs at 1500W, including heaters under 100 dollars. Reviewers notice: TechRadar wrote that the cooling is superb but the warming underwhelms.
2. **The premium experience has friction.** 3-in-1 owners report a plastic smell when heat first runs, controls that feel overly complicated, and no way to set a temperature in fan mode.
3. **Shark wins on design and versatility.** Reviewers praise the bladeless, pivoting design, quiet low settings, and responsiveness. That is the moat to protect.
4. **Warranty and weight trail the category.** Shark offers 2 years against 3 (Lasko, De'Longhi) and 5 (Vornado). TurboBlade weighs 19.84 lb against 4 to 10 lb for others.
5. **White space:** a premium 2-in-1 at 200 to 300 dollars with full 1500W heat, simple controls, and no new-product smell. Today buyers must choose between Shark's design and a cheap heater's heating power.

## Deliverables

| File | What it is |
|---|---|
| `data/competitive_matrix.csv` | Specs, prices, warranty, and features for 6 products |
| `data/review_themes.csv` | 16 consumer review themes with sentiment and source links |
| `analysis.py` | Builds the comparison and the white space map |
| `next_gen_spec.md` | Gen 2 concept spec: 10 requirements, each tied to consumer evidence |
| `test_procedure.md` | 14 performance, quality, safety, and usability tests with pass criteria |
| `sources.md` | Every source used |

## Run it
```bash
pip install pandas matplotlib
python analysis.py
```

## Limits
Prices change often (street prices are as found in December 2026). Review themes are a qualitative sample, not a full sentiment analysis. Dyson's price was not captured, so it is left off the chart. No physical testing was done; `test_procedure.md` is the plan for it.
