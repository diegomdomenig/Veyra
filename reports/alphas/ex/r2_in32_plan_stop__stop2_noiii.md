# r2_in32_plan_stop__stop2_noiii

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 2; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60); 4 of 5 months before m; (i) over two months: no sale with a trade date in m or m + 1 known by D; without condition (iii).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.35 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 195% / 21% / 86% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.67 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0058 / -2.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.00 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.49% / -0.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.31 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.29 | 0.11 |
| residual Sharpe after momentum and reversal | 0.35 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.31 |
| rank IC x 100 | -0.12 | -0.33 |
| IC t-stat | -0.67 | -2.22 |
| P&L t-stat, gross, unsmoothed | 0.89 | 0.34 |
| Sharpe, gross, best-net half-life | 0.47 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.47 | **0.35** | 0.19 | 0.01 | 0.13 |
| unsmoothed (h0) | 0.29 | 0.17 | 0.18 | 0.01 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.09 | 0.18 | 0.05 | -0.02 | 0.11 | 0.29 | -0.02 | 0.42 | -0.01 | -0.36 | -0.34 | -0.34 | -0.32 | 0.34 | 0.37 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.29 | -0.21% | 0.70% | 5.6% |
| 2 | -0.02 | 0.28 | -0.06% | 0.53% | 4.2% |
| 5 | -0.01 | 0.27 | -0.03% | 0.45% | 3.6% |
| 10 | 0.01 | 0.27 | 0.03% | 0.41% | 3.3% |
| 20 | 0.05 | 0.31 | 0.13% | 0.37% | 3.0% |
| 40 | 0.16 | 0.40 | 0.37% | 0.34% | 2.7% |
| 60 | 0.23 | 0.47 | 0.55% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.14 | -0.15 | -0.12 | -0.12 | -0.12 | -0.12 | -0.13 | -0.13 | -0.13 | -0.12 | -0.11 | -0.10 | -0.11 | -0.12 | -0.13 | -0.15 | -0.15 | -0.11 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | -1.57 | -1.87 | -2.28 | -2.71 | -1.57 | -1.87 |
| 2013 | -0.26 | 0.86 | 0.53 | 1.24 | 0.72 | 0.86 | 0.53 |
| 2014 | 0.18 | 1.89 | 1.68 | 2.03 | 1.71 | 1.89 | 1.68 |
| 2015 | -0.17 | 0.65 | 0.34 | 0.73 | 0.27 | 0.65 | 0.34 |
| 2016 | 0.43 | -1.71 | -1.95 | -0.94 | -1.31 | -1.71 | -1.95 |
| 2017 | -0.77 | 0.98 | 0.67 | -0.05 | -0.47 | 0.98 | 0.67 |
| 2018 | -0.60 | 1.84 | 1.60 | 1.86 | 1.48 | 1.84 | 1.60 |
| 2019 | -0.57 | 0.54 | 0.29 | 0.25 | -0.10 | 0.54 | 0.29 |
| 2020 | -0.72 | 1.66 | 1.48 | 1.15 | 0.85 | 1.66 | 1.48 |
| 2021 | 0.96 | -0.86 | -1.07 | -1.11 | -1.43 | -0.86 | -1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.47

- Top 1% of name-days: 195% of the gross P&L (21% of the absolute contributions); top 10 names: 86%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.17% against 1.11%).
- Against the market: long side 1.49% a year (Sharpe 0.46), short side -0.34% (Sharpe -0.21; positive = its names lagged the market); long share 130%. Raw: long 9.32%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.27% | 0.26 | 0.28 |
| mid | 16% | 0.17% | 0.14 | 0.32 |
| high | 60% | 0.67% | 0.48 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.215% | 19.3% | 2014 |
| TSLA@2010-06-29 | TSLA | 0.168% | 15.1% | 2517 |
| ILMN@2004-01-02 | ILMN | 0.119% | 10.6% | 2517 |
| TTD@2016-09-21 | TTD | 0.112% | 10.1% | 1070 |
| VRTX@2004-01-02 | VRTX | 0.100% | 9.0% | 2517 |
| SNX@2004-01-02 | SNX | 0.092% | 8.2% | 2517 |
| SNTS@2004-04-01 |  | 0.081% | 7.3% | 377 |
| FB@2012-05-18 | FB | 0.075% | 6.8% | 2162 |
| CIEN@2004-01-02 | CIEN | 0.072% | 6.4% | 2517 |
| AMRS@2010-09-28 | AMRS | -0.071% | -6.4% | 296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00693 | 281.1% | 1.9485% | 17.5% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00697 | 61.6% | 0.4294% | 3.9% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.00525 | 61.9% | 0.3251% | 2.9% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00547 | 55.4% | 0.3030% | 2.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00310 | 96.0% | 0.2974% | 2.7% |  |
| 2020-10-29 | TCDA@2018-06-28 | TCDA | 0.00628 | -47.2% | -0.2961% | -2.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00298 | -89.9% | -0.2680% | -2.4% | yes |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | 0.00615 | -43.3% | -0.2664% | -2.4% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00433 | -60.0% | -0.2600% | -2.3% |  |
| 2017-03-16 | MCRB@2015-06-26 | MCRB | 0.00686 | 37.1% | 0.2547% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: 467% of the gross P&L (28% of the absolute contributions); top 10 names: 126%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.79% against 0.74%).
- Against the market: long side 1.25% a year (Sharpe 0.34), short side -0.45% (Sharpe -0.24; positive = its names lagged the market); long share 156%. Raw: long 9.07%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.42% | 0.34 | 0.28 |
| mid | -64% | -0.48% | -0.31 | 0.32 |
| high | 107% | 0.80% | 0.50 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.259% | 34.7% | 2014 |
| ILMN@2004-01-02 | ILMN | 0.182% | 24.4% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.161% | 21.6% | 2517 |
| VRTX@2004-01-02 | VRTX | 0.154% | 20.6% | 2517 |
| TTD@2016-09-21 | TTD | 0.112% | 15.0% | 1070 |
| AMRS@2010-09-28 | AMRS | -0.079% | -10.6% | 296 |
| CYTK@2004-04-29 | CYTK | 0.077% | 10.3% | 1155 |
| CIEN@2004-01-02 | CIEN | 0.077% | 10.3% | 2517 |
| TCDA@2018-06-28 | TCDA | -0.074% | -10.0% | 463 |
| ENSG@2007-11-09 | ENSG | 0.074% | 9.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00706 | 281.1% | 1.9852% | 26.7% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00476 | 92.4% | 0.4400% | 5.9% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00710 | 61.6% | 0.4377% | 5.9% |  |
| 2012-07-10 | MAKO@2008-02-14 | MAKO | 0.00979 | -43.1% | -0.4215% | -5.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00466 | -89.9% | -0.4187% | -5.6% | yes |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00755 | 55.4% | 0.4178% | 5.6% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.00638 | 61.9% | 0.3948% | 5.3% |  |
| 2016-11-03 | AAC@2014-10-02 | AAC | 0.00713 | -50.9% | -0.3628% | -4.9% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00485 | 74.3% | 0.3606% | 4.8% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00562 | -60.0% | -0.3373% | -4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | -0.12 | -0.37 |

## Trials

Trials in this window, every evaluation counted: **70,576**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
