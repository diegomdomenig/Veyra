# r2_ea71_runup_reversal_into_release__lb1_1530_large

EA71: minus the industry-relative move from the close of t-1 to 15:30 of t over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); W(2), regular reporters, JR weight, more liquid half (63-session dollar volume rank through t-1); ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.61 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.76 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 23% / 14% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.71 |
| IC t-stat (Newey-West, 10 lags) | 3.17 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0139 / 2.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.58 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -1.36 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 17.0% |
| cost-model cost a year | 6.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 1.76% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 32% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.89 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.20 | 0.41 |
| residual Sharpe after momentum and reversal | 0.61 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.91 |
| rank IC x 100 | 0.26 | 0.33 |
| IC t-stat | 3.17 | 3.53 |
| P&L t-stat, gross, unsmoothed | 0.58 | 1.22 |
| Sharpe, gross, best-net half-life | 0.72 | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.27 |
| best-net half-life | 5 | 5 |
| style R² | 0.08 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.72 | **0.61** | -0.04 | 0.15 | 0.04 |
| unsmoothed (h0) | 0.20 | 0.17 | -0.00 | 0.06 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.11 | 0.02 | -0.06 | 0.06 | 0.02 | -0.04 | -0.25 | 0.01 | -0.09 | 0.04 | 0.07 | 0.01 | 0.06 | -0.03 | 0.08 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.20 | -4.54% | 6.03% | 47.8% |
| 2 | -0.09 | 0.60 | -0.41% | 3.01% | 23.9% |
| 5 | -0.04 | 0.72 | -0.12% | 2.14% | 17.0% |
| 10 | -0.04 | 0.70 | -0.11% | 1.90% | 15.1% |
| 20 | -0.15 | 0.37 | -0.29% | 0.82% | 6.5% |
| 40 | -0.47 | -0.06 | -0.80% | 0.51% | 4.0% |
| 60 | -0.59 | -0.21 | -0.99% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.18 | 0.09 | 0.02 | 0.08 | -0.16 | -0.12 | 0.03 | 0.00 | -0.03 | 0.14 | 0.09 | -0.04 | 0.02 | -0.15 | -0.03 | 0.02 | -0.07 | -0.02 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.16 | 0.38 | -0.65 | -0.43 | -1.28 | 0.38 | -0.65 |
| 2015 | 0.44 | 0.15 | -1.03 | 1.01 | -0.33 | 0.15 | -1.03 |
| 2016 | 0.46 | 1.85 | 0.84 | 1.07 | 0.03 | 1.85 | 0.84 |
| 2017 | 0.47 | 2.42 | 1.21 | 1.33 | 0.19 | 2.42 | 1.21 |
| 2018 | 0.18 | 0.74 | -0.17 | 0.92 | -0.39 | 0.74 | -0.17 |
| 2019 | -0.04 | 0.35 | -0.49 | -0.18 | -1.30 | 0.35 | -0.49 |
| 2020 | 0.25 | 1.38 | 0.77 | -0.92 | -1.39 | 1.38 | 0.77 |
| 2021 | 0.14 | -0.48 | -1.25 | 0.77 | -0.28 | -0.48 | -1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.72

- Top 1% of name-days: 46% of the gross P&L (23% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 2.23% against 2.15%).
- Against the market: long side 0.40% a year (Sharpe 0.14), short side 1.76% (Sharpe 0.61; positive = its names lagged the market); long share 18%. Raw: long 3.66%, short -1.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.05 | 0.00 |
| mid | 49% | 1.06% | 0.58 | 0.16 |
| high | 51% | 1.09% | 0.43 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLK@2004-01-02 | BLK | 0.205% | 9.6% | 780 |
| FCBP@2004-01-02 | PACW | -0.163% | -7.6% | 612 |
| APHA@2018-11-02 | APHA | -0.147% | -6.9% | 43 |
| GS@2004-01-02 | GS | 0.144% | 6.7% | 1174 |
| URI@2004-01-02 | URI | 0.131% | 6.1% | 952 |
| UNH@2004-01-02 | UNH | 0.130% | 6.0% | 818 |
| CMA@2004-01-02 | CMA | 0.126% | 5.9% | 1074 |
| BAC@2004-01-02 | BAC | -0.126% | -5.9% | 927 |
| STMP@2004-01-02 | STMP | -0.126% | -5.9% | 394 |
| UAUA@2006-02-02 | UAL | 0.126% | 5.8% | 595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-04-16 | STT@2004-01-02 | STT | -0.28987 | -7.0% | 2.0372% | 9.5% |  |
| 2021-10-15 | AA@2016-11-01 | AA | 0.08412 | 15.2% | 1.2809% | 6.0% |  |
| 2021-01-14 | APHA@2018-11-02 | APHA | -0.05515 | 21.1% | -1.1636% | -5.4% |  |
| 2021-04-16 | WAL@2005-06-30 | WAL | -0.12904 | 7.9% | -1.0163% | -4.7% |  |
| 2019-01-16 | GS@2004-01-02 | GS | 0.09208 | 9.5% | 0.8788% | 4.1% |  |
| 2015-10-14 | CPHD@2004-01-02 | CPHD | 0.04046 | -21.6% | -0.8743% | -4.1% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.01104 | 76.2% | 0.8408% | 3.9% |  |
| 2020-01-23 | SLM@2004-01-02 | SLM | -0.02734 | 29.3% | -0.8002% | -3.7% |  |
| 2019-10-15 | UNH@2004-01-02 | UNH | 0.09785 | 8.2% | 0.7985% | 3.7% |  |
| 2014-07-15 | JPM@2004-01-02 | JPM | -0.22366 | 3.5% | -0.7867% | -3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: -91% of the gross P&L (21% of the absolute contributions); top 10 names: -222%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 2.31% against 1.57%).
- Against the market: long side -1.62% a year (Sharpe -0.31), short side 3.19% (Sharpe 0.46; positive = its names lagged the market); long share -104%. Raw: long 1.47%, short 0.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 119% | 1.86% | 0.45 | 0.10 |
| high | -19% | -0.30% | -0.05 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -1.456% | -93.0% | 10 |
| URBN@2004-01-02 | URBN | -0.665% | -42.5% | 33 |
| PANW@2012-07-20 | PANW | -0.433% | -27.7% | 29 |
| PSTG@2015-10-07 | PSTG | -0.418% | -26.7% | 21 |
| PBYI@2012-10-19 | PBYI | 0.353% | 22.5% | 28 |
| QLYS@2012-09-28 | QLYS | -0.307% | -19.6% | 40 |
| SLXP@2004-01-02 | SLXP | -0.296% | -18.9% | 11 |
| TTD@2016-09-21 | TTD | 0.269% | 17.2% | 36 |
| OKTA@2017-04-07 | OKTA | -0.262% | -16.7% | 11 |
| WIX@2013-11-06 | WIX | -0.257% | -16.4% | 35 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.21631 | 62.5% | -13.5260% | -86.5% |  |
| 2019-05-10 | PBYI@2012-10-19 | PBYI | -0.11331 | -38.6% | 4.3784% | 28.0% |  |
| 2020-05-27 | FD@2004-01-02 | M | -0.13525 | 19.6% | -2.6524% | -17.0% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | 0.07729 | -34.0% | -2.6264% | -16.8% |  |
| 2016-05-19 | AEOS@2004-01-02 | AEO | 0.12936 | 18.3% | 2.3669% | 15.1% |  |
| 2016-11-22 | PANW@2012-07-20 | PANW | 0.17685 | -13.2% | -2.3422% | -15.0% |  |
| 2019-05-10 | FGEN@2014-11-14 | FGEN | 0.11331 | -20.3% | -2.3024% | -14.7% |  |
| 2020-05-14 | WIX@2013-11-06 | WIX | -0.16116 | 14.1% | -2.2681% | -14.5% |  |
| 2021-05-27 | PLAN@2018-10-12 | PLAN | 0.16932 | -12.9% | -2.1926% | -14.0% |  |
| 2021-12-01 | ESTC@2018-10-05 | ESTC | -0.20815 | -10.5% | 2.1865% | 14.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.51 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **69,652**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
