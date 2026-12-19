# r2_sh79_flow_in_constrained_names__in_cilo_fails

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; -M_10(a) inside the bottom third of the fails-only CI over 126 dates (SH77's main index; gated).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.18** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.05 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.17 / 1.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 16% / 5% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.21 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.41% / -0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.18 | 0.86 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.89 | 0.65 |
| residual Sharpe after momentum and reversal | 1.05 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 0.85 |
| rank IC x 100 | 0.05 | 0.04 |
| IC t-stat | 1.21 | 0.87 |
| P&L t-stat, gross, unsmoothed | 2.80 | 2.03 |
| Sharpe, gross, best-net half-life | 1.18 | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.18 | **1.05** | 0.02 | 0.04 | 0.03 |
| unsmoothed (h0) | 0.89 | 0.79 | 0.02 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.12 | -0.02 | -0.00 | -0.00 | 0.07 | 0.05 | -0.15 | -0.01 | 0.11 | -0.05 | -0.03 | 0.04 | -0.00 | 0.07 | 0.08 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.89 | 0.89 | -2.36% | 3.22% | 25.6% |
| 2 | -0.88 | 0.93 | -1.09% | 1.99% | 15.8% |
| 5 | -0.44 | 1.04 | -0.52% | 1.52% | 12.1% |
| 10 | -0.13 | 1.13 | -0.16% | 1.21% | 9.6% |
| 20 | 0.10 | 1.17 | 0.12% | 0.95% | 7.6% |
| 40 | 0.28 | 1.18 | 0.32% | 0.76% | 6.0% |
| 60 | 0.36 | 1.18 | 0.41% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.07 | 0.02 | 0.04 | 0.05 | 0.11 | 0.12 | 0.10 | 0.09 | 0.10 | 0.09 | 0.10 | 0.08 | 0.07 | 0.04 | 0.03 | 0.05 | 0.03 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 2.32 | 1.32 | 1.07 | -2.24 | 2.47 | 1.55 |
| 2013 | 0.23 | 1.84 | 0.61 | 1.87 | -2.20 | 1.60 | 0.46 |
| 2014 | 0.25 | 1.50 | 0.45 | 1.37 | -2.10 | 1.46 | 0.49 |
| 2015 | 0.02 | 0.87 | -0.11 | 0.53 | -2.45 | 1.12 | 0.24 |
| 2016 | 0.01 | 1.18 | 0.20 | 2.27 | -0.73 | 1.36 | 0.46 |
| 2017 | 0.16 | -0.09 | -1.05 | 2.16 | -1.15 | -0.18 | -1.07 |
| 2018 | -0.09 | 1.50 | 0.53 | -0.07 | -3.17 | 1.24 | 0.35 |
| 2019 | -0.09 | 1.09 | 0.28 | -0.76 | -3.31 | 0.98 | 0.21 |
| 2020 | -0.07 | 0.29 | -0.32 | 0.65 | -1.08 | 0.35 | -0.20 |
| 2021 | 0.08 | 2.22 | 1.36 | 0.86 | -1.53 | 2.30 | 1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.18

- Top 1% of name-days: 59% of the gross P&L (16% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 1.30% against 1.32%).
- Against the market: long side 1.40% a year (Sharpe 0.73), short side -0.09% (Sharpe -0.05; positive = its names lagged the market); long share 107%. Raw: long 9.28%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.41% | 0.49 | 0.34 |
| mid | 39% | 0.52% | 0.72 | 0.29 |
| high | 30% | 0.40% | 0.61 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WXS@2005-02-16 | WEX | 0.043% | 3.2% | 2517 |
| VVI@2004-01-02 | VVI | -0.040% | -3.0% | 2490 |
| AMKR@2004-01-02 | AMKR | 0.037% | 2.8% | 1605 |
| CDIS@2004-01-02 | HLX | 0.036% | 2.7% | 1345 |
| WAL@2005-06-30 | WAL | 0.035% | 2.7% | 2501 |
| IBKR@2007-05-04 | IBKR | -0.035% | -2.7% | 2517 |
| MWD@2004-01-02 | MS | -0.035% | -2.6% | 2517 |
| UCTT@2004-03-25 | UCTT | 0.030% | 2.3% | 1196 |
| CRS@2004-01-02 | CRS | 0.029% | 2.2% | 2321 |
| HUN@2005-02-11 | HUN | -0.029% | -2.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-21 | NNVC@2013-09-25 | NNVC | 0.00666 | 33.6% | 0.2239% | 1.7% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00186 | 101.1% | 0.1885% | 1.4% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.00417 | -44.4% | -0.1851% | -1.4% |  |
| 2021-03-04 | CNAC@2017-08-10 | DMTK | 0.00928 | -17.2% | -0.1595% | -1.2% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | -0.00226 | -69.3% | 0.1567% | 1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00107 | 146.0% | -0.1559% | -1.2% |  |
| 2020-05-07 | SPAR@2004-01-02 | SPAR | -0.00692 | 22.0% | -0.1525% | -1.2% |  |
| 2020-03-09 | CDIS@2004-01-02 | HLX | -0.00327 | -44.3% | 0.1448% | 1.1% |  |
| 2020-03-19 | RRR@2016-04-27 | RRR | 0.00269 | 53.7% | 0.1447% | 1.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00151 | -89.9% | -0.1358% | -1.0% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.89

- Top 1% of name-days: 56% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 1.25% against 1.12%).
- Against the market: long side 1.13% a year (Sharpe 0.53), short side -0.02% (Sharpe -0.01; positive = its names lagged the market); long share 102%. Raw: long 9.01%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.76% | 0.75 | 0.36 |
| mid | 22% | 0.24% | 0.31 | 0.28 |
| high | 11% | 0.12% | 0.17 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.086% | -7.7% | 274 |
| ENSG@2007-11-09 | ENSG | 0.055% | 4.9% | 2122 |
| LNC@2004-01-02 | LNC | -0.047% | -4.2% | 1010 |
| VRTU@2007-08-03 |  | 0.045% | 4.1% | 1013 |
| ASIXw@2016-09-15 | ASIX | 0.044% | 3.9% | 763 |
| DXPE@2004-01-02 | DXPE | -0.041% | -3.6% | 835 |
| NXTM@2005-10-27 | NXTM | 0.040% | 3.6% | 1111 |
| COP@2004-01-02 | COP | -0.040% | -3.5% | 1342 |
| CADE@2017-04-13 | CADE | 0.039% | 3.5% | 203 |
| LXU@2004-01-02 | LXU | -0.038% | -3.4% | 665 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00369 | 230.9% | -0.8524% | -7.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00400 | 146.0% | -0.5848% | -5.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00330 | 101.1% | 0.3334% | 3.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00285 | -89.9% | -0.2563% | -2.3% | yes |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00303 | 84.2% | -0.2548% | -2.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00250 | 92.6% | -0.2312% | -2.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00167 | 130.4% | -0.2175% | -2.0% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00364 | 59.8% | 0.2174% | 2.0% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | 0.00357 | 59.0% | 0.2108% | 1.9% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00350 | -54.7% | -0.1914% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.02 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **82,210**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
