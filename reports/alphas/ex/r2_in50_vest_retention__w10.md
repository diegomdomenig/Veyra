# r2_in50_vest_retention__w10

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; score = the net-value-weighted mean of dev over the vests usable in the last H sessions (carried); W = 10 (variant b), H = 126.

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.14 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.06 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 6972% / 11% / -3205% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -1.45 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 27% |
| event IC (scored names only), mean / t-stat | -0.0020 / -2.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.62% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / -0.31% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 46% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | 0.00 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.01 | -0.07 |
| residual Sharpe after momentum and reversal | 0.14 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | -0.06 |
| rank IC x 100 | -0.10 | -0.15 |
| IC t-stat | -1.45 | -2.06 |
| P&L t-stat, gross, unsmoothed | -0.04 | -0.21 |
| Sharpe, gross, best-net half-life | -0.06 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.51 |
| best-net half-life | 60 | 10 |
| style R² | 0.09 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.01 | **0.14** | -0.08 | -0.01 | 0.09 |
| unsmoothed (h0) | -0.01 | 0.07 | -0.08 | 0.01 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | -0.03 | -0.01 | 0.03 | 0.03 | -0.28 | 0.01 | -0.12 | -0.06 | 0.11 | 0.08 | 0.10 | 0.04 | -0.08 | 0.09 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | -0.01 | -0.86% | 0.60% | 4.8% |
| 2 | -0.68 | -0.07 | -0.84% | 0.50% | 4.0% |
| 5 | -0.63 | -0.04 | -0.77% | 0.46% | 3.7% |
| 10 | -0.56 | 0.01 | -0.68% | 0.44% | 3.5% |
| 20 | -0.60 | -0.05 | -0.71% | 0.40% | 3.2% |
| 40 | -0.56 | -0.04 | -0.65% | 0.35% | 2.8% |
| 60 | -0.54 | -0.06 | -0.62% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.10 | -0.12 | -0.13 | -0.11 | -0.11 | -0.10 | -0.10 | -0.09 | -0.09 | -0.08 | -0.07 | -0.06 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.38 | -1.25 | -1.81 | -1.05 | -1.75 | -1.35 | -1.80 |
| 2013 | -0.25 | 0.75 | 0.12 | 0.56 | -0.22 | 0.77 | 0.23 |
| 2014 | -0.12 | 1.34 | 0.70 | 0.87 | 0.06 | 0.82 | 0.31 |
| 2015 | 0.06 | 0.77 | 0.25 | 1.00 | 0.35 | 0.85 | 0.40 |
| 2016 | 0.18 | 0.91 | 0.33 | 0.83 | 0.11 | 0.54 | 0.04 |
| 2017 | -0.11 | -0.78 | -1.37 | -0.70 | -1.39 | -1.71 | -2.23 |
| 2018 | -0.27 | -0.81 | -1.41 | -0.83 | -1.53 | 0.54 | 0.02 |
| 2019 | 0.07 | 0.67 | 0.15 | 0.24 | -0.40 | 0.92 | 0.48 |
| 2020 | -0.02 | 0.42 | -0.12 | 0.55 | -0.06 | 0.12 | -0.36 |
| 2021 | -0.16 | -1.80 | -2.32 | -1.54 | -2.20 | -1.93 | -2.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.01

- Top 1% of name-days: 6972% of the gross P&L (11% of the absolute contributions); top 10 names: -3205%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.08% against 0.01%).
- Against the market: long side 0.47% a year (Sharpe 0.39), short side -0.45% (Sharpe -0.37; positive = its names lagged the market); long share 3014%. Raw: long 8.32%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4970% | -0.31% | -0.45 | 0.23 |
| mid | 6139% | 0.38% | 0.46 | 0.32 |
| high | -1069% | -0.07% | -0.08 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWP@2004-01-02 | TREX | -0.071% | -1162.0% | 2517 |
| SOLR@2008-07-24 |  | 0.058% | 941.3% | 506 |
| INFN@2007-06-07 | INFN | -0.051% | -838.7% | 1898 |
| UCTT@2004-03-25 | UCTT | -0.050% | -820.3% | 1196 |
| REGN@2004-01-02 | REGN | 0.047% | 766.3% | 2517 |
| SIG@2004-11-16 | SIG | -0.045% | -738.7% | 1696 |
| CNMD@2004-01-02 | CNMD | -0.045% | -735.8% | 2430 |
| XEC@2004-01-02 | XEC | 0.045% | 735.1% | 2241 |
| AAPL@2004-01-02 | AAPL | -0.042% | -682.6% | 2517 |
| WFR@2004-01-02 | SUNE | -0.041% | -669.3% | 464 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00221 | -92.8% | 0.2052% | 334.6% | yes |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00215 | -89.9% | -0.1934% | -315.3% | yes |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00278 | 65.0% | 0.1806% | 294.5% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00246 | -66.0% | 0.1626% | 265.1% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00281 | -54.7% | -0.1540% | -251.0% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00380 | 39.7% | -0.1509% | -246.0% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00179 | 82.2% | 0.1473% | 240.2% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00252 | -55.0% | 0.1384% | 225.6% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00305 | -44.4% | 0.1355% | 220.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00172 | 74.6% | 0.1285% | 209.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: -4928% of the gross P&L (11% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.09% against -0.01%).
- Against the market: long side 0.43% a year (Sharpe 0.35), short side -0.44% (Sharpe -0.35; positive = its names lagged the market); long share -10988%. Raw: long 8.29%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2303% | -0.33% | -0.46 | 0.23 |
| mid | -1557% | 0.22% | 0.27 | 0.32 |
| high | -645% | 0.09% | 0.11 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.072% | -502.6% | 506 |
| UCTT@2004-03-25 | UCTT | -0.066% | 466.2% | 1196 |
| TWP@2004-01-02 | TREX | -0.063% | 443.3% | 2504 |
| XEC@2004-01-02 | XEC | 0.049% | -346.7% | 2078 |
| REGN@2004-01-02 | REGN | 0.048% | -336.8% | 2514 |
| SIG@2004-11-16 | SIG | -0.045% | 317.1% | 1536 |
| CNMD@2004-01-02 | CNMD | -0.044% | 311.0% | 2352 |
| INFN@2007-06-07 | INFN | -0.043% | 304.4% | 1873 |
| ARIA@2004-01-02 |  | 0.043% | -301.9% | 1032 |
| HEES@2006-01-31 | HEES | 0.043% | -300.3% | 1810 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00278 | -92.8% | 0.2577% | -180.9% | yes |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00295 | -66.0% | 0.1947% | -136.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00210 | -89.9% | -0.1890% | 132.7% | yes |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00208 | 82.2% | 0.1709% | -120.0% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00309 | -55.0% | 0.1701% | -119.4% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00288 | -54.7% | -0.1574% | 110.5% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00295 | -51.9% | 0.1528% | -107.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00195 | 74.6% | 0.1455% | -102.1% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00364 | 39.7% | -0.1444% | 101.4% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00325 | -44.4% | 0.1444% | -101.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.05 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **82,350**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
