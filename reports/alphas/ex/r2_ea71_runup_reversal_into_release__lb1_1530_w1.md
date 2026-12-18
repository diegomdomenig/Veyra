# r2_ea71_runup_reversal_into_release__lb1_1530_w1

EA71: minus the industry-relative move from the close of t-1 to 15:30 of t over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); W(1), regular reporters, JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.47 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.60 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 22% / -3% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 2.19 |
| IC t-stat (Newey-West, 10 lags) | 3.96 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0128 / 3.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.72 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -2.58 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 14.7% |
| cost-model cost a year | 9.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.29% / 0.21% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 28% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.42 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.48 | 0.34 |
| residual Sharpe after momentum and reversal | 0.47 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.45 |
| rank IC x 100 | 0.37 | 0.29 |
| IC t-stat | 3.96 | 2.66 |
| P&L t-stat, gross, unsmoothed | 1.72 | 1.16 |
| Sharpe, gross, best-net half-life | 0.56 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.23 |
| best-net half-life | 10 | 10 |
| style R² | 0.08 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.56 | **0.47** | -0.06 | 0.12 | 0.04 |
| unsmoothed (h0) | 0.48 | 0.48 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.11 | 0.03 | -0.03 | 0.00 | 0.05 | -0.06 | -0.22 | 0.01 | -0.12 | 0.07 | 0.06 | 0.00 | 0.07 | -0.03 | 0.08 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 0.48 | -2.73% | 5.71% | 45.3% |
| 2 | -0.49 | 0.18 | -2.16% | 2.86% | 22.7% |
| 5 | -0.25 | 0.45 | -0.78% | 2.08% | 16.5% |
| 10 | -0.18 | 0.56 | -0.49% | 1.85% | 14.7% |
| 20 | -0.59 | -0.02 | -1.32% | 1.08% | 8.6% |
| 40 | -0.59 | -0.21 | -1.08% | 0.50% | 3.9% |
| 60 | -0.66 | -0.31 | -1.21% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.15 | 0.00 | 0.07 | -0.18 | -0.02 | -0.08 | 0.11 | 0.05 | 0.08 | 0.01 | 0.05 | 0.12 | 0.08 | -0.17 | 0.01 | 0.02 | -0.04 | -0.15 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.25 | -0.47 | -1.23 | -0.39 | -1.60 | -0.47 | -1.23 |
| 2015 | 0.39 | 0.59 | -0.54 | 0.67 | -0.58 | 0.59 | -0.54 |
| 2016 | 0.57 | 0.20 | -0.74 | 1.36 | 0.28 | 0.20 | -0.74 |
| 2017 | 0.13 | 1.20 | -0.04 | 0.91 | -0.61 | 1.20 | -0.04 |
| 2018 | 0.50 | 0.67 | -0.25 | 0.58 | -0.33 | 0.67 | -0.25 |
| 2019 | 0.19 | 0.63 | -0.09 | -0.82 | -1.76 | 0.63 | -0.09 |
| 2020 | 0.58 | 1.33 | 0.69 | 0.89 | 0.02 | 1.33 | 0.69 |
| 2021 | 0.18 | 0.53 | -0.29 | 0.91 | -0.14 | 0.53 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.56

- Top 1% of name-days: 30% of the gross P&L (22% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.58% against 1.50%).
- Against the market: long side 1.29% a year (Sharpe 0.59), short side 0.21% (Sharpe 0.10; positive = its names lagged the market); long share 86%. Raw: long 4.99%, short -3.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | -0.33% | -0.20 | 0.18 |
| mid | 86% | 1.29% | 0.87 | 0.19 |
| high | 36% | 0.54% | 0.39 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EGBN@2004-01-02 | EGBN | -0.137% | -9.1% | 984 |
| SCH@2004-01-02 | SCHW | 0.134% | 8.9% | 986 |
| SFBS@2014-05-14 | SFBS | -0.133% | -8.9% | 890 |
| IRBT@2005-11-09 | IRBT | 0.114% | 7.6% | 1237 |
| HBHC@2004-01-02 | HWC | -0.105% | -7.0% | 836 |
| CPHD@2004-01-02 |  | 0.098% | 6.5% | 361 |
| CREE@2004-01-02 | CREE | -0.093% | -6.2% | 569 |
| CMA@2004-01-02 | CMA | 0.079% | 5.3% | 1018 |
| SABR@2014-04-17 | SABR | -0.073% | -4.9% | 326 |
| RCII@2004-01-02 | RCII | 0.073% | 4.8% | 701 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-07-15 | EGBN@2004-01-02 | EGBN | -0.11468 | 9.0% | -1.0320% | -6.9% |  |
| 2019-10-15 | UNH@2004-01-02 | UNH | 0.10552 | 8.2% | 0.8610% | 5.7% |  |
| 2020-01-16 | HOMB@2006-06-23 | HOMB | -0.09436 | 6.4% | -0.6079% | -4.0% |  |
| 2020-07-15 | UMPQ@2004-01-02 | UMPQ | 0.11037 | 5.5% | 0.6024% | 4.0% |  |
| 2016-04-14 | ABER@2004-01-02 | DDC | 0.06846 | -8.5% | -0.5846% | -3.9% |  |
| 2020-01-16 | BK@2004-01-02 | BK | -0.07316 | -7.8% | 0.5730% | 3.8% |  |
| 2020-04-17 | LLNW@2007-06-08 | LLNW | -0.04179 | -13.6% | 0.5693% | 3.8% |  |
| 2018-04-17 | SFBS@2014-05-14 | SFBS | -0.14019 | 3.7% | -0.5165% | -3.4% |  |
| 2018-07-19 | RECN@2004-01-02 | RECN | -0.02896 | -17.2% | 0.4981% | 3.3% |  |
| 2020-04-14 | FCBP@2004-01-02 | PACW | -0.08502 | -5.8% | 0.4949% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 11% of the gross P&L (20% of the absolute contributions); top 10 names: -40%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 3.45% against 3.05%).
- Against the market: long side 2.12% a year (Sharpe 0.47), short side 0.93% (Sharpe 0.20; positive = its names lagged the market); long share 69%. Raw: long 4.82%, short -1.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.49% | 0.12 | 0.09 |
| mid | 35% | 1.07% | 0.32 | 0.09 |
| high | 49% | 1.48% | 0.46 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KRNT@2015-04-02 | KRNT | -0.327% | -10.7% | 20 |
| NVAX@2004-01-02 | NVAX | -0.321% | -10.5% | 11 |
| HIBB@2004-01-02 | HIBB | -0.302% | -9.9% | 6 |
| XONE@2013-02-07 | XONE | 0.299% | 9.8% | 15 |
| FL@2004-01-02 | FL | -0.291% | -9.5% | 14 |
| ECPG@2004-01-02 | ECPG | 0.288% | 9.4% | 45 |
| VRAY@2016-03-31 | VRAY | -0.273% | -9.0% | 6 |
| LXU@2004-01-02 | LXU | -0.272% | -8.9% | 26 |
| MYGN@2004-01-02 | MYGN | -0.269% | -8.8% | 67 |
| ENV@2010-07-29 | ENV | 0.258% | 8.4% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.09144 | 33.8% | -3.0908% | -10.1% |  |
| 2021-08-12 | XONE@2013-02-07 | XONE | 0.06819 | 45.1% | 3.0779% | 10.1% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.04606 | 62.5% | -2.8805% | -9.4% |  |
| 2018-05-25 | FL@2004-01-02 | FL | -0.14070 | 20.2% | -2.8359% | -9.3% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.05006 | -54.0% | -2.7035% | -8.9% |  |
| 2018-05-24 | LXFT@2013-06-26 | LXFT | -0.09956 | -24.4% | 2.4314% | 8.0% |  |
| 2016-11-11 | NVDA@2004-01-02 | NVDA | 0.07969 | 29.8% | 2.3754% | 7.8% |  |
| 2020-05-13 | CODX@2017-07-12 | CODX | 0.05758 | 37.8% | 2.1793% | 7.1% |  |
| 2016-11-10 | ECPG@2004-01-02 | ECPG | 0.05934 | 34.6% | 2.0547% | 6.7% |  |
| 2016-05-19 | AEOS@2004-01-02 | AEO | 0.10744 | 18.3% | 1.9658% | 6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.43 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **69,470**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
