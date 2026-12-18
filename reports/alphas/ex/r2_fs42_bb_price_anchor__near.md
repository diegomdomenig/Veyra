# r2_fs42_bb_price_anchor__near

-|ln(anchor / close of t-1)|: proximity to the price the firm paid (the anchor as a support level), among anchor names.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.63 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.32 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 100% / 20% / -36% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.49 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.35 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.43% / -0.70% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.11 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.11 | -0.02 |
| residual Sharpe after momentum and reversal | 0.63 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.13 |
| rank IC x 100 | 0.02 | 0.07 |
| IC t-stat | 0.49 | 1.34 |
| P&L t-stat, gross, unsmoothed | 0.35 | -0.07 |
| Sharpe, gross, best-net half-life | 0.29 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.14 |
| best-net half-life | 10 | 5 |
| style R² | 0.14 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.32 | **0.63** | -0.13 | -0.19 | 0.11 |
| unsmoothed (h0) | 0.11 | 0.48 | -0.13 | -0.29 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.13 | -0.10 | 0.06 | 0.02 | -0.09 | -0.22 | 0.24 | -0.12 | -0.06 | 0.08 | -0.01 | 0.03 | 0.03 | -0.08 | 0.14 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | 0.11 | -2.52% | 2.63% | 20.9% |
| 2 | -0.24 | 0.25 | -0.71% | 1.21% | 9.6% |
| 5 | -0.07 | 0.32 | -0.20% | 0.84% | 6.7% |
| 10 | -0.05 | 0.29 | -0.14% | 0.65% | 5.1% |
| 20 | -0.09 | 0.22 | -0.22% | 0.51% | 4.0% |
| 40 | -0.17 | 0.12 | -0.39% | 0.41% | 3.3% |
| 60 | -0.25 | 0.03 | -0.55% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.01 | 0.05 | 0.02 | -0.00 | 0.02 | 0.03 | 0.01 | 0.02 | 0.04 | 0.03 | 0.05 | 0.05 | 0.05 | 0.04 | 0.01 | 0.04 | 0.03 | -0.00 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 2.00 | 1.51 | 2.09 | 0.74 | 1.88 | 1.48 |
| 2013 | 0.17 | 0.45 | -0.02 | 0.58 | -0.51 | 0.34 | -0.08 |
| 2014 | 0.04 | 0.18 | -0.43 | 0.00 | -1.55 | 0.42 | -0.08 |
| 2015 | 0.10 | 0.69 | 0.23 | 0.48 | -0.84 | 0.71 | 0.33 |
| 2016 | -0.16 | -0.29 | -0.80 | -0.75 | -2.06 | -0.29 | -0.72 |
| 2017 | -0.13 | 0.37 | -0.11 | -0.55 | -1.69 | 0.38 | -0.03 |
| 2018 | -0.08 | -0.67 | -1.10 | -0.97 | -2.06 | -0.94 | -1.29 |
| 2019 | -0.11 | 0.29 | -0.17 | 0.30 | -0.89 | 0.58 | 0.20 |
| 2020 | 0.04 | 0.17 | -0.06 | -0.13 | -0.60 | 0.08 | -0.15 |
| 2021 | 0.09 | 0.44 | 0.13 | 0.64 | -0.15 | 0.23 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.32

- Top 1% of name-days: 100% of the gross P&L (20% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.89% against 0.89%).
- Against the market: long side 1.55% a year (Sharpe 0.59), short side -0.68% (Sharpe -0.28; positive = its names lagged the market); long share 178%. Raw: long 9.43%, short -8.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.35% | 0.28 | 0.22 |
| mid | 21% | 0.19% | 0.11 | 0.31 |
| high | 39% | 0.35% | 0.16 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRTS@2009-01-02 | VRTS | -0.173% | -19.4% | 2179 |
| QDEL@2004-01-02 | QDEL | 0.168% | 18.8% | 1920 |
| DDS@2004-01-02 | DDS | -0.164% | -18.4% | 1592 |
| NTAP@2004-01-02 | NTAP | -0.146% | -16.4% | 2517 |
| HTI@2004-11-01 | HALO | -0.141% | -15.8% | 414 |
| AAWW@2006-05-31 | AAWW | 0.140% | 15.8% | 2431 |
| ASIXw@2016-09-15 | ASIX | -0.107% | -12.0% | 858 |
| FII@2004-01-02 | FHI | 0.105% | 11.8% | 2156 |
| TNET@2014-03-27 | TNET | -0.104% | -11.7% | 1674 |
| EDMC@2009-10-02 | EDMC | 0.104% | 11.7% | 147 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.01055 | 46.9% | -0.4948% | -5.6% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00923 | 50.4% | 0.4657% | 5.2% |  |
| 2019-08-02 | ACOR@2006-02-10 | ACOR | -0.00865 | -48.9% | 0.4231% | 4.8% |  |
| 2020-03-24 | DXC@2017-04-03 | DXC | -0.00991 | 40.2% | -0.3988% | -4.5% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | -0.01088 | 35.8% | -0.3894% | -4.4% |  |
| 2018-05-01 | PNR@2004-01-02 | PNR | 0.01129 | -33.4% | -0.3768% | -4.2% |  |
| 2020-03-17 | AAWW@2006-05-31 | AAWW | 0.01413 | 26.6% | 0.3762% | 4.2% |  |
| 2020-12-14 | ALXN@2004-01-02 | ALXN | 0.01278 | 29.2% | 0.3733% | 4.2% |  |
| 2020-03-31 | AAWW@2006-05-31 | AAWW | 0.02267 | 15.7% | 0.3555% | 4.0% |  |
| 2020-03-18 | NTGR@2004-01-02 | NTGR | -0.02727 | -12.8% | 0.3492% | 3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: -52% of the gross P&L (13% of the absolute contributions); top 10 names: -97%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.38% against 0.36%).
- Against the market: long side 1.19% a year (Sharpe 0.42), short side -0.84% (Sharpe -0.33; positive = its names lagged the market); long share 337%. Raw: long 9.08%, short -8.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.08% | 0.06 | 0.22 |
| mid | -46% | -0.16% | -0.09 | 0.31 |
| high | 123% | 0.44% | 0.19 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | -0.211% | -58.4% | 1392 |
| QDEL@2004-01-02 | QDEL | 0.169% | 46.9% | 670 |
| VRTS@2009-01-02 | VRTS | -0.168% | -46.5% | 1526 |
| NTAP@2004-01-02 | NTAP | -0.138% | -38.2% | 2164 |
| FII@2004-01-02 | FHI | 0.113% | 31.4% | 1028 |
| UEIC@2004-01-02 | UEIC | -0.108% | -30.0% | 2004 |
| MET@2004-01-02 | MET | -0.104% | -28.8% | 1458 |
| ASIXw@2016-09-15 | ASIX | -0.099% | -27.5% | 451 |
| IDTI@2004-01-02 | IDTI | 0.098% | 27.1% | 996 |
| EDMC@2009-10-02 | EDMC | 0.096% | 26.7% | 136 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-02-09 | VSTO@2015-02-10 | VSTO | -0.03166 | -18.6% | 0.5891% | 16.4% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | -0.01609 | 35.8% | -0.5760% | -16.0% |  |
| 2020-03-19 | DXC@2017-04-03 | DXC | -0.01424 | 33.9% | -0.4835% | -13.4% |  |
| 2020-03-24 | YUM@2004-01-02 | YUM | -0.01974 | 23.2% | -0.4589% | -12.7% |  |
| 2013-08-15 | VLTR@2004-07-29 | VLTR | 0.00805 | 54.8% | 0.4409% | 12.2% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.00928 | 46.9% | -0.4352% | -12.1% |  |
| 2020-12-14 | ALXN@2004-01-02 | ALXN | 0.01412 | 29.2% | 0.4123% | 11.4% |  |
| 2018-05-01 | PNR@2004-01-02 | PNR | 0.01212 | -33.4% | -0.4044% | -11.2% |  |
| 2020-03-17 | PBCT@2007-05-14 | PBCT | 0.02190 | 18.3% | 0.3999% | 11.1% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | -0.01094 | -35.2% | 0.3847% | 10.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.02 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **21,198**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
