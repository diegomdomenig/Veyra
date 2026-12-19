# r2_an78_sr_defended_drop__defleg

Defended leg: shocks with def > 0 only, against every other universe name at 0 (ungated z), DECAY 21.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.64 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.64 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 181% / 19% / 48% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.72 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0020 / -0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.53 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.43 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | 0.18 | 0.13 |
| residual Sharpe after momentum and reversal | 0.64 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.34 |
| rank IC x 100 | 0.15 | 0.05 |
| IC t-stat | 0.72 | 0.25 |
| P&L t-stat, gross, unsmoothed | 0.53 | 0.37 |
| Sharpe, gross, best-net half-life | 0.66 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.66 | **0.64** | 0.05 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.18 | 0.05 | 0.06 | 0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.11 | -0.07 | 0.06 | -0.00 | 0.08 | 0.10 | 0.05 | 0.14 | 0.05 | -0.15 | -0.10 | -0.06 | -0.11 | 0.12 | 0.07 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.18 | -1.58% | 1.84% | 14.6% |
| 2 | -0.18 | 0.44 | -0.41% | 1.25% | 9.9% |
| 5 | -0.27 | 0.28 | -0.59% | 1.01% | 8.0% |
| 10 | 0.11 | 0.56 | 0.23% | 0.76% | 6.0% |
| 20 | 0.14 | 0.53 | 0.26% | 0.49% | 3.9% |
| 40 | 0.20 | 0.59 | 0.32% | 0.38% | 3.0% |
| 60 | 0.28 | 0.66 | 0.42% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.13 | 0.11 | 0.11 | -0.07 | -0.04 | -0.10 | -0.12 | -0.16 | -0.15 | -0.12 | -0.13 | -0.20 | -0.23 | -0.17 | -0.18 | -0.10 | -0.26 | -0.29 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.17 | -1.22 | -1.71 | 0.25 | -0.77 | -1.22 | -1.71 |
| 2013 | 0.90 | 0.47 | -0.03 | 0.58 | -0.36 | 0.47 | -0.03 |
| 2014 | 0.37 | 1.73 | 1.41 | 1.90 | 1.10 | 1.73 | 1.41 |
| 2015 | 0.29 | -0.64 | -1.04 | -0.94 | -1.68 | -0.64 | -1.04 |
| 2016 | 0.26 | 0.65 | 0.25 | 0.20 | -0.68 | 0.65 | 0.25 |
| 2017 | -0.29 | 0.18 | -0.21 | -1.75 | -2.64 | 0.18 | -0.21 |
| 2018 | -0.17 | 2.03 | 1.61 | 1.30 | 0.36 | 2.03 | 1.61 |
| 2019 | -1.23 | 0.34 | -0.01 | -0.12 | -0.86 | 0.34 | -0.01 |
| 2020 | 0.24 | 1.32 | 0.95 | 0.92 | 0.28 | 1.32 | 0.95 |
| 2021 | -0.48 | 1.07 | 0.72 | -0.08 | -1.06 | 1.07 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.66

- Top 1% of name-days: 181% of the gross P&L (19% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 0.90% against 1.00%).
- Against the market: long side 0.81% a year (Sharpe 0.47), short side 0.18% (Sharpe 0.20; positive = its names lagged the market); long share 82%. Raw: long 8.68%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -15% | -0.15% | -0.19 | 0.22 |
| mid | 66% | 0.67% | 0.67 | 0.32 |
| high | 49% | 0.49% | 0.41 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.096% | 9.6% | 1951 |
| TSLA@2010-06-29 | TSLA | 0.090% | 9.0% | 2517 |
| EXPI@2018-05-21 | EXPI | 0.086% | 8.5% | 293 |
| TWLO@2016-06-23 | TWLO | 0.083% | 8.3% | 1133 |
| W@2014-10-02 | W | 0.072% | 7.1% | 1574 |
| ROKU@2017-09-28 | ROKU | 0.065% | 6.5% | 816 |
| WTW@2004-01-02 | WW | -0.065% | -6.4% | 2411 |
| BAS@2005-12-09 | BAS | -0.056% | -5.6% | 1367 |
| BBY@2004-01-02 | BBY | 0.055% | 5.5% | 2517 |
| WIX@2013-11-06 | WIX | 0.054% | 5.4% | 1342 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00418 | 295.4% | 1.2360% | 12.3% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.00778 | 49.0% | 0.3808% | 3.8% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00436 | 78.6% | 0.3426% | 3.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00280 | 120.1% | 0.3367% | 3.4% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00487 | 67.6% | 0.3295% | 3.3% |  |
| 2019-08-02 | GLUU@2007-03-22 | GLUU | 0.00866 | -36.5% | -0.3161% | -3.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00163 | 193.5% | 0.3155% | 3.1% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | 0.00491 | -60.6% | -0.2976% | -3.0% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.00528 | 52.5% | 0.2771% | 2.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00312 | -87.3% | -0.2724% | -2.7% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: 1033% of the gross P&L (40% of the absolute contributions); top 10 names: 147%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.42% against 0.43%).
- Against the market: long side -0.01% a year (Sharpe -0.01), short side 0.45% (Sharpe 0.38; positive = its names lagged the market); long share -3%. Raw: long 6.14%, short -5.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -41% | -0.18% | -0.14 | 0.15 |
| mid | -87% | -0.38% | -0.23 | 0.21 |
| high | 228% | 0.99% | 0.57 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | -0.146% | -33.8% | 1723 |
| FSLR@2006-11-17 | FSLR | 0.133% | 30.7% | 1723 |
| RIMM@2004-01-02 | BB | 0.130% | 30.1% | 1634 |
| HLF@2004-12-16 | HLF | 0.121% | 27.9% | 1723 |
| MRVL@2004-01-02 | MRVL | 0.112% | 25.8% | 1723 |
| MMR@2004-01-02 |  | 0.106% | 24.5% | 287 |
| GMCR@2004-01-02 |  | 0.101% | 23.3% | 773 |
| ERI@2014-09-22 | CZR | -0.090% | -20.7% | 741 |
| TSLA@2010-06-29 | TSLA | 0.086% | 19.8% | 1723 |
| JOYG@2004-01-02 |  | 0.082% | 19.0% | 982 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.01661 | 71.9% | 1.1945% | 27.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.01222 | 87.0% | 1.0632% | 24.6% |  |
| 2014-06-24 | VRTX@2004-01-02 | VRTX | 0.01950 | 40.4% | 0.7880% | 18.2% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.01527 | -50.7% | -0.7744% | -17.9% |  |
| 2016-05-12 | LXU@2004-01-02 | LXU | 0.02154 | 34.3% | 0.7396% | 17.1% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.01308 | -55.7% | -0.7284% | -16.9% |  |
| 2015-12-07 | BLUE@2013-06-19 | BLUE | 0.01718 | -37.5% | -0.6451% | -14.9% |  |
| 2017-09-21 | ICPT@2012-10-11 | ICPT | 0.02343 | -24.9% | -0.5831% | -13.5% |  |
| 2021-12-10 | EVBG@2016-09-16 | EVBG | 0.01200 | -45.4% | -0.5445% | -12.6% |  |
| 2017-10-03 | TTS@2012-08-22 | TTS | 0.01475 | -36.0% | -0.5308% | -12.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.06 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **94,089**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
