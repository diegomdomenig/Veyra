# r2_nw78_same_article_laggard__wide

Wide sets: articles with 2-5 tickers (at least two universe companies; not LIST, analyst or m&a) in the close-to-close window of k; leader = the co-tagged name with the largest |z| that session; a name with |z_lead - z_own| >= 1 and |z_lead| >= 1 above its own |z| scores (z_lead - z_own) / 2, decayed over rows k+1 .. k+3.

Family NW, catalogue idea NW78; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.63 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.61 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 351% / 35% / 112% |
| rank IC (1 session ahead), mean | -0.0034 |
| IC information ratio, annualised | -0.53 |
| IC t-stat (Newey-West, 10 lags) | -0.87 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0036 / 0.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.84 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.99% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.49% / 1.55% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.32 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.15 | 0.28 |
| residual Sharpe after momentum and reversal | 0.63 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.37 |
| rank IC x 100 | -0.34 | -0.17 |
| IC t-stat | -0.87 | -0.41 |
| P&L t-stat, gross, unsmoothed | 0.21 | 0.43 |
| Sharpe, gross, best-net half-life | 0.03 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.45 |
| best-net half-life | 60 | 40 |
| style R² | 0.12 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.56 | **0.63** | -0.09 | -0.06 | 0.04 |
| unsmoothed (h0) | 0.15 | 0.17 | -0.04 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.05 | 0.08 | -0.07 | 0.19 | 0.14 | -0.03 | 0.16 | -0.08 | -0.15 | 0.13 | -0.00 | -0.09 | -0.11 | -0.06 | 0.12 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.63 | 0.15 | -9.70% | 9.98% | 79.2% |
| 2 | -1.56 | 0.31 | -4.73% | 5.41% | 42.9% |
| 5 | -0.84 | 0.56 | -2.10% | 3.25% | 25.8% |
| 10 | -0.57 | 0.48 | -1.27% | 2.09% | 16.6% |
| 20 | -0.52 | 0.24 | -1.10% | 1.36% | 10.8% |
| 40 | -0.47 | 0.09 | -1.00% | 0.95% | 7.5% |
| 60 | -0.46 | 0.03 | -0.99% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.34 | -0.29 | -0.09 | -0.00 | 0.16 | -0.43 | -0.36 | -0.53 | 0.04 | 0.12 | 0.24 | 0.38 | 0.50 | -0.37 | -0.48 | -0.40 | -0.41 | -0.81 | -0.55 | -0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.78 | 1.02 | -0.42 | 0.53 | -2.27 | 0.83 | 0.38 |
| 2023 | 0.10 | 0.11 | -1.24 | -0.24 | -2.99 | -1.11 | -1.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.56

- Top 1% of name-days: 351% of the gross P&L (35% of the absolute contributions); top 10 names: 112%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.50% against 1.40%).
- Against the market: long side 1.30% a year (Sharpe 0.48), short side 0.04% (Sharpe 0.02; positive = its names lagged the market); long share 97%. Raw: long 2.26%, short -0.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.05% | 0.04 | 0.17 |
| mid | -118% | -1.64% | -1.21 | 0.21 |
| high | 214% | 2.98% | 1.20 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.647% | -46.4% | 501 |
| TSLA@2010-06-29 | TSLA | 0.522% | 37.4% | 501 |
| SI@2019-11-07 | SI | 0.440% | 31.5% | 314 |
| GM@2010-11-18 | GM | 0.423% | 30.3% | 501 |
| MSFT@2004-01-02 | MSFT | 0.393% | 28.1% | 501 |
| INTC@2004-01-02 | INTC | 0.362% | 26.0% | 501 |
| MGG@2004-01-02 | MGM | 0.356% | 25.5% | 501 |
| NFLX@2004-01-02 | NFLX | 0.355% | 25.4% | 501 |
| COIN@2021-04-14 | COIN | -0.326% | -23.4% | 438 |
| AMC@2013-12-18 | AMC | -0.318% | -22.8% | 417 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.01195 | -61.5% | -0.7346% | -26.5% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00687 | 52.2% | -0.3585% | -12.9% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | -0.00619 | 49.2% | -0.3045% | -11.0% |  |
| 2023-10-25 | VICR@2004-01-02 | VICR | 0.01125 | -26.6% | -0.2990% | -10.8% |  |
| 2022-09-01 | OKTA@2017-04-07 | OKTA | -0.00865 | -33.7% | 0.2916% | 10.5% |  |
| 2022-02-25 | EVBG@2016-09-16 | EVBG | 0.00846 | -33.9% | -0.2865% | -10.3% |  |
| 2022-03-28 | AMC@2013-12-18 | AMC | 0.00632 | 44.9% | 0.2837% | 10.2% |  |
| 2022-08-22 | AMC@2013-12-18 | AMC | 0.00654 | -42.0% | -0.2744% | -9.9% |  |
| 2023-01-27 | LCID@2021-07-26 | LCID | 0.00594 | 43.0% | 0.2556% | 9.2% |  |
| 2023-05-30 | AI@2020-12-09 | AI | 0.00714 | 33.4% | 0.2386% | 8.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: 668% of the gross P&L (49% of the absolute contributions); top 10 names: 95%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.61% against 0.54%).
- Against the market: long side 0.47% a year (Sharpe 0.13), short side -0.08% (Sharpe -0.02; positive = its names lagged the market); long share 119%. Raw: long 1.53%, short -1.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -184% | -0.99% | -0.52 | 0.19 |
| mid | -75% | -0.40% | -0.21 | 0.21 |
| high | 359% | 1.92% | 0.51 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GOOGL@2014-04-03 | GOOGL | 1.109% | 207.0% | 501 |
| NVDA@2004-01-02 | NVDA | -0.715% | -133.5% | 501 |
| SI@2019-11-07 | SI | 0.603% | 112.5% | 314 |
| GM@2010-11-18 | GM | 0.602% | 112.4% | 501 |
| SQ@2015-11-19 | SQ | -0.583% | -108.8% | 501 |
| PTON@2019-09-26 | PTON | -0.525% | -98.0% | 480 |
| BBBY@2004-01-02 | BBBY | 0.506% | 94.5% | 190 |
| GME@2004-01-02 | GME | -0.499% | -93.1% | 501 |
| AMD@2004-01-02 | AMD | 0.494% | 92.2% | 501 |
| AFRM@2021-01-13 | AFRM | -0.483% | -90.2% | 500 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-05 | WAL@2005-06-30 | WAL | -0.01705 | 49.2% | -0.8394% | -78.8% |  |
| 2023-05-30 | AI@2020-12-09 | AI | 0.02136 | 33.4% | 0.7139% | 67.0% |  |
| 2022-09-01 | OKTA@2017-04-07 | OKTA | -0.01946 | -33.7% | 0.6559% | 61.6% |  |
| 2023-05-25 | NVDA@2004-01-02 | NVDA | -0.02677 | 24.4% | -0.6523% | -61.3% |  |
| 2023-05-04 | WAL@2005-06-30 | WAL | -0.01529 | -38.5% | 0.5881% | 55.2% |  |
| 2022-12-01 | DSW@2005-06-29 | DBI | 0.02177 | -25.2% | -0.5493% | -51.6% |  |
| 2023-10-18 | SPR@2006-11-21 | SPR | -0.02210 | 23.1% | -0.5104% | -47.9% |  |
| 2023-02-15 | HLF@2004-12-16 | HLF | 0.02187 | 22.5% | 0.4926% | 46.3% |  |
| 2022-02-03 | FB@2012-05-18 | FB | 0.01813 | -26.4% | -0.4784% | -44.9% |  |
| 2022-10-27 | FB@2012-05-18 | META | -0.01859 | -24.6% | 0.4565% | 42.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.57 | -0.53 |

## Trials

Trials in this window, every evaluation counted: **6,644**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
