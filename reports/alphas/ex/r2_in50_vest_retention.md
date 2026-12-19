# r2_in50_vest_retention

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; score = the net-value-weighted mean of dev over the vests usable in the last H sessions (carried); W = 30, H = 126.

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.07** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.13 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.12 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -159% / 11% / 125% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -1.62 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 19% |
| event IC (scored names only), mean / t-stat | -0.0019 / -2.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.65 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.58 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -0.74% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -0.48% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.07 | -0.04 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.20 | -0.14 |
| residual Sharpe after momentum and reversal | 0.13 | -0.00 |
| Sharpe, gross, returns clipped at ±30% | -0.12 | -0.09 |
| rank IC x 100 | -0.11 | -0.14 |
| IC t-stat | -1.62 | -1.90 |
| P&L t-stat, gross, unsmoothed | -0.65 | -0.47 |
| Sharpe, gross, best-net half-life | -0.07 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 | -0.49 |
| best-net half-life | 20 | 20 |
| style R² | 0.19 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.07 | **0.13** | -0.12 | -0.01 | 0.19 |
| unsmoothed (h0) | -0.20 | -0.03 | -0.13 | -0.00 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | -0.06 | 0.00 | 0.05 | 0.04 | -0.40 | 0.03 | -0.13 | -0.12 | 0.14 | 0.09 | 0.11 | 0.05 | -0.12 | 0.19 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | -0.20 | -1.12% | 0.60% | 4.8% |
| 2 | -0.75 | -0.18 | -1.00% | 0.51% | 4.0% |
| 5 | -0.68 | -0.14 | -0.90% | 0.47% | 3.7% |
| 10 | -0.65 | -0.13 | -0.86% | 0.44% | 3.5% |
| 20 | -0.58 | -0.07 | -0.74% | 0.41% | 3.2% |
| 40 | -0.72 | -0.24 | -0.90% | 0.36% | 2.8% |
| 60 | -0.83 | -0.38 | -1.03% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.12 | -0.12 | -0.11 | -0.11 | -0.10 | -0.10 | -0.09 | -0.12 | -0.12 | -0.12 | -0.12 | -0.12 | -0.13 | -0.12 | -0.12 | -0.12 | -0.11 | -0.11 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | -0.58 | -1.11 | 0.01 | -0.67 | -0.58 | -1.11 |
| 2013 | -0.04 | 0.97 | 0.39 | 0.47 | -0.28 | 0.97 | 0.39 |
| 2014 | -0.23 | 0.89 | 0.35 | 0.74 | -0.03 | 0.89 | 0.35 |
| 2015 | 0.15 | 0.29 | -0.26 | 0.72 | 0.04 | 0.29 | -0.26 |
| 2016 | 0.29 | 1.57 | 1.05 | 1.26 | 0.62 | 1.57 | 1.05 |
| 2017 | -0.27 | -1.55 | -2.12 | -1.57 | -2.30 | -1.55 | -2.12 |
| 2018 | -0.35 | -0.32 | -0.84 | -0.71 | -1.34 | -0.32 | -0.84 |
| 2019 | -0.04 | 0.25 | -0.20 | -0.03 | -0.61 | 0.25 | -0.20 |
| 2020 | -0.29 | -0.13 | -0.59 | -0.62 | -1.11 | -0.13 | -0.59 |
| 2021 | -0.25 | -1.86 | -2.33 | -1.80 | -2.39 | -1.86 | -2.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.07

- Top 1% of name-days: -159% of the gross P&L (11% of the absolute contributions); top 10 names: 125%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.15% against -0.09%).
- Against the market: long side 0.40% a year (Sharpe 0.34), short side -0.48% (Sharpe -0.42; positive = its names lagged the market); long share -511%. Raw: long 8.27%, short -8.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 443% | -0.38% | -0.54 | 0.24 |
| mid | -563% | 0.48% | 0.53 | 0.32 |
| high | 219% | -0.19% | -0.22 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.053% | 62.2% | 396 |
| WFR@2004-01-02 | SUNE | -0.049% | 57.6% | 522 |
| INFN@2007-06-07 | INFN | -0.047% | 55.3% | 1886 |
| BLDR@2005-06-22 | BLDR | 0.046% | -53.5% | 954 |
| DAR@2004-01-02 | DAR | -0.043% | 50.3% | 2180 |
| SOLR@2008-07-24 |  | 0.040% | -46.8% | 506 |
| ITMN@2004-01-02 | ITMN | 0.039% | -45.1% | 467 |
| NVDA@2004-01-02 | NVDA | -0.038% | 44.9% | 2517 |
| ARIA@2004-01-02 | ARIA | 0.038% | -44.8% | 1074 |
| BPFH@2004-01-02 |  | -0.038% | 44.5% | 1524 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00239 | 170.8% | 0.4075% | -47.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00229 | -89.9% | -0.2059% | 24.1% | yes |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00204 | 82.2% | 0.1677% | -19.7% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00254 | 65.0% | 0.1652% | -19.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00167 | -92.8% | 0.1547% | -18.1% | yes |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00379 | 39.7% | -0.1508% | 17.7% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00226 | -66.0% | 0.1493% | -17.5% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00215 | -61.9% | -0.1330% | 15.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00136 | 95.2% | 0.1293% | -15.1% |  |
| 2021-01-05 | BPFH@2004-01-02 | BPFH | -0.00320 | 35.9% | -0.1147% | 13.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: -37% of the gross P&L (11% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.31% against -0.27%).
- Against the market: long side 0.39% a year (Sharpe 0.32), short side -0.64% (Sharpe -0.50; positive = its names lagged the market); long share -154%. Raw: long 8.24%, short -8.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 189% | -0.50% | -0.72 | 0.23 |
| mid | -120% | 0.32% | 0.36 | 0.32 |
| high | 30% | -0.08% | -0.09 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INFN@2007-06-07 | INFN | -0.053% | 20.0% | 1872 |
| DNDN@2004-01-02 | DNDN | -0.052% | 19.7% | 206 |
| TWP@2004-01-02 | TREX | -0.047% | 17.9% | 2501 |
| PNFP@2004-01-02 | PNFP | 0.046% | -17.5% | 2195 |
| SOLR@2008-07-24 |  | 0.046% | -17.3% | 506 |
| UCTT@2004-03-25 | UCTT | -0.045% | 17.1% | 1196 |
| BLMN@2012-08-08 | BLMN | 0.043% | -16.1% | 1379 |
| BLDR@2005-06-22 | BLDR | 0.042% | -15.9% | 754 |
| AMD@2004-01-02 | AMD | -0.041% | 15.4% | 689 |
| WFR@2004-01-02 | SUNE | -0.040% | 15.2% | 425 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00240 | -89.9% | -0.2155% | 8.1% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00229 | -92.8% | 0.2121% | -8.0% | yes |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00278 | -66.0% | 0.1837% | -6.9% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00215 | 82.2% | 0.1764% | -6.6% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00436 | 39.7% | -0.1731% | 6.5% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00255 | 65.0% | 0.1656% | -6.2% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00273 | -51.9% | 0.1418% | -5.3% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00257 | -55.0% | 0.1413% | -5.3% |  |
| 2020-11-09 | SABR@2014-04-17 | SABR | 0.00317 | 40.1% | 0.1270% | -4.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00125 | 95.2% | 0.1189% | -4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.12 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **82,238**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
