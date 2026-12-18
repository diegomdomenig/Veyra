# r2_ps42_extreme_day_info_split__1530_lo_rt

Low-info big moves only (info < 0.25): followed at age 0, faded at ages 1 .. 5.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.05 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.33 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 6% / 26% / -6% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.18 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 0.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / 0.25% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 56% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.48 |
| best-gross half-life | 10 | 60 |
| Sharpe, gross, unsmoothed | 0.19 | 0.23 |
| residual Sharpe after momentum and reversal | 0.05 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.48 |
| rank IC x 100 | 0.11 | 0.15 |
| IC t-stat | 1.18 | 1.28 |
| P&L t-stat, gross, unsmoothed | 0.57 | 0.67 |
| Sharpe, gross, best-net half-life | 0.21 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | 0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.26 | **0.05** | 0.01 | 0.23 | 0.07 |
| unsmoothed (h0) | 0.19 | 0.02 | 0.00 | 0.33 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.23 | -0.09 | -0.05 | 0.00 | 0.21 | -0.16 | -0.28 | 0.03 | -0.09 | 0.08 | 0.16 | 0.19 | 0.20 | 0.00 | 0.25 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.18 | 0.19 | -6.57% | 7.51% | 59.6% |
| 2 | -0.71 | 0.16 | -3.28% | 3.87% | 30.7% |
| 5 | -0.47 | 0.21 | -1.81% | 2.45% | 19.4% |
| 10 | -0.25 | 0.26 | -0.85% | 1.50% | 11.9% |
| 20 | -0.25 | 0.17 | -0.67% | 0.89% | 7.1% |
| 40 | -0.19 | 0.20 | -0.36% | 0.49% | 3.9% |
| 60 | -0.16 | 0.21 | -0.29% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.05 | 0.03 | -0.01 | 0.07 | 0.09 | 0.12 | 0.03 | -0.04 | -0.08 | -0.05 | -0.00 | -0.10 | 0.03 | -0.01 | 0.12 | 0.05 | 0.03 | 0.01 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 1.47 | 0.82 | 0.46 | -1.31 | 0.77 | 0.30 |
| 2013 | -0.17 | -0.08 | -0.91 | 0.01 | -2.13 | -1.03 | -1.56 |
| 2014 | -0.08 | 0.01 | -0.62 | -0.82 | -2.10 | 0.02 | -0.45 |
| 2015 | -0.02 | -0.34 | -0.97 | 0.83 | -0.52 | -0.82 | -1.22 |
| 2016 | 0.29 | -1.09 | -1.61 | -0.16 | -1.20 | 0.03 | -0.41 |
| 2017 | -0.07 | -0.51 | -0.99 | -0.12 | -1.61 | 1.38 | 0.94 |
| 2018 | 0.09 | 0.80 | 0.04 | -0.45 | -2.13 | 0.93 | 0.37 |
| 2019 | 0.28 | 0.71 | 0.29 | 0.78 | -0.39 | -0.71 | -1.10 |
| 2020 | 1.08 | 0.98 | 0.65 | 1.76 | 0.90 | 0.98 | 0.75 |
| 2021 | -0.02 | 0.04 | -0.40 | -0.43 | -1.69 | -0.21 | -0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.26

- Top 1% of name-days: 6% of the gross P&L (26% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.07% against 0.88%).
- Against the market: long side 0.16% a year (Sharpe 0.06), short side 0.72% (Sharpe 0.27; positive = its names lagged the market); long share 18%. Raw: long 6.15%, short -5.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 116% | 1.02% | 0.43 | 0.33 |
| mid | -97% | -0.85% | -0.38 | 0.29 |
| high | 81% | 0.71% | 0.51 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MCF@2004-01-02 | MCF | 0.231% | 26.4% | 540 |
| NTNX@2016-09-30 | NTNX | -0.218% | -24.9% | 61 |
| CRBP@2015-04-16 | CRBP | -0.163% | -18.6% | 396 |
| EBS@2006-11-15 | EBS | -0.157% | -17.9% | 1372 |
| POR@2006-04-10 | POR | -0.154% | -17.6% | 1590 |
| MJES@2005-01-26 | PTE | 0.146% | 16.7% | 105 |
| PWE@2006-06-22 | PWE | 0.134% | 15.3% | 431 |
| AES@2004-01-02 | AES | 0.124% | 14.2% | 1542 |
| WOR@2004-01-02 | WOR | 0.121% | 13.8% | 1273 |
| PBYI@2012-10-19 | PBYI | -0.121% | -13.8% | 792 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.03047 | -75.9% | -2.3123% | -26.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.01252 | 108.0% | -1.3527% | -15.5% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.01672 | 68.1% | 1.1380% | 13.0% |  |
| 2019-03-11 | MJES@2005-01-26 | PTE | -0.04576 | 22.2% | -1.0180% | -11.6% |  |
| 2014-07-30 | PWE@2006-06-22 | PWE | -0.07061 | -14.2% | 1.0032% | 11.5% |  |
| 2019-03-13 | EBS@2006-11-15 | EBS | 0.10889 | -8.6% | -0.9345% | -10.7% |  |
| 2019-03-18 | MJES@2005-01-26 | PTE | -0.05932 | -15.6% | 0.9279% | 10.6% |  |
| 2020-08-25 | POR@2006-04-10 | POR | 0.10985 | -8.4% | -0.9189% | -10.5% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.01252 | -72.0% | 0.9011% | 10.3% |  |
| 2014-08-07 | THOR@2004-01-02 | THOR | -0.02896 | -30.2% | 0.8742% | 10.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: -58% of the gross P&L (16% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 1.26% against 1.07%).
- Against the market: long side -1.31% a year (Sharpe -0.32), short side 2.35% (Sharpe 0.53; positive = its names lagged the market); long share -125%. Raw: long 1.92%, short -0.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -43% | -0.47% | -0.12 | 0.21 |
| mid | 75% | 0.81% | 0.23 | 0.18 |
| high | 68% | 0.73% | 0.31 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| THRX@2004-10-05 | INVA | 0.289% | 26.9% | 42 |
| DCPH@2017-09-28 | DCPH | -0.279% | -26.0% | 27 |
| HTZ@2006-11-16 | HTZ | 0.279% | 26.0% | 20 |
| HOLI@2008-08-01 | HOLI | -0.251% | -23.4% | 71 |
| PBYI@2012-10-19 | PBYI | -0.198% | -18.4% | 36 |
| NAK@2004-11-04 | NAK | 0.191% | 17.8% | 5 |
| RMTI@2004-01-02 | RMTI | 0.178% | 16.6% | 19 |
| OAS@2010-06-17 | OAS | -0.176% | -16.4% | 68 |
| BPFH@2004-01-02 | BPFH | 0.176% | 16.4% | 77 |
| BBIO@2019-06-27 | BBIO | 0.166% | 15.5% | 9 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-18 | VHC@2007-12-26 | VHC | 0.11558 | -29.5% | -3.4128% | -31.8% |  |
| 2015-09-09 | THRX@2004-10-05 | THRX | -0.14739 | -21.1% | 3.1047% | 28.9% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.03530 | 79.9% | -2.8226% | -26.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.02020 | 108.0% | -2.1815% | -20.3% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.02768 | -72.0% | 1.9928% | 18.6% |  |
| 2013-03-15 | VHC@2007-12-26 | VHC | -0.11711 | -15.3% | 1.7873% | 16.7% |  |
| 2012-05-22 | NAK@2004-11-04 | NAK | -0.05253 | -33.0% | 1.7328% | 16.1% |  |
| 2016-03-01 | RMTI@2004-01-02 | RMTI | -0.04830 | -34.3% | 1.6553% | 15.4% |  |
| 2016-03-04 | SM@2004-01-02 | SM | 0.07933 | 18.6% | 1.4781% | 13.8% |  |
| 2016-03-01 | HTZ@2006-11-16 | HTZ | 0.11598 | 12.2% | 1.4190% | 13.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.10 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **38,460**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
