# r2_fl18_accountability_cluster__w21

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 21 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; half-life 63 sessions, cut at 252 (a tighter pairing: fewer chance coincidences).

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -402% / 34% / -100% |
| rank IC (1 session ahead), mean | -0.0041 |
| IC information ratio, annualised | -0.64 |
| IC t-stat (Newey-West, 10 lags) | -2.13 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0108 / -3.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.04% / 0.98% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.23 |
| residual Sharpe after momentum and reversal | 0.39 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.23 |
| rank IC x 100 | -0.41 | 0.07 |
| IC t-stat | -2.13 | 0.60 |
| P&L t-stat, gross, unsmoothed | 1.30 | 0.70 |
| Sharpe, gross, best-net half-life | 0.41 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.06 |
| best-net half-life | 0 | 0 |
| style R² | 0.05 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.39** | 0.05 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.41 | 0.39 | 0.05 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.06 | -0.12 | 0.11 | -0.07 | -0.11 | 0.04 | -0.00 | 0.01 | 0.15 | -0.02 | -0.01 | 0.02 | -0.00 | -0.02 | 0.05 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.41 | 0.35% | 0.44% | 3.5% |
| 2 | 0.11 | 0.35 | 0.28% | 0.38% | 3.0% |
| 5 | 0.07 | 0.31 | 0.17% | 0.36% | 2.9% |
| 10 | 0.02 | 0.25 | 0.04% | 0.35% | 2.7% |
| 20 | -0.04 | 0.20 | -0.10% | 0.33% | 2.6% |
| 40 | -0.10 | 0.14 | -0.25% | 0.32% | 2.5% |
| 60 | -0.13 | 0.11 | -0.30% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.41 | -0.41 | -0.40 | -0.42 | -0.43 | -0.42 | -0.41 | -0.40 | -0.41 | -0.38 | -0.40 | -0.38 | -0.38 | -0.37 | -0.38 | -0.38 | -0.39 | -0.41 | -0.39 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.88 | -1.45 | -1.82 | -1.45 | -1.82 | -1.45 | -1.82 |
| 2013 | -0.12 | 1.10 | 0.73 | 1.10 | 0.73 | 1.10 | 0.73 |
| 2014 | -0.76 | 0.68 | 0.34 | 0.68 | 0.34 | 0.68 | 0.34 |
| 2015 | -0.34 | 1.73 | 1.41 | 1.73 | 1.41 | 1.73 | 1.41 |
| 2016 | -0.14 | 0.01 | -0.29 | 0.01 | -0.29 | 0.01 | -0.29 |
| 2017 | -0.32 | -1.22 | -1.52 | -1.22 | -1.52 | -1.22 | -1.52 |
| 2018 | 0.42 | 2.38 | 2.12 | 2.38 | 2.12 | 2.38 | 2.12 |
| 2019 | -0.31 | -0.18 | -0.46 | -0.18 | -0.46 | -0.18 | -0.46 |
| 2020 | -0.19 | 0.09 | -0.13 | 0.09 | -0.13 | 0.09 | -0.13 |
| 2021 | -1.50 | 0.66 | 0.45 | 0.66 | 0.45 | 0.66 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: -402% of the gross P&L (34% of the absolute contributions); top 10 names: -100%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.92% against 1.05%).
- Against the market: long side 0.04% a year (Sharpe 0.02), short side 0.98% (Sharpe 0.30; positive = its names lagged the market); long share 4%. Raw: long 7.91%, short -6.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 0.84% | 0.48 | 0.40 |
| mid | 41% | 0.43% | 0.26 | 0.33 |
| high | -21% | -0.23% | -0.16 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.238% | -22.7% | 547 |
| PTC@2004-01-02 | PAR | -0.211% | -20.1% | 442 |
| CWEI@2004-01-02 |  | -0.206% | -19.7% | 1340 |
| MARA@2014-07-28 | MARA | -0.188% | -18.0% | 251 |
| TEN@2004-01-02 | TEN | 0.175% | 16.7% | 2181 |
| APPY@2007-08-28 | RIOT | 0.174% | 16.6% | 439 |
| NVAX@2004-01-02 | NVAX | -0.151% | -14.4% | 985 |
| ANF@2004-01-02 | ANF | -0.151% | -14.4% | 2517 |
| FD@2004-01-02 | M | -0.134% | -12.8% | 2496 |
| UIS@2004-01-02 | UIS | -0.119% | -11.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00563 | 170.8% | -0.9618% | -9.2% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01067 | 64.9% | -0.6924% | -6.6% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.01101 | 59.9% | -0.6591% | -6.3% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00704 | 76.2% | -0.5362% | -5.1% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.00829 | -64.1% | 0.5312% | 5.1% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01033 | 46.8% | -0.4833% | -4.6% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.01003 | 45.2% | -0.4534% | -4.3% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.00931 | -48.0% | 0.4470% | 4.3% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.00943 | 42.4% | -0.3999% | -3.8% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | -0.00622 | 61.9% | -0.3848% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.26 | -0.54 |

## Trials

Trials in this window, every evaluation counted: **13,372**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
