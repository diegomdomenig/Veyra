# r2_nw1_nonews_reversal__ctrl_news

Contrast: minus z of t-1 only where t-1 was a NEWS day (a non-LIST article); the thesis says this reverts less.

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.10 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.30 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 114% / 30% / -14% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.62 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.82 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.35 |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -1.98 |
| annual return, net of 5 bps | -1.67% |
| daily turnover | 7.9% |
| cost-model cost a year | 3.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.08% / -0.51% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.24 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.34 | -0.01 |
| residual Sharpe after momentum and reversal | -0.10 | -0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.20 |
| rank IC x 100 | -0.03 | -0.02 |
| IC t-stat | -0.62 | -0.39 |
| P&L t-stat, gross, unsmoothed | 1.04 | -0.02 |
| Sharpe, gross, best-net half-life | -0.21 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.82 | -0.80 |
| best-net half-life | 40 | 20 |
| style R² | 0.51 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.36 | **-0.10** | -0.06 | 0.47 | 0.38 |
| unsmoothed (h0) | 0.34 | 0.07 | -0.04 | 0.57 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.25 | -0.08 | -0.09 | 0.07 | 0.13 | -0.57 | -0.27 | -0.21 | -0.27 | 0.27 | 0.31 | 0.24 | 0.24 | -0.19 | 0.51 | -1.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.93 | 0.34 | -23.39% | 25.16% | 199.7% |
| 2 | -2.35 | 0.36 | -6.75% | 7.53% | 59.8% |
| 5 | -1.48 | 0.30 | -3.26% | 3.66% | 29.1% |
| 10 | -1.05 | 0.19 | -2.04% | 2.16% | 17.2% |
| 20 | -0.86 | -0.01 | -1.64% | 1.37% | 10.9% |
| 40 | -0.82 | -0.21 | -1.67% | 0.99% | 7.9% |
| 60 | -0.82 | -0.30 | -1.78% | 0.88% | 7.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.00 | 0.00 | 0.04 | -0.01 | -0.06 | -0.06 | -0.12 | 0.03 | -0.10 | -0.03 | -0.08 | 0.00 | -0.02 | -0.08 | -0.02 | -0.03 | -0.07 | -0.04 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.43 | -3.60 | 0.42 | -5.23 | 0.17 | -0.59 |
| 2013 | 0.05 | -0.24 | -4.53 | -0.66 | -7.03 | 0.05 | -0.86 |
| 2014 | -0.07 | -0.73 | -4.90 | -1.58 | -7.80 | -1.13 | -1.96 |
| 2015 | -0.29 | -0.28 | -3.14 | 0.06 | -3.89 | -1.40 | -2.07 |
| 2016 | 0.08 | 0.86 | -2.32 | 1.17 | -3.23 | 0.81 | 0.04 |
| 2017 | 0.13 | -1.14 | -4.81 | -0.84 | -6.53 | -1.95 | -2.65 |
| 2018 | -0.09 | 0.35 | -2.99 | -0.35 | -5.06 | 0.06 | -0.62 |
| 2019 | 0.00 | 1.08 | -1.82 | 1.63 | -2.20 | 0.35 | -0.47 |
| 2020 | 0.03 | 1.42 | 0.03 | 1.37 | -1.25 | 0.66 | 0.31 |
| 2021 | -0.14 | 0.23 | -2.23 | 0.27 | -3.74 | -0.76 | -1.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.36

- Top 1% of name-days: 114% of the gross P&L (30% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.84% against 1.04%).
- Against the market: long side 0.79% a year (Sharpe 0.37), short side 0.24% (Sharpe 0.11; positive = its names lagged the market); long share 77%. Raw: long 8.67%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 0.75% | 0.50 | 0.25 |
| mid | 43% | 0.44% | 0.28 | 0.32 |
| high | -15% | -0.16% | -0.10 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.128% | -12.4% | 838 |
| SGMO@2004-01-02 | SGMO | 0.097% | 9.4% | 1866 |
| MGNX@2013-10-10 | MGNX | 0.092% | 8.9% | 1712 |
| HRTX@2014-01-23 | HRTX | 0.086% | 8.3% | 1611 |
| AER@2006-11-21 | AER | -0.075% | -7.2% | 2517 |
| INSY@2013-05-02 | INSY | -0.074% | -7.1% | 1171 |
| HTI@2004-11-01 | HALO | -0.073% | -7.0% | 2517 |
| SQ@2015-11-19 | SQ | -0.071% | -6.8% | 1277 |
| WATT@2014-03-28 | WATT | -0.071% | -6.8% | 659 |
| RJET@2004-05-27 | RJET | 0.066% | 6.4% | 654 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.01470 | 52.9% | 0.7777% | 7.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00508 | 130.4% | 0.6625% | 6.4% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00828 | 73.9% | 0.6115% | 5.9% |  |
| 2019-01-02 | WATT@2014-03-28 | WATT | -0.03211 | 18.7% | -0.5990% | -5.8% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.01004 | 57.0% | -0.5723% | -5.5% |  |
| 2019-08-16 | SLDB@2018-01-26 | SLDB | -0.01291 | 43.3% | -0.5582% | -5.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00322 | 171.6% | 0.5525% | 5.3% |  |
| 2019-12-05 | DLTH@2015-11-20 | DLTH | 0.01996 | 24.6% | 0.4906% | 4.7% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | -0.00907 | -50.7% | 0.4602% | 4.4% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | 0.01357 | -32.3% | -0.4389% | -4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: 109% of the gross P&L (15% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 1.32% against 2.01%).
- Against the market: long side 0.55% a year (Sharpe 0.12), short side 1.46% (Sharpe 0.35; positive = its names lagged the market); long share 27%. Raw: long 8.44%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 1.35% | 0.37 | 0.23 |
| mid | 32% | 0.64% | 0.19 | 0.31 |
| high | 1% | 0.02% | 0.01 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RJET@2004-05-27 | RJET | 0.335% | 16.6% | 51 |
| MGNX@2013-10-10 | MGNX | 0.320% | 15.9% | 111 |
| SLDB@2018-01-26 | SLDB | -0.308% | -15.3% | 10 |
| HRTX@2014-01-23 | HRTX | 0.190% | 9.4% | 103 |
| SGMO@2004-01-02 | SGMO | 0.190% | 9.4% | 122 |
| CY@2004-01-02 | CY | 0.169% | 8.4% | 180 |
| RVNC@2014-02-06 | RVNC | 0.165% | 8.2% | 103 |
| LCI@2004-01-02 | LCI | 0.157% | 7.8% | 141 |
| CVM@2004-01-02 | CVM | -0.157% | -7.8% | 37 |
| MW@2004-01-02 | TLRD | -0.150% | -7.5% | 101 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.06415 | 52.9% | 3.3940% | 16.9% |  |
| 2019-08-16 | SLDB@2018-01-26 | SLDB | -0.07064 | 43.3% | -3.0552% | -15.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01977 | 130.4% | 2.5784% | 12.8% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.02636 | 73.9% | 1.9470% | 9.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00897 | 171.6% | 1.5388% | 7.7% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | 0.04509 | -32.3% | -1.4586% | -7.3% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.02915 | 48.9% | 1.4252% | 7.1% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | -0.02582 | -50.7% | 1.3092% | 6.5% |  |
| 2019-12-05 | DLTH@2015-11-20 | DLTH | 0.05127 | 24.6% | 1.2603% | 6.3% |  |
| 2020-09-03 | ZUO@2018-04-12 | ZUO | -0.03694 | -30.6% | 1.1310% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.01 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **14,982**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
