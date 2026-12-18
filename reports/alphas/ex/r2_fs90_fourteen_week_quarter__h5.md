# r2_fs90_fourteen_week_quarter__h5

As the main score, held 5 more sessions from the release.

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.52 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.56 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 58% / -20% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.10 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0304 / 2.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.00 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 2.63% |
| daily turnover | 10.6% |
| cost-model cost a year | 7.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.66% / 1.56% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.46 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.31 | 0.30 |
| residual Sharpe after momentum and reversal | 0.52 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.52 |
| rank IC x 100 | -0.03 | -0.07 |
| IC t-stat | -0.10 | -0.49 |
| P&L t-stat, gross, unsmoothed | 1.00 | 0.99 |
| Sharpe, gross, best-net half-life | 0.47 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.35 |
| best-net half-life | 5 | 10 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.47 | **0.52** | -0.05 | -0.12 | 0.00 |
| unsmoothed (h0) | 0.31 | 0.34 | -0.05 | -0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.02 | -0.01 | 0.02 | 0.00 | -0.01 | -0.01 | 0.07 | -0.01 | -0.00 | 0.02 | -0.01 | 0.00 | 0.00 | -0.05 | 0.01 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.31 | 1.04% | 2.40% | 19.1% |
| 2 | 0.22 | 0.41 | 2.40% | 1.79% | 14.2% |
| 5 | 0.30 | 0.47 | 2.63% | 1.34% | 10.6% |
| 10 | 0.24 | 0.41 | 1.72% | 0.98% | 7.8% |
| 20 | -0.07 | 0.12 | -0.36% | 0.69% | 5.5% |
| 40 | -0.40 | -0.21 | -1.60% | 0.50% | 4.0% |
| 60 | -0.51 | -0.33 | -1.92% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.05 | -0.16 | -0.21 | -0.15 | -0.32 | -0.40 | -0.33 | -0.31 | -0.31 | -0.42 | -0.40 | -0.36 | -0.48 | -0.52 | -0.40 | -0.15 | -0.15 | -0.36 | -0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | 1.73 | 1.48 | 1.57 | 1.25 | 1.73 | 1.48 |
| 2013 | -0.45 | 1.23 | 1.00 | 0.65 | 0.31 | 1.23 | 1.00 |
| 2014 | 0.07 | -1.13 | -1.24 | -1.26 | -1.38 | -1.13 | -1.24 |
| 2015 | 0.81 | 1.65 | 1.42 | 1.46 | 1.16 | 1.65 | 1.42 |
| 2016 | 0.71 | 0.37 | 0.14 | -0.04 | -0.26 | 0.37 | 0.14 |
| 2017 | 0.24 | 1.14 | 0.89 | 0.57 | 0.25 | 1.14 | 0.89 |
| 2018 | 0.46 | 0.76 | 0.65 | 0.26 | 0.08 | 0.76 | 0.65 |
| 2019 | -0.84 | -0.87 | -1.08 | -0.22 | -0.44 | -0.87 | -1.08 |
| 2020 | 1.12 | 1.12 | 0.96 | 1.30 | 1.08 | 1.12 | 0.96 |
| 2021 | -1.96 | 0.39 | 0.16 | 0.84 | 0.55 | 0.39 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.47

- Top 1% of name-days: 79% of the gross P&L (58% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 4.58% against 4.19%).
- Against the market: long side 2.66% a year (Sharpe 0.45), short side 1.56% (Sharpe 0.20; positive = its names lagged the market); long share 63%. Raw: long 9.49%, short -5.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 2.03% | 0.31 | 0.29 |
| mid | 15% | 0.63% | 0.12 | 0.28 |
| high | 36% | 1.53% | 0.35 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 |  | -1.466% | -35.0% | 741 |
| LIZ@2004-01-02 |  | 0.522% | 12.4% | 1363 |
| RI@2004-01-02 | RT | 0.481% | 11.5% | 1051 |
| EAT@2004-01-02 | EAT | 0.462% | 11.0% | 2287 |
| DBRN@2004-01-02 | ASNA | -0.456% | -10.9% | 1217 |
| KORS@2011-12-15 | CPRI | 0.450% | 10.7% | 2062 |
| NTAP@2004-01-02 | NTAP | -0.432% | -10.3% | 2287 |
| DENN@2005-05-10 | DENN | 0.426% | 10.1% | 1565 |
| NCLH@2013-01-18 | NCLH | -0.422% | -10.1% | 1807 |
| SVU@2004-01-02 |  | -0.417% | -9.9% | 1095 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.28291 | 47.2% | -13.3574% | -31.9% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26466 | 25.7% | 6.7990% | 16.2% |  |
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.21037 | 18.9% | 3.9691% | 9.5% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.13192 | -29.9% | -3.9478% | -9.4% |  |
| 2021-07-27 | LW@2016-11-10 | LW | -0.24605 | -13.5% | 3.3278% | 7.9% |  |
| 2015-08-25 | DAKT@2004-01-02 | DAKT | -0.15224 | -20.3% | 3.0860% | 7.4% |  |
| 2020-02-04 | CREE@2004-01-02 | CREE | -0.36806 | 7.9% | -2.9246% | -7.0% |  |
| 2014-07-18 | RECN@2004-01-02 | RECN | 0.18545 | 15.3% | 2.8400% | 6.8% |  |
| 2012-12-12 | CENTA@2007-02-06 | CENTA | 0.17923 | -15.6% | -2.7982% | -6.7% |  |
| 2013-07-25 | RI@2004-01-02 | RT | -0.20481 | -13.7% | 2.7969% | 6.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: 73% of the gross P&L (61% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 4.21% against 3.64%).
- Against the market: long side 2.97% a year (Sharpe 0.37), short side 0.63% (Sharpe 0.07; positive = its names lagged the market); long share 82%. Raw: long 9.01%, short -5.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.89% | 0.10 | 0.25 |
| mid | 22% | 0.80% | 0.11 | 0.25 |
| high | 54% | 1.95% | 0.37 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 |  | -2.035% | -55.9% | 639 |
| DBRN@2004-01-02 | ASNA | -1.020% | -28.0% | 1051 |
| SKY@2004-01-02 | SKY | 1.018% | 28.0% | 604 |
| WGO@2004-01-02 | WGO | 0.678% | 18.6% | 1582 |
| SVU@2004-01-02 |  | -0.667% | -18.3% | 949 |
| KORS@2011-12-15 | CPRI | 0.640% | 17.6% | 1813 |
| FSLR@2006-11-17 | FSLR | 0.591% | 16.3% | 1998 |
| RECN@2004-01-02 | RGP | 0.513% | 14.1% | 1820 |
| ELX@2004-01-02 | ELX | -0.502% | -13.8% | 581 |
| GMCR@2004-01-02 |  | 0.487% | 13.4% | 894 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.37692 | 47.2% | -17.7957% | -49.0% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.35087 | -29.9% | -10.5002% | -28.9% |  |
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.42966 | 18.9% | 8.1065% | 22.3% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26553 | 25.7% | 6.8214% | 18.8% |  |
| 2014-05-28 | DAKT@2004-01-02 | DAKT | 0.30189 | -18.5% | -5.5704% | -15.3% |  |
| 2017-06-21 | LZB@2004-01-02 | LZB | -0.20838 | 22.1% | -4.6131% | -12.7% |  |
| 2012-12-12 | CENTA@2007-02-06 | CENTA | 0.28487 | -15.6% | -4.4474% | -12.2% |  |
| 2021-07-27 | LW@2016-11-10 | LW | -0.32481 | -13.5% | 4.3931% | 12.1% |  |
| 2012-11-28 | GMCR@2004-01-02 | GMCR | 0.15366 | 27.3% | 4.1984% | 11.6% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.13669 | 29.8% | 4.0790% | 11.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.26 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **61,714**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
