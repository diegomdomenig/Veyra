# r2_in61_gift_family_transfer__wide

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account of any nature but a charity's (the stock stays in the insider's reported holdings) dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 120.

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.84 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.98 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 187% / 22% / 48% |
| rank IC (1 session ahead), mean | -0.0061 |
| IC information ratio, annualised | -1.27 |
| IC t-stat (Newey-West, 10 lags) | -4.03 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0023 / -0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.98 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.27% / -0.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.64 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.64 |
| residual Sharpe after momentum and reversal | 0.84 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.72 |
| rank IC x 100 | -0.61 | -0.20 |
| IC t-stat | -4.03 | -1.89 |
| P&L t-stat, gross, unsmoothed | 2.98 | 1.97 |
| Sharpe, gross, best-net half-life | 0.88 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.29 |
| best-net half-life | 2 | 2 |
| style R² | 0.04 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.84** | 0.04 | 0.02 | 0.02 |
| unsmoothed (h0) | 0.93 | 0.84 | 0.04 | 0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.00 | 0.03 | -0.06 | 0.07 | 0.02 | 0.12 | -0.05 | 0.13 | -0.01 | -0.09 | -0.06 | -0.07 | -0.09 | 0.12 | 0.04 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.40 | 0.93 | 0.53% | 0.45% | 3.6% |
| 2 | 0.42 | 0.88 | 0.55% | 0.36% | 2.9% |
| 5 | 0.40 | 0.84 | 0.52% | 0.33% | 2.6% |
| 10 | 0.36 | 0.79 | 0.47% | 0.31% | 2.5% |
| 20 | 0.33 | 0.74 | 0.42% | 0.29% | 2.3% |
| 40 | 0.29 | 0.70 | 0.37% | 0.26% | 2.1% |
| 60 | 0.27 | 0.67 | 0.34% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.61 | -0.62 | -0.63 | -0.63 | -0.64 | -0.63 | -0.63 | -0.63 | -0.61 | -0.61 | -0.62 | -0.63 | -0.64 | -0.65 | -0.67 | -0.67 | -0.68 | -0.69 | -0.70 | -0.70 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.74 | 0.27 | -0.32 | 0.27 | -0.32 | 0.34 | -0.18 |
| 2013 | -0.31 | -0.81 | -1.42 | -0.81 | -1.42 | -0.91 | -1.44 |
| 2014 | -0.98 | 2.11 | 1.54 | 2.11 | 1.54 | 2.26 | 1.76 |
| 2015 | -0.96 | -0.16 | -0.65 | -0.16 | -0.65 | -0.42 | -0.85 |
| 2016 | 0.07 | -0.36 | -0.86 | -0.36 | -0.86 | -0.47 | -0.91 |
| 2017 | -0.93 | 1.71 | 1.15 | 1.71 | 1.15 | 1.63 | 1.15 |
| 2018 | -0.18 | 0.58 | 0.08 | 0.58 | 0.08 | 0.64 | 0.20 |
| 2019 | -0.78 | 1.13 | 0.61 | 1.13 | 0.61 | 1.18 | 0.72 |
| 2020 | -0.73 | 2.74 | 2.25 | 2.74 | 2.25 | 2.60 | 2.15 |
| 2021 | -0.58 | 1.81 | 1.25 | 1.81 | 1.25 | 1.78 | 1.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: 187% of the gross P&L (22% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 1.26% against 1.24%).
- Against the market: long side 1.30% a year (Sharpe 0.75), short side -0.05% (Sharpe -0.04; positive = its names lagged the market); long share 104%. Raw: long 9.15%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.38% | 0.46 | 0.21 |
| mid | 8% | 0.10% | 0.12 | 0.29 |
| high | 61% | 0.75% | 0.80 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWLO@2016-06-23 | TWLO | 0.096% | 7.8% | 1133 |
| NVDA@2004-01-02 | NVDA | 0.082% | 6.6% | 2517 |
| FB@2012-05-18 | FB | 0.077% | 6.2% | 2162 |
| W@2014-10-02 | W | 0.075% | 6.1% | 1574 |
| SCSS@2004-01-02 | SNBR | 0.073% | 5.9% | 2517 |
| MNK@2013-07-01 | MNK | -0.070% | -5.6% | 1302 |
| ACAD@2004-05-27 | ACAD | 0.067% | 5.4% | 2245 |
| ENTG@2004-01-02 | ENTG | 0.066% | 5.4% | 2517 |
| POOL@2004-01-02 | POOL | 0.066% | 5.4% | 2517 |
| CMN@2004-01-02 |  | 0.062% | 5.0% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00428 | 79.9% | 0.3421% | 2.8% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00417 | 75.0% | 0.3124% | 2.5% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00493 | 57.0% | 0.2812% | 2.3% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | 0.00460 | 60.5% | 0.2784% | 2.3% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.00397 | -66.0% | -0.2619% | -2.1% |  |
| 2018-11-12 | APTI@2016-09-23 | APTI | 0.00475 | 51.5% | 0.2448% | 2.0% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.00430 | 53.6% | 0.2306% | 1.9% |  |
| 2015-11-06 | MW@2004-01-02 | MW | 0.00511 | -43.4% | -0.2218% | -1.8% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00352 | 61.9% | 0.2178% | 1.8% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.00541 | -38.1% | -0.2059% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.77 | -0.53 | -0.38 |

## Trials

Trials in this window, every evaluation counted: **84,688**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
