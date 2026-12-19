# r2_in50_vest_retention__lvl

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; score = the net-value-weighted mean of kept (no baseline) over every vest usable in the last 126 sessions; W = 30 (variant a).

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.29 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.09 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 734% / 11% / 327% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.81 |
| IC t-stat (Newey-West, 10 lags) | -2.61 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0018 / -2.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.32 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / -0.35% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 60% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | 0.12 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | -0.10 | 0.12 |
| residual Sharpe after momentum and reversal | 0.29 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | -0.09 | 0.07 |
| rank IC x 100 | -0.19 | -0.33 |
| IC t-stat | -2.61 | -3.53 |
| P&L t-stat, gross, unsmoothed | -0.32 | 0.40 |
| Sharpe, gross, best-net half-life | -0.05 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.16 |
| best-net half-life | 10 | 10 |
| style R² | 0.53 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.05 | **0.29** | -0.24 | -0.02 | 0.42 |
| unsmoothed (h0) | -0.10 | 0.24 | -0.24 | -0.03 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.12 | -0.22 | -0.01 | 0.04 | -0.01 | -0.59 | 0.05 | -0.46 | -0.04 | 0.38 | 0.39 | 0.29 | 0.36 | -0.36 | 0.53 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | -0.10 | -0.95% | 0.53% | 4.2% |
| 2 | -0.51 | -0.09 | -0.86% | 0.45% | 3.6% |
| 5 | -0.47 | -0.07 | -0.78% | 0.42% | 3.4% |
| 10 | -0.44 | -0.05 | -0.73% | 0.40% | 3.1% |
| 20 | -0.48 | -0.11 | -0.79% | 0.37% | 2.9% |
| 40 | -0.55 | -0.20 | -0.91% | 0.32% | 2.6% |
| 60 | -0.48 | -0.15 | -0.79% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.21 | -0.22 | -0.22 | -0.22 | -0.21 | -0.20 | -0.20 | -0.19 | -0.20 | -0.19 | -0.19 | -0.19 | -0.19 | -0.18 | -0.18 | -0.19 | -0.18 | -0.19 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -0.21 | -0.72 | -0.02 | -0.62 | -0.21 | -0.72 |
| 2013 | 0.20 | 1.30 | 0.69 | 1.12 | 0.41 | 1.30 | 0.69 |
| 2014 | -0.29 | 0.33 | -0.30 | 0.30 | -0.46 | 0.33 | -0.30 |
| 2015 | -0.11 | -0.62 | -1.07 | -0.15 | -0.72 | -0.62 | -1.07 |
| 2016 | 0.03 | 1.64 | 1.21 | 1.68 | 1.15 | 1.64 | 1.21 |
| 2017 | -0.48 | -1.12 | -1.57 | -1.20 | -1.76 | -1.12 | -1.57 |
| 2018 | -0.06 | -0.45 | -0.87 | -0.48 | -0.97 | -0.45 | -0.87 |
| 2019 | 0.09 | 1.80 | 1.40 | 1.49 | 1.00 | 1.80 | 1.40 |
| 2020 | -0.85 | -1.53 | -1.77 | -1.71 | -1.99 | -1.53 | -1.77 |
| 2021 | -0.37 | 0.18 | -0.16 | -0.06 | -0.48 | 0.18 | -0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.05

- Top 1% of name-days: 734% of the gross P&L (11% of the absolute contributions); top 10 names: 327%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.15% against -0.08%).
- Against the market: long side 0.27% a year (Sharpe 0.27), short side -0.35% (Sharpe -0.26; positive = its names lagged the market); long share -364%. Raw: long 8.14%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -443% | 0.37% | 0.54 | 0.27 |
| mid | 199% | -0.16% | -0.17 | 0.33 |
| high | 344% | -0.28% | -0.32 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWP@2004-01-02 | TREX | -0.061% | 74.3% | 2517 |
| TLRY@2018-07-19 | TLRY | -0.051% | 62.2% | 586 |
| AMC@2013-12-18 | AMC | 0.043% | -52.2% | 898 |
| PEGA@2004-01-02 | PEGA | -0.041% | 49.9% | 2517 |
| SIVB@2004-01-02 | SIVB | -0.040% | 48.9% | 2474 |
| FTNT@2009-11-18 | FTNT | -0.040% | 48.9% | 2096 |
| CNMD@2004-01-02 | CNMD | -0.040% | 48.6% | 2474 |
| ENTG@2004-01-02 | ENTG | -0.039% | 47.3% | 2059 |
| MA@2006-05-25 | MA | 0.037% | -44.7% | 2412 |
| IT@2004-01-02 | IT | -0.037% | 44.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00202 | 146.0% | -0.2950% | 35.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00167 | 95.2% | 0.1591% | -19.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00161 | -89.9% | 0.1446% | -17.5% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00082 | 170.8% | 0.1392% | -16.9% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00213 | 64.9% | -0.1380% | 16.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00155 | 87.3% | -0.1356% | 16.4% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00176 | -66.0% | 0.1164% | -14.1% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | -0.00226 | 50.9% | -0.1152% | 14.0% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00286 | 39.7% | -0.1138% | 13.8% |  |
| 2015-10-30 | FLDM@2011-02-10 | FLDM | -0.00237 | 46.5% | -0.1100% | 13.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: 425% of the gross P&L (11% of the absolute contributions); top 10 names: 156%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.23% against -0.17%).
- Against the market: long side 0.31% a year (Sharpe 0.31), short side -0.47% (Sharpe -0.34; positive = its names lagged the market); long share -197%. Raw: long 8.17%, short -8.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -146% | 0.24% | 0.36 | 0.27 |
| mid | 105% | -0.18% | -0.18 | 0.33 |
| high | 140% | -0.24% | -0.27 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWP@2004-01-02 | TREX | -0.063% | 37.5% | 2501 |
| TLRY@2018-07-19 | TLRY | -0.046% | 27.6% | 586 |
| AMC@2013-12-18 | AMC | 0.046% | -27.6% | 798 |
| CNMD@2004-01-02 | CNMD | -0.042% | 25.1% | 2454 |
| ENTG@2004-01-02 | ENTG | -0.041% | 24.3% | 2019 |
| FTNT@2009-11-18 | FTNT | -0.040% | 23.8% | 2096 |
| SIVB@2004-01-02 | SIVB | -0.039% | 22.9% | 2454 |
| AMPw@2005-09-15 | AMP | -0.038% | 22.8% | 2364 |
| AMAT@2004-01-02 | AMAT | 0.038% | -22.6% | 2410 |
| PEGA@2004-01-02 | PEGA | -0.037% | 22.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00216 | 146.0% | -0.3158% | 18.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00196 | 95.2% | 0.1871% | -11.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00175 | -89.9% | 0.1576% | -9.4% | yes |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00230 | 64.9% | -0.1495% | 8.9% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00208 | -66.0% | 0.1376% | -8.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00147 | 87.3% | -0.1281% | 7.6% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00217 | 54.5% | -0.1183% | 7.0% |  |
| 2015-10-30 | FLDM@2011-02-10 | FLDM | -0.00254 | 46.5% | -0.1182% | 7.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00129 | 91.1% | -0.1176% | 7.0% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00291 | 39.7% | -0.1158% | 6.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.16 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **82,266**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
