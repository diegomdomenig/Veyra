# r2_fs78_opinc_reclass_shift__down_anyni

Downward leg only, no net-income condition.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.04 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.04 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2000% / 38% / -438% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 2.54 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0041 / 1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.44 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.83% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.72% / 0.56% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | -0.04 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.14 | -0.12 |
| residual Sharpe after momentum and reversal | -0.04 | -0.10 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | -0.04 |
| rank IC x 100 | 0.45 | 0.24 |
| IC t-stat | 2.54 | 1.67 |
| P&L t-stat, gross, unsmoothed | -0.44 | -0.36 |
| Sharpe, gross, best-net half-life | -0.06 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.18 |
| best-net half-life | 5 | 5 |
| style R² | 0.03 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.06 | **-0.04** | 0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | -0.14 | -0.11 | 0.00 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | 0.08 | 0.02 | -0.06 | 0.12 | 0.04 | 0.06 | 0.01 | -0.06 | 0.02 | 0.03 | -0.01 | 0.02 | 0.00 | 0.03 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | -0.14 | -1.16% | 0.46% | 3.7% |
| 2 | -0.32 | -0.13 | -1.06% | 0.40% | 3.2% |
| 5 | -0.25 | -0.06 | -0.83% | 0.38% | 3.0% |
| 10 | -0.28 | -0.10 | -0.93% | 0.36% | 2.9% |
| 20 | -0.34 | -0.16 | -1.11% | 0.35% | 2.8% |
| 40 | -0.38 | -0.20 | -1.22% | 0.33% | 2.6% |
| 60 | -0.43 | -0.25 | -1.36% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.45 | 0.44 | 0.48 | 0.49 | 0.49 | 0.48 | 0.46 | 0.49 | 0.47 | 0.48 | 0.48 | 0.48 | 0.46 | 0.45 | 0.44 | 0.42 | 0.45 | 0.40 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -0.38 | -0.56 | -0.30 | -0.51 | -0.38 | -0.56 |
| 2013 | 0.82 | 0.07 | -0.21 | 0.33 | 0.01 | 0.07 | -0.21 |
| 2014 | 0.05 | 1.09 | 0.81 | 0.99 | 0.67 | 1.09 | 0.81 |
| 2015 | 0.56 | -1.52 | -1.75 | -1.54 | -1.81 | -1.52 | -1.75 |
| 2016 | 0.42 | 0.15 | -0.07 | 0.28 | 0.04 | 0.15 | -0.07 |
| 2017 | -0.09 | 0.63 | 0.41 | 0.46 | 0.22 | 0.63 | 0.41 |
| 2018 | 0.25 | 0.38 | 0.18 | 0.21 | -0.00 | 0.38 | 0.18 |
| 2019 | 1.09 | 1.39 | 1.18 | 1.01 | 0.77 | 1.39 | 1.18 |
| 2020 | 0.12 | 0.50 | 0.34 | 0.12 | -0.06 | 0.50 | 0.34 |
| 2021 | 1.60 | -1.97 | -2.11 | -1.79 | -1.95 | -1.97 | -2.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.06

- Top 1% of name-days: -2000% of the gross P&L (38% of the absolute contributions); top 10 names: -438%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.13% against -0.20%).
- Against the market: long side -0.72% a year (Sharpe -0.19), short side 0.56% (Sharpe 0.28; positive = its names lagged the market); long share 454%. Raw: long 6.78%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -506% | 1.02% | 0.53 | 0.33 |
| mid | -14% | 0.03% | 0.01 | 0.34 |
| high | 620% | -1.25% | -0.66 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RH@2012-11-02 | RH | 0.238% | -118.7% | 2004 |
| DGI@2009-05-14 |  | 0.233% | -115.9% | 1428 |
| FNKO@2017-11-02 | FNKO | -0.232% | 115.6% | 303 |
| BEAT@2008-03-19 |  | 0.218% | -108.4% | 955 |
| IRTC@2016-10-20 | IRTC | 0.212% | -105.7% | 997 |
| CWH@2016-10-07 | CWH | 0.208% | -103.5% | 1019 |
| TLRY@2018-07-19 | TLRY | 0.202% | -100.3% | 588 |
| MDR@2004-01-02 | MDR | -0.192% | 95.7% | 1525 |
| MCP@2010-07-29 | MCP | -0.180% | 89.6% | 484 |
| COHU@2004-01-02 | COHU | 0.173% | -86.2% | 955 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-05-08 | MYGN@2004-01-02 | MYGN | 0.04073 | -21.4% | -0.8697% | 43.3% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | 0.01815 | -47.8% | -0.8669% | 43.2% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.01625 | 50.9% | 0.8272% | -41.2% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.01634 | -49.7% | -0.8116% | 40.4% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | 0.01300 | 58.3% | 0.7575% | -37.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.01064 | 68.6% | 0.7303% | -36.4% |  |
| 2012-02-02 | GMCR@2004-01-02 | GMCR | 0.02923 | 23.8% | 0.6971% | -34.7% |  |
| 2012-02-16 | ITRI@2004-01-02 | ITRI | 0.03391 | 20.2% | 0.6866% | -34.2% |  |
| 2021-02-09 | TLRY@2018-07-19 | TLRY | 0.01606 | 40.7% | 0.6546% | -32.6% |  |
| 2020-03-17 | DBD@2004-01-02 | DBD | 0.01315 | 49.4% | 0.6492% | -32.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: -850% of the gross P&L (38% of the absolute contributions); top 10 names: -270%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.37% against -0.46%).
- Against the market: long side -0.95% a year (Sharpe -0.25), short side 0.53% (Sharpe 0.26; positive = its names lagged the market); long share 228%. Raw: long 6.73%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -174% | 0.80% | 0.42 | 0.32 |
| mid | -1% | 0.00% | 0.00 | 0.33 |
| high | 275% | -1.26% | -0.67 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DGI@2009-05-14 |  | 0.277% | -60.3% | 1428 |
| RH@2012-11-02 | RH | 0.236% | -51.6% | 1984 |
| BEAT@2008-03-19 |  | 0.229% | -49.8% | 935 |
| FNKO@2017-11-02 | FNKO | -0.224% | 48.9% | 283 |
| IRTC@2016-10-20 | IRTC | 0.223% | -48.6% | 977 |
| EB@2018-09-20 | EB | 0.195% | -42.5% | 568 |
| MCP@2010-07-29 | MCP | -0.176% | 38.3% | 484 |
| CWH@2016-10-07 | CWH | 0.161% | -35.1% | 999 |
| LTHM@2018-10-11 | LTHM | 0.160% | -35.0% | 568 |
| WFR@2004-01-02 | SUNE | 0.156% | -34.0% | 671 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.01692 | 50.9% | 0.8614% | -18.8% |  |
| 2019-05-08 | MYGN@2004-01-02 | MYGN | 0.04021 | -21.4% | -0.8586% | 18.7% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | 0.01768 | -47.8% | -0.8443% | 18.4% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.01692 | -49.7% | -0.8405% | 18.4% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | 0.01283 | 58.3% | 0.7473% | -16.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.01027 | 68.6% | 0.7044% | -15.4% |  |
| 2012-02-02 | GMCR@2004-01-02 | GMCR | 0.02951 | 23.8% | 0.7037% | -15.4% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | 0.01253 | 55.9% | 0.7000% | -15.3% |  |
| 2012-02-16 | ITRI@2004-01-02 | ITRI | 0.03395 | 20.2% | 0.6872% | -15.0% |  |
| 2021-02-09 | TLRY@2018-07-19 | TLRY | 0.01683 | 40.7% | 0.6857% | -15.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.40 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **40,686**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
