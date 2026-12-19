# r2_in61_gift_family_transfer__wide_mkt

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account of any nature but a charity's (the stock stays in the insider's reported holdings) dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 120; neutralised to market and style instead of industry.

Family IN, catalogue idea IN61; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.06** |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.96 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.10 / 1.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 159% / 23% / 39% |
| rank IC (1 session ahead), mean | -0.0066 |
| IC information ratio, annualised | -0.92 |
| IC t-stat (Newey-West, 10 lags) | -2.98 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0040 / -1.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.32 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.64 |
| Sharpe, net, traded one session later | 0.63 |
| Sharpe, net of the cost model ($100M) | 0.40 |
| annual return, net of 5 bps | 0.98% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.36% / 0.20% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.72.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.06 | 0.66 |
| residual Sharpe after momentum and reversal | 0.96 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.74 |
| rank IC x 100 | -0.66 | 0.35 |
| IC t-stat | -2.98 | 5.01 |
| P&L t-stat, gross, unsmoothed | 3.32 | 2.04 |
| Sharpe, gross, best-net half-life | 1.02 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.65 | 0.40 |
| best-net half-life | 2 | 2 |
| style R² | 0.09 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.06 | **0.96** | 0.07 | 0.00 | 0.06 |
| unsmoothed (h0) | 1.06 | 0.96 | 0.07 | 0.00 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.04 | -0.00 | -0.09 | 0.10 | 0.01 | 0.20 | -0.00 | 0.19 | -0.01 | -0.13 | -0.13 | -0.10 | -0.12 | 0.14 | 0.09 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.64 | 1.06 | 0.98% | 0.38% | 3.0% |
| 2 | 0.65 | 1.02 | 0.98% | 0.32% | 2.6% |
| 5 | 0.62 | 0.99 | 0.94% | 0.30% | 2.4% |
| 10 | 0.60 | 0.96 | 0.90% | 0.29% | 2.3% |
| 20 | 0.57 | 0.93 | 0.84% | 0.27% | 2.2% |
| 40 | 0.51 | 0.86 | 0.74% | 0.25% | 2.0% |
| 60 | 0.46 | 0.80 | 0.65% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.66 | -0.66 | -0.66 | -0.68 | -0.68 | -0.68 | -0.68 | -0.68 | -0.68 | -0.67 | -0.70 | -0.71 | -0.73 | -0.73 | -0.74 | -0.73 | -0.73 | -0.74 | -0.74 | -0.73 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.70 | 0.57 | 0.10 | 0.57 | 0.10 | 0.76 | 0.33 |
| 2013 | -0.13 | -0.51 | -0.99 | -0.51 | -0.99 | -0.65 | -1.08 |
| 2014 | -1.28 | 2.63 | 2.21 | 2.63 | 2.21 | 2.72 | 2.34 |
| 2015 | -0.80 | -0.18 | -0.58 | -0.18 | -0.58 | -0.37 | -0.74 |
| 2016 | 0.12 | -0.52 | -0.91 | -0.52 | -0.91 | -0.60 | -0.96 |
| 2017 | -1.02 | 1.98 | 1.56 | 1.98 | 1.56 | 1.85 | 1.48 |
| 2018 | -0.37 | -0.02 | -0.42 | -0.02 | -0.42 | 0.06 | -0.31 |
| 2019 | -0.94 | 1.79 | 1.35 | 1.79 | 1.35 | 1.86 | 1.46 |
| 2020 | -0.84 | 2.81 | 2.45 | 2.81 | 2.45 | 2.70 | 2.36 |
| 2021 | -0.61 | 1.56 | 1.11 | 1.56 | 1.11 | 1.53 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.06

- Top 1% of name-days: 159% of the gross P&L (23% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 1.63% against 1.61%).
- Against the market: long side 1.39% a year (Sharpe 0.73), short side 0.23% (Sharpe 0.19; positive = its names lagged the market); long share 86%. Raw: long 9.24%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.48% | 0.55 | 0.18 |
| mid | 18% | 0.28% | 0.31 | 0.30 |
| high | 53% | 0.85% | 0.81 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWLO@2016-06-23 | TWLO | 0.099% | 6.2% | 1133 |
| W@2014-10-02 | W | 0.088% | 5.5% | 1574 |
| NVDA@2004-01-02 | NVDA | 0.087% | 5.4% | 2517 |
| SCSS@2004-01-02 | SNBR | 0.085% | 5.3% | 2517 |
| FB@2012-05-18 | FB | 0.079% | 4.9% | 2162 |
| MNK@2013-07-01 | MNK | -0.068% | -4.2% | 1302 |
| ACAD@2004-05-27 | ACAD | 0.067% | 4.2% | 2245 |
| POOL@2004-01-02 | POOL | 0.066% | 4.1% | 2517 |
| XLNX@2004-01-02 | XLNX | 0.065% | 4.0% | 2517 |
| ENTG@2004-01-02 | ENTG | 0.064% | 4.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00427 | 79.9% | 0.3416% | 2.1% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00412 | 75.0% | 0.3089% | 1.9% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | 0.00493 | 60.5% | 0.2985% | 1.9% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00500 | 57.0% | 0.2848% | 1.8% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.00409 | -66.0% | -0.2702% | -1.7% |  |
| 2018-11-12 | APTI@2016-09-23 | APTI | 0.00481 | 51.5% | 0.2477% | 1.5% |  |
| 2015-11-06 | MW@2004-01-02 | MW | 0.00561 | -43.4% | -0.2435% | -1.5% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.00425 | 53.6% | 0.2278% | 1.4% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00359 | 61.9% | 0.2221% | 1.4% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.00566 | -38.1% | -0.2156% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.95 | -0.55 | -0.43 |

## Trials

Trials in this window, every evaluation counted: **85,591**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
