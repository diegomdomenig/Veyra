# r2_ea1_surp_firmz

EA1: consensus EPS surprise over the close before the release, scaled by the std of the firm's previous 8 surprises (at least 4; else the median scale of the trailing 252 sessions), clipped at +-6, from the release's known session; linear decay over 42 sessions.

Family EA, catalogue idea EA1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.13** |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.25 / -0.40 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.01 / -0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 638% / 12% / -294% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 1.09 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.42 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.51 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.65% / 0.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.13 | 0.20 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.32 | 0.06 |
| residual Sharpe after momentum and reversal | -0.25 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | 0.33 |
| rank IC x 100 | 0.16 | 0.26 |
| IC t-stat | 1.09 | 1.57 |
| P&L t-stat, gross, unsmoothed | -0.42 | 0.08 |
| Sharpe, gross, best-net half-life | -0.13 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 | -0.03 |
| best-net half-life | 40 | 60 |
| style R² | 0.32 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.13 | **-0.25** | 0.14 | 0.02 | 0.15 |
| unsmoothed (h0) | -0.32 | -0.40 | 0.11 | -0.02 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.09 | -0.16 | 0.16 | -0.09 | -0.23 | 0.31 | -0.00 | -0.01 | 0.20 | -0.13 | -0.16 | 0.28 | -0.06 | 0.13 | 0.32 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.51 | -0.32 | -2.91% | 2.04% | 16.2% |
| 2 | -1.30 | -0.40 | -2.28% | 1.32% | 10.5% |
| 5 | -1.02 | -0.31 | -1.65% | 0.90% | 7.1% |
| 10 | -0.78 | -0.23 | -1.25% | 0.63% | 5.0% |
| 20 | -0.60 | -0.15 | -0.99% | 0.49% | 3.9% |
| 40 | -0.51 | -0.13 | -0.90% | 0.42% | 3.3% |
| 60 | -0.54 | -0.19 | -1.01% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.20 | 0.15 | 0.19 | 0.19 | 0.12 | 0.17 | 0.15 | 0.20 | 0.19 | 0.20 | 0.23 | 0.26 | 0.25 | 0.23 | 0.26 | 0.25 | 0.24 | 0.19 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.24 | -0.48 | -0.87 | 0.60 | -0.61 | -0.48 | -0.87 |
| 2023 | 0.08 | 0.22 | -0.15 | -1.23 | -2.39 | 0.22 | -0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.13

- Top 1% of name-days: 638% of the gross P&L (12% of the absolute contributions); top 10 names: -294%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.02% against -0.23%).
- Against the market: long side -0.65% a year (Sharpe -0.53), short side 0.38% (Sharpe 0.24; positive = its names lagged the market); long share 243%. Raw: long 0.28%, short -0.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -131% | 0.30% | 0.36 | 0.34 |
| mid | 257% | -0.60% | -0.64 | 0.34 |
| high | -26% | 0.06% | 0.07 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.270% | -115.9% | 481 |
| RETA@2016-05-26 |  | 0.182% | -78.1% | 439 |
| EVA@2015-04-29 | EVA | 0.143% | -61.4% | 375 |
| SNTA@2007-02-06 | MDGL | -0.139% | 59.5% | 501 |
| PSAC@2020-09-02 | FFIE | 0.128% | -54.8% | 20 |
| CDXS@2010-04-22 | CDXS | -0.113% | 48.5% | 252 |
| SHC@2020-11-20 | SHC | 0.110% | -47.3% | 312 |
| TPIC@2016-07-22 | TPIC | 0.105% | -44.9% | 439 |
| FTCH@2018-09-21 | FTCH | -0.103% | 44.3% | 318 |
| ELF@2016-09-22 | ELF | 0.103% | -44.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00085 | 268.1% | -0.2270% | 49.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00110 | 198.9% | 0.2182% | -47.1% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00173 | 99.7% | 0.1722% | -37.1% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00115 | 135.8% | 0.1566% | -33.8% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00122 | 124.8% | -0.1526% | 32.9% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00106 | 109.2% | -0.1159% | 25.0% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00102 | 97.0% | -0.0992% | 21.4% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00141 | -67.2% | 0.0949% | -20.5% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00079 | 118.4% | -0.0933% | 20.1% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00107 | 82.5% | -0.0886% | 19.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.32

- Top 1% of name-days: 295% of the gross P&L (14% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.34% against -0.62%).
- Against the market: long side -0.41% a year (Sharpe -0.19), short side -0.22% (Sharpe -0.10; positive = its names lagged the market); long share 65%. Raw: long 0.51%, short -1.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -72% | 0.44% | 0.40 | 0.33 |
| mid | 109% | -0.67% | -0.65 | 0.33 |
| high | 63% | -0.39% | -0.34 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.211% | -34.1% | 329 |
| SMTC@2004-01-02 | SMTC | -0.197% | 31.8% | 331 |
| APPY@2007-08-28 | RIOT | 0.190% | -30.7% | 303 |
| PTON@2019-09-26 | PTON | 0.160% | -25.9% | 312 |
| CTRN@2005-05-18 | CTRN | -0.153% | 24.7% | 314 |
| SNAP@2017-03-02 | SNAP | 0.152% | -24.6% | 336 |
| SNTA@2007-02-06 | MDGL | -0.149% | 24.1% | 334 |
| AZZ@2004-01-02 | AZZ | -0.143% | 23.1% | 336 |
| MRVL@2004-01-02 | MRVL | -0.140% | 22.6% | 336 |
| MCAC@2020-08-31 | PLBY | 0.136% | -21.9% | 111 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00090 | 268.1% | -0.2406% | 19.6% |  |
| 2023-07-13 | VSAT@2004-01-02 | VSAT | -0.00784 | -28.5% | 0.2233% | -18.2% |  |
| 2022-10-14 | NTNX@2016-09-30 | NTNX | 0.00898 | 24.6% | 0.2209% | -18.0% |  |
| 2023-10-19 | SMTC@2004-01-02 | SMTC | 0.01078 | -19.8% | -0.2132% | 17.3% |  |
| 2023-01-09 | DCT@2020-08-14 | DCT | 0.00332 | 46.5% | 0.1542% | -12.5% |  |
| 2023-01-09 | RVNC@2014-02-06 | RVNC | -0.00267 | 54.3% | -0.1448% | 11.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00098 | 135.8% | 0.1329% | -10.8% |  |
| 2022-01-11 | LGVW@2020-07-13 | BFLY | 0.00681 | 19.5% | 0.1325% | -10.8% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00103 | 124.8% | -0.1283% | 10.4% |  |
| 2022-10-25 | SNAP@2017-03-02 | SNAP | 0.00818 | 15.5% | 0.1269% | -10.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.26 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **778**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
