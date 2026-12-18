# r2_pa20_midspectrum_pc_flow__k2_30_1530

Continuation of PCs 2-30 with the partial day as the newer of 2 days (does the upper mid band add to the main factors?).

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 13% / 13% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.03 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.81 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -1.35 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 12.8% |
| cost-model cost a year | 5.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.56% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.61 |
| residual Sharpe after momentum and reversal | 0.71 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.62 |
| rank IC x 100 | -0.00 | 0.03 |
| IC t-stat | -0.03 | 0.17 |
| P&L t-stat, gross, unsmoothed | 1.41 | 1.84 |
| Sharpe, gross, best-net half-life | 0.34 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.71** | -0.06 | -0.19 | 0.06 |
| unsmoothed (h0) | 0.46 | 0.71 | -0.06 | -0.19 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.26 | -0.00 | 0.10 | -0.05 | -0.06 | 0.52 | 0.32 | 0.27 | 0.22 | -0.28 | -0.33 | -0.21 | -0.21 | 0.19 | 0.47 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.81 | 0.46 | -11.16% | 12.27% | 97.4% |
| 2 | -2.34 | 0.08 | -7.16% | 7.15% | 56.7% |
| 5 | -1.65 | -0.01 | -5.15% | 4.87% | 38.6% |
| 10 | -1.17 | 0.04 | -3.67% | 3.53% | 28.0% |
| 20 | -0.74 | 0.14 | -2.34% | 2.55% | 20.3% |
| 40 | -0.40 | 0.26 | -1.30% | 1.88% | 14.9% |
| 60 | -0.22 | 0.34 | -0.73% | 1.61% | 12.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.11 | -0.18 | -0.04 | 0.02 | -0.01 | 0.12 | 0.11 | 0.07 | 0.05 | 0.04 | 0.07 | -0.03 | 0.10 | 0.27 | 0.10 | 0.09 | -0.04 | -0.04 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.13 | -6.28 | 0.13 | -6.28 | 0.13 | -0.74 |
| 2013 | -0.07 | -0.25 | -8.33 | -0.25 | -8.33 | -0.04 | -1.09 |
| 2014 | 0.32 | 1.97 | -3.55 | 1.97 | -3.55 | 2.12 | 1.57 |
| 2015 | -0.46 | -0.54 | -4.92 | -0.54 | -4.92 | 1.46 | 1.04 |
| 2016 | -0.59 | -1.07 | -5.74 | -1.07 | -5.74 | -0.41 | -1.14 |
| 2017 | 0.30 | 0.89 | -4.33 | 0.89 | -4.33 | 0.29 | -0.39 |
| 2018 | 0.14 | 0.54 | -5.10 | 0.54 | -5.10 | -0.48 | -1.26 |
| 2019 | 0.57 | 1.82 | -2.73 | 1.82 | -2.73 | -0.31 | -0.99 |
| 2020 | -0.06 | 1.11 | -1.22 | 1.11 | -1.22 | 0.38 | 0.06 |
| 2021 | -0.27 | -0.12 | -3.83 | -0.12 | -3.83 | -0.27 | -0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: 64% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.41% against 1.36%).
- Against the market: long side 0.78% a year (Sharpe 0.48), short side 0.58% (Sharpe 0.34; positive = its names lagged the market); long share 57%. Raw: long 8.66%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.14% | 0.11 | 0.35 |
| mid | 51% | 0.69% | 0.54 | 0.34 |
| high | 39% | 0.52% | 0.41 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 | STMP | 0.054% | 4.0% | 2408 |
| RUBI@2014-04-02 | MGNI | 0.042% | 3.1% | 939 |
| W@2014-10-02 | W | 0.039% | 2.9% | 1572 |
| SABR@2014-04-17 | SABR | 0.035% | 2.6% | 1698 |
| RVNC@2014-02-06 | RVNC | -0.031% | -2.3% | 1509 |
| Z@2011-07-20 | Z | 0.031% | 2.3% | 2318 |
| SEDG@2015-03-26 | SEDG | 0.030% | 2.2% | 1446 |
| PAAS@2004-01-02 | PAAS | -0.029% | -2.1% | 2517 |
| IVC@2004-01-02 | IVC | 0.029% | 2.1% | 1761 |
| ZAGG@2009-11-10 | ZAGG | -0.029% | -2.1% | 1083 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00140 | 295.4% | -0.4135% | -3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00132 | 171.6% | 0.2258% | 1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00101 | 172.2% | -0.1742% | -1.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00114 | 151.2% | -0.1725% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00067 | 230.9% | 0.1546% | 1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00084 | 170.8% | -0.1440% | -1.1% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00212 | 65.2% | 0.1381% | 1.0% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00138 | 92.8% | -0.1283% | -0.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00045 | 281.1% | -0.1274% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00087 | 145.0% | 0.1264% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.05 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **37,984**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
