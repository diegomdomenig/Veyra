# r2_in50_vest_retention__lvlb

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; doubt test: the net-value-weighted mean of kept (no baseline) over the main's vests (those with a base) usable in the last 126 sessions; W = 30.

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.32** |
| Sharpe, gross, unsmoothed | -0.40 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.07 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.36 / -0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 153% / 11% / 62% |
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -1.11 |
| IC t-stat (Newey-West, 10 lags) | -3.60 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | -0.0031 / -3.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.28 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.72 |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -1.21% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / -0.65% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.32 | -0.10 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | -0.40 | -0.13 |
| residual Sharpe after momentum and reversal | -0.07 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | -0.36 | -0.15 |
| rank IC x 100 | -0.29 | -0.42 |
| IC t-stat | -3.60 | -4.07 |
| P&L t-stat, gross, unsmoothed | -1.28 | -0.44 |
| Sharpe, gross, best-net half-life | -0.32 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 | -0.38 |
| best-net half-life | 10 | 10 |
| style R² | 0.50 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.32 | **-0.07** | -0.24 | -0.01 | 0.41 |
| unsmoothed (h0) | -0.40 | -0.16 | -0.24 | -0.02 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.10 | -0.22 | -0.02 | 0.05 | -0.03 | -0.58 | 0.04 | -0.45 | -0.06 | 0.38 | 0.38 | 0.28 | 0.35 | -0.33 | 0.50 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | -0.40 | -1.48% | 0.55% | 4.4% |
| 2 | -0.81 | -0.38 | -1.37% | 0.48% | 3.8% |
| 5 | -0.75 | -0.33 | -1.26% | 0.45% | 3.5% |
| 10 | -0.72 | -0.32 | -1.21% | 0.42% | 3.3% |
| 20 | -0.77 | -0.39 | -1.28% | 0.39% | 3.1% |
| 40 | -0.84 | -0.48 | -1.38% | 0.34% | 2.7% |
| 60 | -0.82 | -0.49 | -1.35% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.30 | -0.30 | -0.29 | -0.30 | -0.29 | -0.27 | -0.27 | -0.29 | -0.29 | -0.28 | -0.29 | -0.28 | -0.29 | -0.27 | -0.27 | -0.28 | -0.27 | -0.28 | -0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -0.49 | -0.96 | -0.32 | -0.88 | -0.49 | -0.96 |
| 2013 | 0.28 | 1.52 | 0.93 | 1.33 | 0.64 | 1.52 | 0.93 |
| 2014 | -0.57 | -0.14 | -0.78 | -0.10 | -0.87 | -0.14 | -0.78 |
| 2015 | -0.24 | -0.86 | -1.29 | -0.87 | -1.40 | -0.86 | -1.29 |
| 2016 | 0.18 | 2.31 | 1.89 | 2.24 | 1.72 | 2.31 | 1.89 |
| 2017 | -0.59 | -1.22 | -1.67 | -1.29 | -1.83 | -1.22 | -1.67 |
| 2018 | -0.24 | -0.80 | -1.21 | -0.69 | -1.16 | -0.80 | -1.21 |
| 2019 | -0.24 | 0.40 | 0.02 | 0.20 | -0.25 | 0.40 | 0.02 |
| 2020 | -0.99 | -1.61 | -1.88 | -1.83 | -2.15 | -1.61 | -1.88 |
| 2021 | -0.44 | -0.78 | -1.14 | -1.02 | -1.44 | -0.78 | -1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.32

- Top 1% of name-days: 153% of the gross P&L (11% of the absolute contributions); top 10 names: 62%.
- Returns clipped at ±30%: gross Sharpe -0.36 (return a year -0.60% against -0.54%).
- Against the market: long side 0.11% a year (Sharpe 0.08), short side -0.65% (Sharpe -0.44; positive = its names lagged the market); long share -20%. Raw: long 7.97%, short -8.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | -0.18% | -0.25 | 0.24 |
| mid | 34% | -0.18% | -0.18 | 0.32 |
| high | 33% | -0.18% | -0.18 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.072% | 13.3% | 396 |
| TWP@2004-01-02 | TREX | -0.069% | 12.8% | 2517 |
| SIVB@2004-01-02 | SIVB | -0.054% | 10.1% | 2130 |
| AMAT@2004-01-02 | AMAT | 0.053% | -9.9% | 2429 |
| CNMD@2004-01-02 | CNMD | -0.051% | 9.4% | 2431 |
| AMC@2013-12-18 | AMC | 0.050% | -9.4% | 524 |
| INFN@2007-06-07 | INFN | -0.048% | 8.9% | 1886 |
| PEGA@2004-01-02 | PEGA | -0.048% | 8.9% | 2364 |
| BPFH@2004-01-02 |  | -0.046% | 8.7% | 1426 |
| AMPw@2005-09-15 | AMP | -0.046% | 8.6% | 2414 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00427 | 39.7% | -0.1697% | 3.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00177 | 95.2% | 0.1683% | -3.1% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00251 | -66.0% | 0.1655% | -3.1% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | -0.00294 | 50.9% | -0.1495% | 2.8% |  |
| 2021-01-05 | BPFH@2004-01-02 | BPFH | -0.00404 | 35.9% | -0.1448% | 2.7% |  |
| 2015-10-30 | FLDM@2011-02-10 | FLDM | -0.00305 | 46.5% | -0.1418% | 2.6% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.00278 | -49.7% | 0.1381% | -2.6% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | -0.00267 | -50.7% | 0.1355% | -2.5% |  |
| 2012-02-09 | IRBT@2005-11-09 | IRBT | -0.00385 | -34.3% | 0.1319% | -2.5% |  |
| 2020-03-19 | EAT@2004-01-02 | EAT | -0.00282 | 44.2% | -0.1245% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.40

- Top 1% of name-days: 134% of the gross P&L (11% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe -0.45 (return a year -0.76% against -0.68%).
- Against the market: long side 0.12% a year (Sharpe 0.09), short side -0.79% (Sharpe -0.52; positive = its names lagged the market); long share -17%. Raw: long 7.98%, short -8.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | -0.22% | -0.31 | 0.24 |
| mid | 41% | -0.28% | -0.28 | 0.32 |
| high | 27% | -0.18% | -0.18 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWP@2004-01-02 | TREX | -0.077% | 11.4% | 2501 |
| TLRY@2018-07-19 | TLRY | -0.066% | 9.7% | 396 |
| AMAT@2004-01-02 | AMAT | 0.059% | -8.8% | 2389 |
| CNMD@2004-01-02 | CNMD | -0.053% | 7.8% | 2354 |
| SIVB@2004-01-02 | SIVB | -0.052% | 7.7% | 2090 |
| AMPw@2005-09-15 | AMP | -0.051% | 7.6% | 2364 |
| INFN@2007-06-07 | INFN | -0.050% | 7.3% | 1872 |
| AMC@2013-12-18 | AMC | 0.049% | -7.2% | 464 |
| REGN@2004-01-02 | REGN | -0.047% | 6.9% | 2513 |
| DNDN@2004-01-02 | DNDN | -0.045% | 6.6% | 206 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00311 | -66.0% | 0.2052% | -3.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00207 | 95.2% | 0.1969% | -2.9% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00449 | 39.7% | -0.1783% | 2.6% |  |
| 2015-10-30 | FLDM@2011-02-10 | FLDM | -0.00347 | 46.5% | -0.1612% | 2.4% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | -0.00279 | -50.7% | 0.1417% | -2.1% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00295 | -44.4% | 0.1312% | -1.9% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.00320 | -40.7% | 0.1302% | -1.9% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00256 | -48.4% | -0.1238% | 1.8% |  |
| 2020-03-19 | EAT@2004-01-02 | EAT | -0.00277 | 44.2% | -0.1223% | 1.8% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00171 | 71.5% | 0.1220% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.39 | -0.27 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **82,294**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
