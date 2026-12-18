# r2_fs90_fourteen_week_quarter__e5

As the main score, entry 5 sessions before the expected release.

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.59 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.60 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 86% / 59% / -22% |
| rank IC (1 session ahead), mean | -0.0034 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -1.13 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0707 / 2.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.17 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 3.80% |
| daily turnover | 12.0% |
| cost-model cost a year | 9.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.17% / 2.35% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 52% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.56 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.37 | 0.40 |
| residual Sharpe after momentum and reversal | 0.59 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.61 |
| rank IC x 100 | -0.34 | -0.07 |
| IC t-stat | -1.13 | -0.43 |
| P&L t-stat, gross, unsmoothed | 1.17 | 1.29 |
| Sharpe, gross, best-net half-life | 0.54 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.45 |
| best-net half-life | 5 | 5 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.54 | **0.59** | -0.02 | -0.16 | 0.00 |
| unsmoothed (h0) | 0.37 | 0.38 | -0.02 | -0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.03 | -0.02 | 0.03 | -0.01 | 0.00 | 0.00 | 0.08 | -0.01 | 0.01 | 0.02 | -0.01 | -0.01 | 0.00 | -0.02 | 0.02 | 0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.37 | 2.04% | 2.59% | 20.6% |
| 2 | 0.25 | 0.42 | 3.12% | 2.00% | 15.9% |
| 5 | 0.37 | 0.54 | 3.80% | 1.52% | 12.0% |
| 10 | 0.30 | 0.45 | 2.45% | 1.07% | 8.5% |
| 20 | 0.10 | 0.26 | 0.61% | 0.70% | 5.6% |
| 40 | -0.18 | -0.00 | -0.79% | 0.52% | 4.1% |
| 60 | -0.36 | -0.19 | -1.46% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.34 | -0.55 | -0.40 | -0.31 | -0.18 | -0.21 | -0.48 | -0.38 | -0.49 | -0.53 | -0.51 | -0.41 | -0.31 | -0.23 | -0.35 | -0.07 | -0.26 | -0.59 | -0.62 | -0.86 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 0.95 | 0.75 | 1.41 | 1.14 | 0.95 | 0.75 |
| 2013 | -0.46 | 1.69 | 1.47 | 0.50 | 0.20 | 1.69 | 1.47 |
| 2014 | -0.70 | -0.82 | -0.94 | -0.72 | -0.84 | -0.82 | -0.94 |
| 2015 | -0.34 | 1.32 | 1.13 | 0.98 | 0.74 | 1.32 | 1.13 |
| 2016 | 0.55 | 0.24 | 0.10 | 0.24 | 0.05 | 0.24 | 0.10 |
| 2017 | -1.38 | 1.12 | 0.89 | 0.43 | 0.18 | 1.12 | 0.89 |
| 2018 | -0.08 | 0.24 | 0.13 | 0.68 | 0.47 | 0.24 | 0.13 |
| 2019 | -0.84 | -1.48 | -1.67 | -1.80 | -2.01 | -1.48 | -1.67 |
| 2020 | 0.40 | 1.98 | 1.84 | 2.22 | 2.01 | 1.98 | 1.84 |
| 2021 | -0.45 | 0.68 | 0.43 | 1.02 | 0.72 | 0.68 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.54

- Top 1% of name-days: 86% of the gross P&L (59% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 5.91% against 5.51%).
- Against the market: long side 3.17% a year (Sharpe 0.44), short side 2.35% (Sharpe 0.28; positive = its names lagged the market); long share 57%. Raw: long 7.38%, short -1.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 2.07% | 0.31 | 0.23 |
| mid | 19% | 1.04% | 0.15 | 0.24 |
| high | 44% | 2.40% | 0.45 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 |  | -1.303% | -23.6% | 598 |
| DBRN@2004-01-02 | ASNA | -1.075% | -19.5% | 996 |
| BBY@2004-01-02 | BBY | -0.893% | -16.2% | 1939 |
| RI@2004-01-02 | RT | 0.722% | 13.1% | 859 |
| LIZ@2004-01-02 |  | 0.702% | 12.7% | 1133 |
| GMCR@2004-01-02 |  | 0.667% | 12.1% | 847 |
| NTAP@2004-01-02 | NTAP | -0.648% | -11.7% | 1939 |
| KORS@2011-12-15 | CPRI | 0.613% | 11.1% | 1764 |
| CAG@2004-01-02 | CAG | 0.566% | 10.3% | 1939 |
| SVU@2004-01-02 |  | -0.556% | -10.1% | 874 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.25340 | 47.2% | -11.9639% | -21.7% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.35086 | -29.9% | -10.4999% | -19.1% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26504 | 25.7% | 6.8089% | 12.4% |  |
| 2014-07-18 | RECN@2004-01-02 | RECN | 0.29528 | 15.3% | 4.5218% | 8.2% |  |
| 2021-07-27 | LW@2016-11-10 | LW | -0.32441 | -13.5% | 4.3877% | 8.0% |  |
| 2015-06-19 | CAG@2004-01-02 | CAG | 0.37422 | 10.9% | 4.0655% | 7.4% |  |
| 2016-08-18 | NTAP@2004-01-02 | NTAP | -0.22549 | 17.4% | -3.9314% | -7.1% |  |
| 2012-11-28 | GMCR@2004-01-02 | GMCR | 0.14050 | 27.3% | 3.8390% | 7.0% |  |
| 2012-12-12 | CENTA@2007-02-06 | CENTA | 0.24222 | -15.6% | -3.7815% | -6.9% |  |
| 2013-07-25 | RI@2004-01-02 | RT | -0.27545 | -13.7% | 3.7617% | 6.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: 102% of the gross P&L (64% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 5.44% against 4.76%).
- Against the market: long side 4.90% a year (Sharpe 0.61), short side -0.18% (Sharpe -0.02; positive = its names lagged the market); long share 104%. Raw: long 8.07%, short -3.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 2.59% | 0.28 | 0.16 |
| mid | 26% | 1.25% | 0.16 | 0.16 |
| high | 19% | 0.92% | 0.14 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 |  | -1.984% | -41.7% | 404 |
| SCS@2004-01-02 | SCS | 1.300% | 27.3% | 1295 |
| NTAP@2004-01-02 | NTAP | -1.080% | -22.7% | 1295 |
| SKY@2004-01-02 | SKY | 1.037% | 21.8% | 396 |
| DBRN@2004-01-02 | ASNA | -0.927% | -19.5% | 648 |
| MNK@2013-07-01 | MNK | 0.859% | 18.1% | 638 |
| DAKT@2004-01-02 | DAKT | 0.754% | 15.9% | 834 |
| LZB@2004-01-02 | LZB | -0.644% | -13.5% | 1295 |
| CAG@2004-01-02 | CAG | 0.618% | 13.0% | 1295 |
| DAR@2004-01-02 | DAR | -0.598% | -12.6% | 1295 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.37692 | 47.2% | -17.7957% | -37.4% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.35087 | -29.9% | -10.5002% | -22.1% |  |
| 2017-06-21 | LZB@2004-01-02 | LZB | -0.41235 | 22.1% | -9.1284% | -19.2% |  |
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.42966 | 18.9% | 8.1065% | 17.1% |  |
| 2016-08-18 | NTAP@2004-01-02 | NTAP | -0.40312 | 17.4% | -7.0284% | -14.8% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26553 | 25.7% | 6.8214% | 14.4% |  |
| 2015-08-25 | DAKT@2004-01-02 | DAKT | -0.29371 | -20.3% | 5.9540% | 12.5% |  |
| 2016-03-02 | DAR@2004-01-02 | DAR | -0.20090 | 25.9% | -5.2093% | -11.0% |  |
| 2020-03-19 | WSM@2004-01-02 | WSM | -0.20267 | 24.8% | -5.0238% | -10.6% |  |
| 2016-08-11 | EAT@2004-01-02 | EAT | 0.40518 | 12.2% | 4.9601% | 10.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.42 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **61,616**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
