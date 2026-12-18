# r2_in2_buy_vs_pay__z

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); x = ln(1 + r) capped at ln 6, decayed over 60 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.27 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.14 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 855% / 19% / 245% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 2.29 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / -0.02% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.30 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.10 | 0.25 |
| residual Sharpe after momentum and reversal | 0.27 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.30 |
| rank IC x 100 | 0.27 | 0.07 |
| IC t-stat | 2.29 | 0.70 |
| P&L t-stat, gross, unsmoothed | 0.30 | 0.77 |
| Sharpe, gross, best-net half-life | 0.12 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.12 | **0.27** | -0.20 | 0.04 | 0.24 |
| unsmoothed (h0) | 0.10 | 0.17 | -0.16 | 0.06 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.19 | -0.17 | -0.11 | 0.07 | -0.01 | -0.43 | -0.10 | -0.26 | -0.06 | 0.32 | 0.32 | 0.25 | 0.36 | -0.21 | 0.35 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.10 | -0.89% | 0.84% | 6.7% |
| 2 | -0.46 | -0.00 | -0.89% | 0.64% | 5.1% |
| 5 | -0.40 | 0.00 | -0.79% | 0.55% | 4.4% |
| 10 | -0.33 | 0.04 | -0.65% | 0.48% | 3.8% |
| 20 | -0.28 | 0.06 | -0.54% | 0.41% | 3.3% |
| 40 | -0.22 | 0.09 | -0.42% | 0.35% | 2.8% |
| 60 | -0.18 | 0.12 | -0.35% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.25 | 0.25 | 0.24 | 0.25 | 0.26 | 0.25 | 0.25 | 0.26 | 0.24 | 0.27 | 0.24 | 0.25 | 0.24 | 0.24 | 0.22 | 0.20 | 0.19 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.35 | 0.06 | -0.21 | -0.79 | 0.35 | 0.06 |
| 2013 | 0.48 | 0.05 | -0.33 | 0.78 | 0.09 | 0.05 | -0.33 |
| 2014 | 0.37 | -0.81 | -1.22 | -0.54 | -1.19 | -0.81 | -1.22 |
| 2015 | -0.05 | -0.66 | -0.94 | -1.33 | -1.86 | -0.66 | -0.94 |
| 2016 | -0.20 | 2.56 | 2.22 | 1.83 | 1.25 | 2.56 | 2.22 |
| 2017 | 0.43 | -0.54 | -0.92 | 0.17 | -0.49 | -0.54 | -0.92 |
| 2018 | 0.26 | -1.18 | -1.52 | -0.28 | -0.93 | -1.18 | -1.52 |
| 2019 | 0.77 | 1.98 | 1.70 | 1.46 | 0.84 | 1.98 | 1.70 |
| 2020 | 0.50 | -0.46 | -0.69 | -0.64 | -1.05 | -0.46 | -0.69 |
| 2021 | -0.18 | -0.23 | -0.55 | 0.44 | -0.12 | -0.23 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.12

- Top 1% of name-days: 855% of the gross P&L (19% of the absolute contributions); top 10 names: 245%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.26% against 0.22%).
- Against the market: long side 0.21% a year (Sharpe 0.09), short side -0.02% (Sharpe -0.02; positive = its names lagged the market); long share 111%. Raw: long 8.09%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 155% | 0.34% | 0.31 | 0.34 |
| mid | 88% | 0.20% | 0.17 | 0.32 |
| high | -144% | -0.32% | -0.36 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.124% | 55.8% | 336 |
| AVII@2004-01-02 | SRPT | 0.107% | 48.2% | 2328 |
| UPWK@2018-10-03 | UPWK | 0.082% | 37.0% | 568 |
| FFIN@2004-01-02 | FFIN | 0.081% | 36.7% | 2517 |
| GME@2004-01-02 | GME | -0.080% | -36.0% | 2285 |
| ITCI@2014-01-31 | ITCI | 0.079% | 35.5% | 1595 |
| TDG@2006-03-15 | TDG | 0.077% | 34.5% | 2517 |
| CD@2004-01-02 | CAR | 0.074% | 33.1% | 2517 |
| MDCO@2004-01-02 |  | 0.069% | 31.2% | 2034 |
| TROX@2012-06-18 | TROX | -0.069% | -30.9% | 1658 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00570 | 199.7% | 1.1385% | 51.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00344 | 193.5% | 0.6661% | 30.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00523 | -81.2% | -0.4245% | -19.2% | yes |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00572 | 48.3% | 0.2763% | 12.5% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00544 | -50.5% | -0.2749% | -12.4% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.00518 | 51.3% | 0.2656% | 12.0% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00528 | -49.8% | -0.2627% | -11.9% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00316 | 71.9% | 0.2276% | 10.3% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00352 | -64.0% | -0.2256% | -10.2% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | 0.00377 | -58.3% | -0.2199% | -9.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: 1320% of the gross P&L (24% of the absolute contributions); top 10 names: 219%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.44% against 0.20%).
- Against the market: long side 0.04% a year (Sharpe 0.01), short side 0.14% (Sharpe 0.10; positive = its names lagged the market); long share 21%. Raw: long 7.92%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 271% | 0.54% | 0.49 | 0.34 |
| mid | -117% | -0.23% | -0.18 | 0.32 |
| high | -54% | -0.11% | -0.11 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KOD@2018-10-04 | KOD | 0.086% | 43.2% | 504 |
| REXX@2007-07-25 | REXX | -0.083% | -41.6% | 839 |
| SM@2004-01-02 | SM | -0.077% | -39.0% | 2307 |
| AVII@2004-01-02 | SRPT | 0.077% | 38.9% | 2328 |
| ARVN@2018-09-27 | ARVN | 0.076% | 38.4% | 525 |
| MDCO@2004-01-02 |  | 0.075% | 37.6% | 2034 |
| VRX@2004-01-02 | BHC | 0.074% | 37.4% | 2517 |
| AXK@2004-01-02 | AXDX | 0.073% | 36.8% | 1302 |
| FFIN@2004-01-02 | FFIN | 0.071% | 35.6% | 2517 |
| GTHX@2017-05-17 | GTHX | 0.062% | 31.3% | 861 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00474 | 199.7% | 0.9458% | 47.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00460 | 95.1% | 0.4371% | 22.0% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00589 | -62.3% | -0.3670% | -18.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00442 | -81.2% | -0.3590% | -18.1% | yes |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00535 | -49.6% | -0.2652% | -13.4% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00492 | -49.8% | -0.2450% | -12.3% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00512 | 47.3% | 0.2423% | 12.2% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00357 | 67.6% | 0.2416% | 12.2% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00466 | -51.4% | -0.2397% | -12.1% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00370 | -64.1% | -0.2373% | -11.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.32 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **22,234**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
