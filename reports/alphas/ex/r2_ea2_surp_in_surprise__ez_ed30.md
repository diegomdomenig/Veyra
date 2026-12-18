# r2_ea2_surp_in_surprise__ez_ed30

EA2 DIAGNOSTIC (decision 2, not tradable): the usual surprise (__ez) on records last edited within 30 days of the release.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.72 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.88 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -9% / 13% / 9% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.80 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 0.65% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.44 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.10 | -0.03 |
| residual Sharpe after momentum and reversal | 0.72 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.53 |
| rank IC x 100 | 0.10 | 0.14 |
| IC t-stat | 1.80 | 2.03 |
| P&L t-stat, gross, unsmoothed | 0.32 | -0.09 |
| Sharpe, gross, best-net half-life | 0.78 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.78 | **0.72** | 0.08 | -0.01 | 0.06 |
| unsmoothed (h0) | 0.10 | 0.03 | 0.09 | -0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | -0.00 | 0.05 | -0.02 | 0.03 | 0.23 | 0.03 | 0.24 | 0.02 | -0.17 | -0.18 | 0.02 | -0.16 | 0.10 | 0.12 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.22 | 0.10 | -2.28% | 2.24% | 17.8% |
| 2 | -0.50 | 0.47 | -0.84% | 1.38% | 11.0% |
| 5 | -0.22 | 0.54 | -0.34% | 0.91% | 7.2% |
| 10 | 0.05 | 0.63 | 0.08% | 0.60% | 4.8% |
| 20 | 0.22 | 0.67 | 0.33% | 0.43% | 3.4% |
| 40 | 0.34 | 0.73 | 0.50% | 0.35% | 2.8% |
| 60 | 0.40 | 0.78 | 0.59% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.14 | 0.18 | 0.21 | 0.19 | 0.18 | 0.17 | 0.19 | 0.17 | 0.17 | 0.18 | 0.14 | 0.12 | 0.14 | 0.17 | 0.18 | 0.17 | 0.19 | 0.21 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 0.67 | 0.34 | 0.24 | -0.64 | 0.67 | 0.34 |
| 2013 | -0.11 | 0.69 | 0.27 | 1.05 | -0.72 | 0.69 | 0.27 |
| 2014 | -0.00 | 0.81 | 0.45 | 0.16 | -0.94 | 0.81 | 0.45 |
| 2015 | 0.36 | 2.17 | 1.80 | 1.67 | 0.36 | 2.17 | 1.80 |
| 2016 | -0.31 | -0.80 | -1.15 | -2.07 | -3.34 | -0.80 | -1.15 |
| 2017 | 0.24 | 0.88 | 0.49 | -0.24 | -1.80 | 0.88 | 0.49 |
| 2018 | 0.37 | 2.12 | 1.74 | -0.18 | -1.89 | 2.12 | 1.74 |
| 2019 | 0.16 | -0.36 | -0.77 | -0.71 | -2.34 | -0.36 | -0.77 |
| 2020 | 0.09 | -0.33 | -0.73 | -0.21 | -1.33 | -0.33 | -0.73 |
| 2021 | 0.22 | 2.10 | 1.73 | 1.08 | -0.24 | 2.10 | 1.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.78

- Top 1% of name-days: -9% of the gross P&L (13% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.25% against 1.15%).
- Against the market: long side 0.49% a year (Sharpe 0.49), short side 0.65% (Sharpe 0.61; positive = its names lagged the market); long share 43%. Raw: long 7.95%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.51% | 0.52 | 0.36 |
| mid | 63% | 0.72% | 0.70 | 0.33 |
| high | -7% | -0.08% | -0.11 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MMR@2004-01-02 |  | -0.065% | -5.7% | 237 |
| NITE@2004-01-02 | KCG | 0.064% | 5.6% | 32 |
| STMP@2004-01-02 |  | 0.055% | 4.8% | 2332 |
| AVAV@2007-01-23 | AVAV | 0.050% | 4.4% | 2379 |
| TQNT@2004-01-02 |  | -0.050% | -4.4% | 570 |
| MED@2004-01-02 | MED | 0.045% | 3.9% | 2373 |
| GTLS@2006-07-26 | GTLS | 0.043% | 3.7% | 2369 |
| YELP@2012-03-02 | YELP | -0.042% | -3.7% | 2226 |
| AMBA@2012-10-10 | AMBA | 0.041% | 3.6% | 2078 |
| CLB@2004-01-02 | CLB | -0.039% | -3.4% | 2379 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-27 | OCZ@2010-04-23 | OCZ | -0.01487 | 30.1% | -0.4481% | -3.9% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00703 | -62.8% | 0.4419% | 3.9% |  |
| 2012-07-20 | MMR@2004-01-02 | MMR | -0.16293 | 2.6% | -0.4291% | -3.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00440 | 87.0% | -0.3832% | -3.3% |  |
| 2012-07-20 | CLB@2004-01-02 | CLB | 0.09279 | -4.0% | -0.3721% | -3.2% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.00633 | 57.0% | -0.3604% | -3.1% |  |
| 2012-08-01 | NITE@2004-01-02 | KCG | -0.00841 | -32.8% | 0.2761% | 2.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00239 | 112.4% | -0.2689% | -2.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00145 | 172.2% | 0.2498% | 2.2% |  |
| 2012-07-24 | ALV@2004-01-02 | ALV | 0.05797 | -4.3% | -0.2468% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: 48% of the gross P&L (15% of the absolute contributions); top 10 names: -191%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.37% against 0.20%).
- Against the market: long side 0.69% a year (Sharpe 0.42), short side -0.51% (Sharpe -0.32; positive = its names lagged the market); long share 374%. Raw: long 8.16%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 0.17% | 0.14 | 0.35 |
| mid | -37% | -0.07% | -0.06 | 0.33 |
| high | 51% | 0.10% | 0.10 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CSIQ@2006-11-09 | CSIQ | 0.119% | 61.1% | 1391 |
| ATHN@2007-09-20 | ATHN | -0.090% | -46.0% | 1050 |
| BONT@2004-01-02 | BONT | -0.079% | -40.6% | 242 |
| TQNT@2004-01-02 | TQNT | -0.068% | -35.0% | 379 |
| MMR@2004-01-02 | MMR | -0.067% | -34.0% | 121 |
| AZZ@2004-01-02 | AZZ | -0.065% | -33.4% | 1308 |
| SINA@2004-01-02 | SINA | -0.063% | -32.0% | 1386 |
| SFIX@2017-11-17 | SFIX | 0.062% | 31.8% | 540 |
| THO@2004-01-02 | THO | -0.061% | -31.5% | 1108 |
| TZOO@2004-01-02 | TZOO | -0.061% | -31.0% | 282 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-27 | OCZ@2010-04-23 | OCZ | -0.01695 | 30.1% | -0.5110% | -26.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00258 | 172.2% | 0.4449% | 22.8% |  |
| 2012-07-20 | MMR@2004-01-02 | MMR | -0.16293 | 2.6% | -0.4291% | -22.0% |  |
| 2013-07-15 | CSIQ@2006-11-09 | CSIQ | 0.02000 | 20.6% | 0.4121% | 21.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00457 | 87.0% | -0.3979% | -20.4% |  |
| 2012-07-20 | CLB@2004-01-02 | CLB | 0.09279 | -4.0% | -0.3721% | -19.1% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00712 | 48.1% | 0.3428% | 17.6% |  |
| 2012-10-08 | PRGS@2004-01-02 | PRGS | 0.02433 | -13.8% | -0.3353% | -17.2% |  |
| 2013-01-23 | TDI@2004-01-02 | TWIN | 0.04235 | 7.4% | 0.3153% | 16.2% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00373 | 82.2% | -0.3064% | -15.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.13 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **22,486**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
