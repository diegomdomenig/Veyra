# r2_in35_no_sell_into_strength__fb

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.5 (industry-relative log return over sigma63 sqrt(63)); (iii) [replaced by the catalogue's fallback: (ii) has held for at least 30 sessions] the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; (iv) no such sale known in the last 40 sessions; score +1 while all hold, for at most 40 sessions of a run, 0 elsewhere.

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.20 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.23 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 475% / 27% / 284% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 0.24 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0183 / 0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.21 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 0.4% |
| cost-model cost a year | 0.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / 0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | -0.16 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.06 | -0.34 |
| residual Sharpe after momentum and reversal | 0.20 | -0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | -0.17 |
| rank IC x 100 | 0.29 | -1.90 |
| IC t-stat | 0.24 | -1.92 |
| P&L t-stat, gross, unsmoothed | 0.21 | -1.04 |
| Sharpe, gross, best-net half-life | 0.25 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | -0.20 |
| best-net half-life | 20 | 40 |
| style R² | 0.09 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.25 | **0.20** | 0.03 | -0.00 | 0.05 |
| unsmoothed (h0) | 0.06 | 0.04 | 0.01 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.16 | -0.05 | 0.13 | -0.08 | -0.04 | 0.18 | 0.04 | 0.05 | 0.10 | -0.09 | -0.11 | -0.09 | -0.10 | 0.08 | 0.09 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.06 | -0.05% | 0.07% | 0.5% |
| 2 | -0.39 | -0.28 | -0.18% | 0.05% | 0.4% |
| 5 | -0.25 | -0.16 | -0.13% | 0.04% | 0.3% |
| 10 | -0.12 | -0.02 | -0.07% | 0.04% | 0.4% |
| 20 | 0.15 | 0.25 | 0.10% | 0.05% | 0.4% |
| 40 | 0.03 | 0.14 | 0.02% | 0.06% | 0.5% |
| 60 | -0.12 | -0.01 | -0.11% | 0.07% | 0.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.56 | 0.58 | 0.28 | 0.59 | -0.08 | -0.53 | -0.45 | 0.27 | 0.10 | 0.19 | -0.15 | -0.27 | -0.04 | 0.46 | 1.47 | 1.48 | 1.67 | 1.65 | 1.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | -1.35 | 1.41 | 1.15 | 1.18 | 0.76 | 1.41 | 1.15 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2019 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2020 | 1.57 | -0.00 | -0.20 | -0.82 | -1.14 | -0.00 | -0.20 |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.25

- Top 1% of name-days: 475% of the gross P&L (27% of the absolute contributions); top 10 names: 284%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.14% against 0.16%).
- Against the market: long side 0.02% a year (Sharpe 0.03), short side 0.15% (Sharpe 0.34; positive = its names lagged the market); long share 11%. Raw: long 1.58%, short -1.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 0.12% | 0.28 | 0.01 |
| mid | 87% | 0.14% | 0.39 | 0.01 |
| high | -61% | -0.10% | -0.23 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HPY@2005-08-11 | HPY | 0.079% | 49.9% | 62 |
| FLWS@2004-01-02 | FLWS | 0.075% | 47.2% | 67 |
| ALEX@2004-01-02 | MATX | 0.048% | 30.2% | 129 |
| QDEL@2004-01-02 | QDEL | 0.045% | 28.2% | 129 |
| VRSN@2004-01-02 | VRSN | 0.042% | 26.5% | 129 |
| TYL@2004-01-02 | TYL | 0.041% | 26.2% | 129 |
| NYT@2004-01-02 | NYT | 0.039% | 24.7% | 129 |
| ATVI@2004-01-02 | ATVI | 0.029% | 18.1% | 129 |
| PXD@2004-01-02 | PXD | 0.028% | 17.8% | 129 |
| TSS@2004-01-02 | TSS | 0.024% | 15.4% | 62 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-07-10 | ALEX@2004-01-02 | MATX | 0.01092 | 33.4% | 0.3645% | 23.1% |  |
| 2020-05-11 | QDEL@2004-01-02 | QDEL | 0.00882 | 31.7% | 0.2799% | 17.7% |  |
| 2015-10-01 | TYL@2004-01-02 | TYL | 0.02148 | 10.1% | 0.2169% | 13.7% |  |
| 2015-12-16 | HPY@2005-08-11 | HPY | 0.01763 | 11.6% | 0.2045% | 13.0% |  |
| 2015-12-10 | HPY@2005-08-11 | HPY | 0.01751 | 8.9% | 0.1563% | 9.9% |  |
| 2020-05-18 | PXD@2004-01-02 | PXD | 0.01167 | 12.7% | 0.1482% | 9.4% |  |
| 2020-04-27 | FLWS@2004-01-02 | FLWS | 0.01558 | 8.9% | 0.1391% | 8.8% |  |
| 2020-05-18 | BRC@2004-01-02 | BRC | 0.01065 | 13.0% | 0.1379% | 8.7% |  |
| 2015-10-30 | HPY@2005-08-11 | HPY | 0.01705 | 7.9% | 0.1339% | 8.5% |  |
| 2015-10-29 | AF@2004-01-02 | AF | 0.01707 | -7.7% | -0.1307% | -8.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: 2777% of the gross P&L (31% of the absolute contributions); top 10 names: 1309%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.02% against 0.02%).
- Against the market: long side -0.02% a year (Sharpe -0.05), short side 0.05% (Sharpe 0.20; positive = its names lagged the market); long share -77%. Raw: long 1.26%, short -1.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 236% | 0.06% | 0.21 | 0.01 |
| mid | 273% | 0.07% | 0.24 | 0.01 |
| high | -409% | -0.10% | -0.38 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLWS@2004-01-02 | FLWS | 0.047% | 188.6% | 27 |
| HPY@2005-08-11 | HPY | 0.036% | 147.1% | 21 |
| TYL@2004-01-02 | TYL | 0.034% | 137.4% | 48 |
| QDEL@2004-01-02 | QDEL | 0.034% | 137.0% | 48 |
| TSS@2004-01-02 | TSS | 0.034% | 135.9% | 21 |
| BRC@2004-01-02 | BRC | 0.031% | 124.7% | 48 |
| RRR@2004-01-02 | CHE | 0.031% | 123.5% | 48 |
| ARGN@2004-01-02 | THRM | 0.028% | 114.0% | 48 |
| VRSN@2004-01-02 | VRSN | 0.028% | 112.5% | 48 |
| NYT@2004-01-02 | NYT | 0.022% | 88.6% | 48 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-11 | QDEL@2004-01-02 | QDEL | 0.00990 | 31.7% | 0.3143% | 127.3% |  |
| 2015-10-23 | RRR@2004-01-02 | CHE | 0.01493 | 16.5% | 0.2459% | 99.7% |  |
| 2015-10-01 | TYL@2004-01-02 | TYL | 0.02148 | 10.1% | 0.2169% | 87.9% |  |
| 2015-10-30 | HPY@2005-08-11 | HPY | 0.02320 | 7.9% | 0.1823% | 73.9% |  |
| 2015-10-29 | AF@2004-01-02 | AF | 0.02159 | -7.7% | -0.1653% | -67.0% |  |
| 2015-10-30 | FIX@2004-01-02 | FIX | 0.02019 | 7.1% | 0.1443% | 58.5% |  |
| 2020-05-18 | PXD@2004-01-02 | PXD | 0.01091 | 12.7% | 0.1386% | 56.1% |  |
| 2020-05-12 | QDEL@2004-01-02 | QDEL | 0.01044 | -12.6% | -0.1321% | -53.5% |  |
| 2020-05-18 | BRC@2004-01-02 | BRC | 0.00997 | 13.0% | 0.1291% | 52.3% |  |
| 2015-10-28 | STRA@2004-01-02 | STRA | 0.01494 | -8.3% | -0.1234% | -50.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.72 | 0.98 |

## Trials

Trials in this window, every evaluation counted: **73,341**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
