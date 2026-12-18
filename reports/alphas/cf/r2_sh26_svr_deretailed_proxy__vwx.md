# r2_sh26_svr_deretailed_proxy__vwx

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; w = 10, days weighted by TV, the earnings-reaction days (five sessions from each release) blanked (both helped).

Family SH, catalogue idea SH26; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | -0.95 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.53 / -0.95 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.21 / -0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -131% / 13% / -47% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.94 |
| IC t-stat (Newey-West, 10 lags) | -1.13 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0016 / -1.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / -0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.42 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.95 | -1.05 |
| residual Sharpe after momentum and reversal | 0.53 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 0.81 |
| rank IC x 100 | -0.16 | -0.18 |
| IC t-stat | -1.13 | -1.04 |
| P&L t-stat, gross, unsmoothed | -1.49 | -1.54 |
| Sharpe, gross, best-net half-life | 0.56 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.53** | 0.03 | 0.02 | 0.01 |
| unsmoothed (h0) | -0.95 | -0.95 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.20 | -0.08 | 0.04 | -0.02 | -0.22 | 0.07 | -0.12 | -0.07 | 0.21 | -0.08 | 0.17 | 0.11 | 0.11 | -0.15 | 0.17 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.56 | -0.95 | -5.07% | 3.47% | 27.5% |
| 2 | -2.79 | -1.00 | -3.83% | 2.21% | 17.6% |
| 5 | -1.94 | -0.74 | -2.59% | 1.35% | 10.7% |
| 10 | -1.41 | -0.39 | -1.87% | 1.11% | 8.8% |
| 20 | -0.77 | 0.10 | -1.04% | 0.93% | 7.4% |
| 40 | -0.26 | 0.44 | -0.39% | 0.81% | 6.4% |
| 60 | -0.04 | 0.56 | -0.07% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.13 | -0.11 | -0.06 | -0.03 | 0.03 | -0.02 | -0.03 | -0.03 | 0.06 | 0.07 | 0.09 | 0.02 | 0.01 | 0.04 | 0.09 | 0.13 | 0.18 | 0.18 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.03 | 0.83 | 0.17 | -0.27 | -2.80 | 0.83 | 0.17 |
| 2023 | -0.36 | 0.32 | -0.22 | -1.70 | -4.40 | 0.32 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: -131% of the gross P&L (13% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 1.73% against 0.94%).
- Against the market: long side 0.94% a year (Sharpe 1.01), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 103%. Raw: long 1.85%, short -0.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.00 | 0.35 |
| mid | -14% | -0.13% | -0.09 | 0.33 |
| high | 113% | 1.06% | 1.24 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | -0.437% | -46.6% | 42 |
| CENX@2004-01-02 | CENX | -0.182% | -19.4% | 436 |
| RXRX@2021-04-16 | RXRX | -0.182% | -19.4% | 108 |
| PCT@2021-03-18 | PCT | 0.160% | 17.0% | 67 |
| SMCI@2007-03-29 | SMCI | -0.133% | -14.2% | 332 |
| UPST@2020-12-16 | UPST | 0.121% | 13.0% | 483 |
| YMAB@2018-09-21 | YMAB | -0.114% | -12.2% | 210 |
| AEHR@2004-01-02 | AEHR | 0.112% | 12.0% | 501 |
| EBIX@2004-01-02 | EBIX | 0.110% | 11.7% | 482 |
| OM@2020-09-15 | OM | 0.107% | 11.4% | 103 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00375 | 259.7% | -0.9738% | -52.2% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00208 | 99.7% | -0.2076% | -11.1% |  |
| 2023-08-04 | DEPO@2004-01-02 | ASRT | -0.00423 | -45.6% | 0.1929% | 10.4% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | -0.00378 | 50.6% | -0.1916% | -10.3% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00113 | 165.7% | -0.1875% | -10.1% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00249 | 66.3% | 0.1654% | 8.9% |  |
| 2022-08-11 | FHC@2007-07-09 | VERU | 0.00426 | 36.0% | 0.1534% | 8.2% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00157 | 97.0% | -0.1522% | -8.2% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00168 | 82.8% | -0.1388% | -7.4% |  |
| 2022-05-10 | UPST@2020-12-16 | UPST | -0.00232 | -56.4% | 0.1309% | 7.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.95

- Top 1% of name-days: 68% of the gross P&L (11% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe -0.85 (return a year -1.11% against -1.35%).
- Against the market: long side -0.26% a year (Sharpe -0.22), short side -1.08% (Sharpe -0.88; positive = its names lagged the market); long share 19%. Raw: long 0.67%, short -2.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | -0.74% | -0.72 | 0.33 |
| mid | 73% | -0.98% | -0.95 | 0.33 |
| high | -27% | 0.37% | 0.44 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FHC@2007-07-09 | VERU | 0.174% | -12.9% | 124 |
| RSVA@2021-01-05 | ENVX | -0.144% | 10.6% | 421 |
| MARA@2014-07-28 | MARA | 0.136% | -10.0% | 410 |
| VTYX@2021-10-21 | VTYX | -0.122% | 9.1% | 158 |
| TMDX@2019-05-02 | TMDX | -0.117% | 8.7% | 437 |
| OMI@2004-01-02 | OMI | 0.111% | -8.2% | 437 |
| SNTA@2007-02-06 | MDGL | 0.109% | -8.1% | 437 |
| BBBY@2004-01-02 | BBBY | -0.106% | 7.8% | 159 |
| PRTA@2012-12-21 | PRTA | 0.104% | -7.7% | 437 |
| IRTC@2016-10-20 | IRTC | -0.088% | 6.5% | 437 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00087 | 268.1% | 0.2329% | -8.7% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00095 | 198.9% | 0.1889% | -7.0% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00219 | 65.6% | -0.1436% | 5.3% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00050 | 259.7% | -0.1298% | 4.8% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00161 | -80.6% | -0.1295% | 4.8% | yes |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00130 | 92.9% | 0.1205% | -4.5% |  |
| 2023-08-10 | KORS@2011-12-15 | CPRI | -0.00210 | 55.7% | -0.1168% | 4.3% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00095 | 118.4% | -0.1122% | 4.2% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | 0.00190 | -56.9% | -0.1081% | 4.0% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00131 | -80.4% | -0.1057% | 3.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | -0.16 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **4,712**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
