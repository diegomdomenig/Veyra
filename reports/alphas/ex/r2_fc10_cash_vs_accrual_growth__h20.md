# r2_fc10_cash_vs_accrual_growth__h20

The main score held 20 sessions from the 10-Q (short hold).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.85 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.00 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 9% / 20% / 2% |
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 1.38 |
| IC t-stat (Newey-West, 10 lags) | 4.12 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0050 / 3.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.64 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.60 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 26% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.74 |
| best-gross half-life | 5 | 20 |
| Sharpe, gross, unsmoothed | 0.53 | 0.49 |
| residual Sharpe after momentum and reversal | 0.85 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.87 |
| rank IC x 100 | 0.61 | 0.55 |
| IC t-stat | 4.12 | 3.44 |
| P&L t-stat, gross, unsmoothed | 1.64 | 1.39 |
| Sharpe, gross, best-net half-life | 0.57 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | -0.04 |
| best-net half-life | 40 | 40 |
| style R² | 0.08 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.88 | **0.85** | 0.04 | -0.00 | 0.01 |
| unsmoothed (h0) | 0.53 | 0.51 | 0.04 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | -0.01 | -0.02 | 0.00 | -0.13 | 0.21 | -0.02 | 0.02 | 0.03 | -0.02 | -0.04 | -0.01 | -0.05 | 0.10 | 0.08 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | 0.53 | -2.40% | 3.61% | 28.6% |
| 2 | -0.58 | 0.80 | -1.37% | 3.00% | 23.8% |
| 5 | -0.60 | 0.88 | -1.17% | 2.63% | 20.8% |
| 10 | -0.70 | 0.53 | -1.26% | 1.97% | 15.6% |
| 20 | -0.26 | 0.78 | -0.31% | 0.98% | 7.7% |
| 40 | 0.10 | 0.57 | 0.15% | 0.40% | 3.2% |
| 60 | 0.05 | 0.48 | 0.08% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.32 | 0.24 | 0.20 | 0.23 | 0.18 | 0.18 | 0.26 | 0.32 | 0.20 | 0.12 | 0.10 | 0.10 | 0.10 | 0.05 | 0.10 | 0.09 | 0.16 | 0.27 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.89 | 0.98 | -0.37 | 0.42 | -0.87 | 2.24 | 1.71 |
| 2013 | 0.57 | 0.43 | -1.62 | 0.28 | -1.57 | 0.63 | -0.00 |
| 2014 | 0.45 | 0.79 | -1.08 | 0.18 | -1.60 | 0.24 | -0.30 |
| 2015 | 0.61 | 2.16 | 0.51 | 0.91 | -0.97 | 0.98 | 0.43 |
| 2016 | 0.81 | 1.70 | 0.23 | 0.76 | -0.76 | 1.07 | 0.54 |
| 2017 | 0.65 | 1.91 | 0.16 | 2.17 | 0.83 | 0.84 | 0.39 |
| 2018 | 0.64 | 2.11 | 0.55 | 1.02 | -0.44 | 1.70 | 1.21 |
| 2019 | 0.64 | 0.60 | -1.14 | 0.72 | -1.00 | -0.10 | -0.64 |
| 2020 | 0.40 | -0.30 | -1.37 | 0.32 | -0.76 | -2.43 | -2.78 |
| 2021 | 0.54 | -0.44 | -1.71 | -0.87 | -1.98 | 2.22 | 1.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.88

- Top 1% of name-days: 9% of the gross P&L (20% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 1.88% against 1.70%).
- Against the market: long side 0.50% a year (Sharpe 0.25), short side 1.18% (Sharpe 0.56; positive = its names lagged the market); long share 30%. Raw: long 8.38%, short -6.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.80% | 0.67 | 0.28 |
| mid | 28% | 0.48% | 0.39 | 0.31 |
| high | 25% | 0.42% | 0.32 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.136% | -8.0% | 1096 |
| BKS@2004-01-02 | BKS | 0.130% | 7.7% | 784 |
| HQY@2014-07-31 | HQY | -0.103% | -6.1% | 644 |
| SFIX@2017-11-17 | SFIX | 0.096% | 5.7% | 255 |
| JCP@2004-01-02 | JCP | 0.095% | 5.6% | 646 |
| AVAV@2007-01-23 | AVAV | 0.095% | 5.6% | 1005 |
| RH@2012-11-02 | RH | 0.091% | 5.3% | 824 |
| BBBY@2004-01-02 | BBBY | -0.086% | -5.1% | 950 |
| JOYG@2004-01-02 |  | -0.079% | -4.7% | 656 |
| KMRT@2004-01-02 | SHLD | -0.077% | -4.5% | 691 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-22 | GME@2004-01-02 | GME | -0.02084 | 51.1% | -1.0646% | -6.3% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.01253 | 57.4% | -0.7189% | -4.2% |  |
| 2012-01-12 | WSM@2004-01-02 | WSM | -0.04517 | -12.2% | 0.5501% | 3.2% |  |
| 2012-01-11 | URBN@2004-01-02 | URBN | -0.02551 | -18.6% | 0.4754% | 2.8% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | 0.01467 | 30.3% | 0.4443% | 2.6% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | -0.00944 | 43.4% | -0.4101% | -2.4% |  |
| 2012-01-05 | BKS@2004-01-02 | BKS | 0.02332 | -17.0% | -0.3975% | -2.3% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | -0.00753 | 52.1% | -0.3925% | -2.3% |  |
| 2016-10-19 | CONN@2004-01-02 | CONN | 0.02699 | 14.4% | 0.3878% | 2.3% |  |
| 2021-01-27 | RAD@2004-01-02 | RAD | -0.01925 | 19.1% | -0.3673% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: -39% of the gross P&L (23% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.48% against 1.46%).
- Against the market: long side 0.17% a year (Sharpe 0.06), short side 1.28% (Sharpe 0.47; positive = its names lagged the market); long share 12%. Raw: long 8.05%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 1.03% | 0.60 | 0.28 |
| mid | -28% | -0.41% | -0.24 | 0.30 |
| high | 58% | 0.84% | 0.47 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | -0.179% | -12.3% | 753 |
| JOYG@2004-01-02 | JOY | -0.166% | -11.4% | 435 |
| PLCE@2004-01-02 | PLCE | -0.140% | -9.6% | 797 |
| CVM@2004-01-02 | CVM | -0.136% | -9.3% | 172 |
| RAD@2004-01-02 | RAD | -0.135% | -9.2% | 387 |
| STRP@2013-08-01 | STRP | 0.134% | 9.2% | 108 |
| KBH@2004-01-02 | KBH | 0.129% | 8.9% | 725 |
| ADBE@2004-01-02 | ADBE | 0.127% | 8.7% | 800 |
| RH@2012-11-02 | RH | 0.125% | 8.5% | 552 |
| IRTC@2016-10-20 | IRTC | 0.124% | 8.5% | 259 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00983 | 151.2% | 1.4867% | 10.2% |  |
| 2021-01-27 | RAD@2004-01-02 | RAD | -0.05310 | 19.1% | -1.0130% | -6.9% |  |
| 2012-01-05 | BKS@2004-01-02 | BKS | 0.05120 | -17.0% | -0.8729% | -6.0% |  |
| 2012-07-19 | WAG@2004-01-02 | WAG | 0.07292 | 11.8% | 0.8594% | 5.9% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01180 | 72.5% | -0.8559% | -5.9% |  |
| 2012-10-03 | HPQ@2004-01-02 | HPQ | 0.04807 | -13.0% | -0.6230% | -4.3% |  |
| 2020-04-17 | LE@2014-04-07 | LE | 0.03050 | 18.8% | 0.5748% | 3.9% |  |
| 2020-06-30 | CTRN@2005-05-18 | CTRN | 0.02051 | 27.1% | 0.5557% | 3.8% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00667 | 81.1% | -0.5408% | -3.7% |  |
| 2012-10-17 | KBH@2004-01-02 | KBH | 0.05911 | 8.7% | 0.5136% | 3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.22 | 0.42 | 0.83 |

## Trials

Trials in this window, every evaluation counted: **47,350**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
