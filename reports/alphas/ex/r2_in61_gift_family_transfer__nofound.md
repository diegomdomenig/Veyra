# r2_in61_gift_family_transfer__nofound

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account named as a trust, GRAT, annuity, family member, LLC or partnership dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 120; owners whose stake is worth < 1% of the market cap at E - 1 (not founders; the contrast to variant b).

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.76 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.78 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 393% / 26% / 131% |
| rank IC (1 session ahead), mean | -0.0083 |
| IC information ratio, annualised | -1.43 |
| IC t-stat (Newey-West, 10 lags) | -4.66 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.28 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.53% / -0.33% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.55 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.65 | 0.41 |
| residual Sharpe after momentum and reversal | 0.76 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.60 |
| rank IC x 100 | -0.83 | -0.32 |
| IC t-stat | -4.66 | -2.70 |
| P&L t-stat, gross, unsmoothed | 2.14 | 1.30 |
| Sharpe, gross, best-net half-life | 0.77 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.77 | **0.76** | 0.03 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.65 | 0.62 | 0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | -0.03 | 0.03 | 0.03 | -0.06 | 0.06 | 0.05 | 0.03 | 0.05 | -0.05 | -0.01 | -0.04 | 0.01 | 0.01 | 0.02 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.21 | 0.65 | 0.37% | 0.50% | 4.0% |
| 2 | 0.25 | 0.61 | 0.42% | 0.39% | 3.1% |
| 5 | 0.23 | 0.58 | 0.40% | 0.35% | 2.8% |
| 10 | 0.22 | 0.56 | 0.38% | 0.32% | 2.5% |
| 20 | 0.28 | 0.60 | 0.46% | 0.29% | 2.3% |
| 40 | 0.39 | 0.71 | 0.63% | 0.27% | 2.1% |
| 60 | 0.45 | 0.77 | 0.70% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.83 | -0.82 | -0.83 | -0.83 | -0.84 | -0.84 | -0.83 | -0.84 | -0.82 | -0.81 | -0.81 | -0.81 | -0.83 | -0.82 | -0.84 | -0.85 | -0.86 | -0.87 | -0.88 | -0.89 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.68 | -0.20 | -0.55 | -0.02 | -0.49 | -0.20 | -0.55 |
| 2013 | -0.39 | 0.65 | 0.23 | 0.80 | 0.22 | 0.65 | 0.23 |
| 2014 | -1.74 | 0.11 | -0.31 | 1.20 | 0.68 | 0.11 | -0.31 |
| 2015 | -1.07 | 0.61 | 0.30 | 0.52 | 0.13 | 0.61 | 0.30 |
| 2016 | -0.04 | 0.66 | 0.31 | -0.06 | -0.47 | 0.66 | 0.31 |
| 2017 | -1.25 | 0.22 | -0.09 | -0.51 | -0.93 | 0.22 | -0.09 |
| 2018 | -0.08 | 1.90 | 1.58 | 1.40 | 0.94 | 1.90 | 1.58 |
| 2019 | -1.20 | 0.84 | 0.53 | -0.66 | -1.07 | 0.84 | 0.53 |
| 2020 | -1.22 | 1.76 | 1.49 | 2.47 | 2.11 | 1.76 | 1.49 |
| 2021 | -0.58 | 0.46 | 0.13 | 1.04 | 0.55 | 0.46 | 0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.77

- Top 1% of name-days: 393% of the gross P&L (26% of the absolute contributions); top 10 names: 131%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.18% against 1.20%).
- Against the market: long side 1.53% a year (Sharpe 0.74), short side -0.33% (Sharpe -0.23; positive = its names lagged the market); long share 128%. Raw: long 9.40%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.59% | 0.50 | 0.16 |
| mid | -32% | -0.39% | -0.27 | 0.26 |
| high | 84% | 1.01% | 0.76 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| W@2014-10-02 | W | 0.217% | 18.0% | 1574 |
| TWLO@2016-06-23 | TWLO | 0.202% | 16.8% | 1133 |
| TSS@2004-01-02 |  | 0.162% | 13.4% | 1949 |
| ACAD@2004-05-27 | ACAD | 0.156% | 12.9% | 2245 |
| FB@2012-05-18 | FB | 0.154% | 12.8% | 2162 |
| WHR@2004-01-02 | WHR | 0.148% | 12.3% | 2517 |
| ORLY@2004-01-02 | ORLY | 0.141% | 11.7% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.137% | 11.3% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.132% | 10.9% | 2517 |
| FTSV@2018-06-28 |  | 0.129% | 10.7% | 62 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.01300 | 61.9% | 0.8050% | 6.7% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00689 | 79.9% | 0.5505% | 4.6% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00728 | 66.3% | 0.4827% | 4.0% |  |
| 2020-03-24 | W@2014-10-02 | W | 0.01041 | 42.8% | 0.4458% | 3.7% |  |
| 2020-04-06 | W@2014-10-02 | W | 0.00926 | 41.2% | 0.3816% | 3.2% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00586 | 64.4% | 0.3773% | 3.1% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | 0.00943 | 39.6% | 0.3734% | 3.1% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | 0.00797 | -43.3% | -0.3451% | -2.9% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.00870 | -38.1% | -0.3314% | -2.8% |  |
| 2020-03-12 | W@2014-10-02 | W | 0.01101 | -26.7% | -0.2939% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: 516% of the gross P&L (32% of the absolute contributions); top 10 names: 105%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.13% against 1.12%).
- Against the market: long side 1.36% a year (Sharpe 0.61), short side -0.24% (Sharpe -0.16; positive = its names lagged the market); long share 121%. Raw: long 9.22%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.68% | 0.62 | 0.17 |
| mid | -32% | -0.36% | -0.26 | 0.25 |
| high | 71% | 0.80% | 0.56 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWLO@2016-06-23 | TWLO | 0.262% | 23.4% | 1133 |
| MNK@2013-07-01 | MNK | -0.196% | -17.5% | 1302 |
| FB@2012-05-18 | FB | 0.178% | 15.9% | 2162 |
| AMZN@2004-01-02 | AMZN | 0.150% | 13.4% | 2517 |
| ACAD@2004-05-27 | ACAD | 0.150% | 13.3% | 2245 |
| ORLY@2004-01-02 | ORLY | 0.136% | 12.1% | 2517 |
| TSS@2004-01-02 |  | 0.136% | 12.1% | 1949 |
| NVDA@2004-01-02 | NVDA | 0.130% | 11.6% | 2517 |
| GLUU@2007-03-22 |  | 0.126% | 11.3% | 880 |
| MOT@2004-01-02 | MSI | 0.108% | 9.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.01510 | -38.1% | -0.5750% | -5.1% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00857 | 61.9% | 0.5308% | 4.7% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | 0.01220 | -34.0% | -0.4146% | -3.7% |  |
| 2017-12-06 | VRA@2010-10-21 | VRA | 0.01377 | 27.7% | 0.3810% | 3.4% |  |
| 2016-11-03 | FIT@2015-06-18 | FIT | 0.01112 | -33.6% | -0.3732% | -3.3% |  |
| 2015-07-23 | FTK@2005-07-27 | FTK | 0.00955 | 37.9% | 0.3622% | 3.2% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | 0.00877 | 39.6% | 0.3476% | 3.1% |  |
| 2019-08-27 | SXI@2004-01-02 | SXI | 0.01505 | 22.8% | 0.3436% | 3.1% |  |
| 2016-01-19 | FTK@2005-07-27 | FTK | 0.01359 | -24.7% | -0.3356% | -3.0% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | 0.00751 | -43.3% | -0.3249% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.93 | -0.71 | -0.59 |

## Trials

Trials in this window, every evaluation counted: **84,926**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
