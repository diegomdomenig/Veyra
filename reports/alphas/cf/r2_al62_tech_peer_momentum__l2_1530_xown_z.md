# r2_al62_tech_peer_momentum__l2_1530_xown_z

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 2 sessions ending at 15:30 of t (row t-1 plus the partial day), all peers, residual on own, winsorised z in place of rank.

Family AL, catalogue idea AL62; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.13** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.16 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.99 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 77% / 15% / 17% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.28 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | 1.22% |
| daily turnover | 12.6% |
| cost-model cost a year | 5.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 2.57% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.87 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.78 | -0.05 |
| residual Sharpe after momentum and reversal | 1.16 | 1.11 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.72 |
| rank IC x 100 | -0.07 | -0.32 |
| IC t-stat | -0.28 | -1.13 |
| P&L t-stat, gross, unsmoothed | 1.11 | -0.07 |
| Sharpe, gross, best-net half-life | 1.11 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.13 | **1.16** | 0.01 | -0.09 | 0.02 |
| unsmoothed (h0) | 0.78 | 0.85 | -0.06 | -0.09 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.04 | -0.02 | 0.10 | 0.00 | -0.01 | 0.03 | 0.00 | -0.09 | 0.07 | -0.05 | 0.01 | 0.02 | 0.01 | 0.02 | 0.04 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.76 | 0.78 | -10.73% | 12.71% | 100.9% |
| 2 | -2.09 | 0.53 | -5.85% | 7.09% | 56.3% |
| 5 | -0.94 | 0.83 | -2.66% | 4.76% | 37.8% |
| 10 | -0.42 | 0.88 | -1.20% | 3.47% | 27.5% |
| 20 | -0.12 | 0.85 | -0.34% | 2.53% | 20.1% |
| 40 | 0.40 | 1.13 | 1.18% | 1.87% | 14.8% |
| 60 | 0.44 | 1.11 | 1.22% | 1.59% | 12.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.09 | 0.15 | -0.12 | -0.04 | 0.08 | 0.06 | 0.46 | 0.34 | 0.28 | 0.24 | 0.08 | 0.08 | 0.01 | 0.21 | -0.28 | -0.53 | -0.20 | -0.13 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.03 | 0.81 | 0.13 | 1.07 | -3.29 | 0.58 | -0.00 |
| 2023 | -0.17 | 1.47 | 0.70 | 0.47 | -4.25 | 1.82 | 1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.13

- Top 1% of name-days: 77% of the gross P&L (15% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 2.49% against 3.30%).
- Against the market: long side 1.29% a year (Sharpe 0.33), short side 1.99% (Sharpe 0.53; positive = its names lagged the market); long share 39%. Raw: long 2.17%, short 1.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 122% | 4.01% | 1.97 | 0.26 |
| mid | -39% | -1.27% | -0.73 | 0.32 |
| high | 17% | 0.56% | 0.38 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.857% | 26.0% | 210 |
| CRTX@2019-05-09 | CRTX | -0.455% | -13.8% | 39 |
| RXDX@2021-03-12 |  | 0.436% | 13.2% | 187 |
| GRPN@2011-11-04 | GRPN | 0.424% | 12.9% | 376 |
| RSVA@2021-01-05 | ENVX | -0.404% | -12.2% | 500 |
| ARQT@2020-01-31 | ARQT | -0.329% | -10.0% | 42 |
| SGFY@2021-02-11 |  | 0.322% | 9.8% | 231 |
| SNTA@2007-02-06 | MDGL | -0.318% | -9.6% | 501 |
| TMDX@2019-05-02 | TMDX | 0.313% | 9.5% | 321 |
| ENTA@2013-03-21 | ENTA | -0.269% | -8.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.01203 | 135.8% | 1.6338% | 24.9% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00484 | 165.7% | 0.8022% | 12.2% |  |
| 2022-05-04 | TMDX@2019-05-02 | TMDX | 0.01518 | 40.3% | 0.6123% | 9.3% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00208 | 268.1% | -0.5579% | -8.5% |  |
| 2022-11-02 | CDLX@2018-02-09 | CDLX | 0.00969 | -53.4% | -0.5174% | -7.9% |  |
| 2022-11-03 | CDLX@2018-02-09 | CDLX | 0.01747 | 24.6% | 0.4301% | 6.6% |  |
| 2022-11-10 | CDLX@2018-02-09 | CDLX | 0.01175 | 33.2% | 0.3905% | 6.0% |  |
| 2023-11-07 | TMDX@2019-05-02 | TMDX | -0.00697 | 51.2% | -0.3565% | -5.4% |  |
| 2023-09-07 | YEXT@2017-04-13 | YEXT | -0.01272 | -27.9% | 0.3544% | 5.4% |  |
| 2023-10-03 | GRPN@2011-11-04 | GRPN | -0.03464 | -9.9% | 0.3431% | 5.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.78

- Top 1% of name-days: 124% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.90% against 2.23%).
- Against the market: long side 0.41% a year (Sharpe 0.12), short side 1.85% (Sharpe 0.61; positive = its names lagged the market); long share 18%. Raw: long 1.32%, short 0.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 2.07% | 1.36 | 0.25 |
| mid | -16% | -0.37% | -0.21 | 0.31 |
| high | 24% | 0.53% | 0.34 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.419% | -18.8% | 501 |
| IMGN@2004-01-02 | IMGN | 0.268% | 12.0% | 210 |
| RUN@2015-08-05 | RUN | 0.265% | 11.9% | 501 |
| ILMN@2004-01-02 | ILMN | -0.243% | -10.9% | 501 |
| NVAX@2004-01-02 | NVAX | -0.233% | -10.4% | 501 |
| AERI@2013-10-25 |  | 0.231% | 10.3% | 226 |
| TWST@2018-10-31 | TWST | -0.228% | -10.2% | 501 |
| LPSN@2004-01-02 | LPSN | 0.223% | 10.0% | 314 |
| BTAI@2018-03-08 | BTAI | 0.219% | 9.8% | 188 |
| PRTA@2012-12-21 | PRTA | 0.205% | 9.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00290 | 268.1% | -0.7773% | -17.5% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00409 | 135.8% | 0.5553% | 12.5% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00219 | 198.9% | 0.4363% | 9.8% |  |
| 2023-10-13 | SGH@2017-05-24 | SGH | -0.00922 | -44.4% | 0.4098% | 9.2% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00333 | -83.1% | -0.2767% | -6.2% | yes |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00294 | 87.5% | 0.2576% | 5.8% |  |
| 2023-11-21 | SVFC@2021-03-09 | SYM | -0.00635 | 40.2% | -0.2551% | -5.7% |  |
| 2022-06-07 | MRTX@2013-07-15 | MRTX | 0.00660 | 36.4% | 0.2405% | 5.4% |  |
| 2023-11-10 | PLUG@2004-01-02 | PLUG | 0.00526 | -40.5% | -0.2127% | -4.8% |  |
| 2022-08-22 | SGFY@2021-02-11 | SGFY | 0.00655 | 32.1% | 0.2101% | 4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | -0.45 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **4,180**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
