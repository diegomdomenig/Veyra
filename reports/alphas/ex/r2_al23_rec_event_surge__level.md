# r2_al23_rec_event_surge__level

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; control: x = -c (the class-weighted count of the trailing 6 months, no own rate).

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.70 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.81 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 13% / 10% |
| rank IC (1 session ahead), mean | 0.0077 |
| IC information ratio, annualised | 1.63 |
| IC t-stat (Newey-West, 10 lags) | 5.18 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0077 / 5.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.67 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.61 |
| Sharpe, net, traded one session later | 0.61 |
| Sharpe, net of the cost model ($100M) | 0.40 |
| annual return, net of 5 bps | 1.71% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.61% / 0.64% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.58.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.50 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.77 | 0.49 |
| residual Sharpe after momentum and reversal | 0.70 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.37 |
| rank IC x 100 | 0.77 | 0.02 |
| IC t-stat | 5.18 | 0.10 |
| P&L t-stat, gross, unsmoothed | 2.67 | 1.61 |
| Sharpe, gross, best-net half-life | 0.80 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.39 |
| best-net half-life | 5 | 2 |
| style R² | 0.12 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.80 | **0.70** | 0.18 | 0.02 | 0.09 |
| unsmoothed (h0) | 0.77 | 0.67 | 0.18 | 0.01 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | 0.09 | 0.07 | -0.05 | -0.03 | 0.28 | -0.04 | 0.20 | 0.04 | -0.15 | -0.16 | -0.06 | -0.15 | 0.13 | 0.12 | 0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.56 | 0.77 | 1.58% | 0.34% | 2.7% |
| 2 | 0.61 | 0.80 | 1.70% | 0.31% | 2.4% |
| 5 | 0.61 | 0.80 | 1.71% | 0.29% | 2.3% |
| 10 | 0.60 | 0.78 | 1.68% | 0.28% | 2.2% |
| 20 | 0.58 | 0.76 | 1.64% | 0.27% | 2.2% |
| 40 | 0.54 | 0.72 | 1.54% | 0.26% | 2.1% |
| 60 | 0.51 | 0.68 | 1.43% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.77 | 0.76 | 0.76 | 0.76 | 0.76 | 0.78 | 0.77 | 0.77 | 0.75 | 0.75 | 0.74 | 0.73 | 0.73 | 0.69 | 0.69 | 0.70 | 0.70 | 0.69 | 0.69 | 0.68 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.24 | 0.64 | 0.37 | 0.69 | 0.39 | 0.56 | 0.30 |
| 2014 | 0.90 | 0.73 | 0.45 | 0.59 | 0.29 | 0.73 | 0.46 |
| 2015 | 0.82 | 1.47 | 1.26 | 1.48 | 1.26 | 1.40 | 1.20 |
| 2016 | 0.71 | 0.73 | 0.53 | 0.51 | 0.30 | 0.83 | 0.63 |
| 2017 | 0.07 | -1.02 | -1.21 | -1.06 | -1.27 | -0.99 | -1.18 |
| 2018 | 1.13 | 1.45 | 1.26 | 1.48 | 1.27 | 1.41 | 1.22 |
| 2019 | 0.75 | 1.37 | 1.20 | 1.35 | 1.16 | 1.40 | 1.23 |
| 2020 | 0.97 | 1.50 | 1.32 | 1.58 | 1.38 | 1.44 | 1.26 |
| 2021 | 1.30 | 0.49 | 0.30 | 0.42 | 0.22 | 0.55 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.80

- Top 1% of name-days: 19% of the gross P&L (13% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.19% against 2.23%).
- Against the market: long side 1.58% a year (Sharpe 0.36), short side 0.67% (Sharpe 0.15; positive = its names lagged the market); long share 70%. Raw: long 8.47%, short -6.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.03% | -0.02 | 0.18 |
| mid | 69% | 1.53% | 0.85 | 0.22 |
| high | 33% | 0.73% | 0.41 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.312% | 14.0% | 1302 |
| AKN@2004-11-24 | AKRX | 0.227% | 10.2% | 1510 |
| ABT@2004-01-02 | ABT | -0.216% | -9.7% | 2266 |
| ABMD@2004-01-02 | ABMD | 0.214% | 9.6% | 2266 |
| MMSI@2004-01-02 | MMSI | -0.208% | -9.3% | 2266 |
| ALGN@2004-01-02 | ALGN | 0.207% | 9.3% | 1953 |
| DXCM@2005-04-14 | DXCM | 0.198% | 8.9% | 2266 |
| DHR@2004-01-02 | DHR | -0.169% | -7.6% | 2266 |
| HSP@2004-05-03 |  | -0.168% | -7.5% | 692 |
| CNMD@2004-01-02 | CNMD | -0.168% | -7.5% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.01659 | -60.0% | 0.9954% | 4.5% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01481 | -58.7% | 0.8693% | 3.9% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01479 | -51.5% | 0.7611% | 3.4% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01143 | -54.0% | 0.6174% | 2.8% |  |
| 2019-07-22 | LCI@2004-01-02 | LCI | -0.01446 | 40.8% | -0.5901% | -2.6% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01163 | 46.8% | -0.5442% | -2.4% |  |
| 2019-08-28 | LCI@2004-01-02 | LCI | -0.01421 | 34.3% | -0.4879% | -2.2% |  |
| 2015-02-05 | HSP@2004-05-03 | HSP | -0.01372 | 35.2% | -0.4836% | -2.2% |  |
| 2017-03-27 | IPXL@2004-01-02 | IPXL | -0.01247 | 37.3% | -0.4651% | -2.1% |  |
| 2020-03-19 | ITEK@2015-02-18 | RCKT | -0.01405 | 32.9% | -0.4617% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.77

- Top 1% of name-days: 20% of the gross P&L (13% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 2.12% against 2.15%).
- Against the market: long side 1.56% a year (Sharpe 0.35), short side 0.61% (Sharpe 0.13; positive = its names lagged the market); long share 72%. Raw: long 8.45%, short -6.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.02% | -0.02 | 0.18 |
| mid | 71% | 1.52% | 0.85 | 0.22 |
| high | 30% | 0.65% | 0.37 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.300% | 14.0% | 1302 |
| AKN@2004-11-24 | AKRX | 0.231% | 10.8% | 1510 |
| ABMD@2004-01-02 | ABMD | 0.220% | 10.3% | 2266 |
| MMSI@2004-01-02 | MMSI | -0.215% | -10.0% | 2266 |
| ABT@2004-01-02 | ABT | -0.215% | -10.0% | 2266 |
| ALGN@2004-01-02 | ALGN | 0.207% | 9.6% | 1953 |
| DXCM@2005-04-14 | DXCM | 0.180% | 8.4% | 2266 |
| CNMD@2004-01-02 | CNMD | -0.172% | -8.0% | 2266 |
| DHR@2004-01-02 | DHR | -0.168% | -7.8% | 2266 |
| HSP@2004-05-03 |  | -0.166% | -7.8% | 692 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.01662 | -60.0% | 0.9971% | 4.6% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01467 | -58.7% | 0.8613% | 4.0% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01475 | -51.5% | 0.7592% | 3.5% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01144 | -54.0% | 0.6178% | 2.9% |  |
| 2019-07-22 | LCI@2004-01-02 | LCI | -0.01445 | 40.8% | -0.5895% | -2.7% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01102 | 46.8% | -0.5159% | -2.4% |  |
| 2019-08-28 | LCI@2004-01-02 | LCI | -0.01426 | 34.3% | -0.4896% | -2.3% |  |
| 2015-02-05 | HSP@2004-05-03 | HSP | -0.01367 | 35.2% | -0.4820% | -2.2% |  |
| 2017-03-27 | IPXL@2004-01-02 | IPXL | -0.01245 | 37.3% | -0.4643% | -2.2% |  |
| 2020-03-19 | ITEK@2015-02-18 | RCKT | -0.01410 | 32.9% | -0.4633% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.09 | 0.98 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **77,534**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
