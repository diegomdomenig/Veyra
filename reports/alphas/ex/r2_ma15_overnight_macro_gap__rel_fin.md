# r2_ma15_overnight_macro_gap__rel_fin

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: ``__fin`` only on sessions with an 08:30 headline release; flat otherwise.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.72** |
| Sharpe, gross, unsmoothed | -0.52 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.63 / -0.55 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.71 / -0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 13% / 15% |
| rank IC (1 session ahead), mean | -0.0046 |
| IC information ratio, annualised | -1.64 |
| IC t-stat (Newey-West, 10 lags) | -2.69 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0053 / -2.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / 0.11% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 23% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.55 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | -0.52 | -0.30 |
| residual Sharpe after momentum and reversal | 0.63 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.57 |
| rank IC x 100 | -0.46 | -0.52 |
| IC t-stat | -2.69 | -2.25 |
| P&L t-stat, gross, unsmoothed | -1.69 | -0.91 |
| Sharpe, gross, best-net half-life | 0.72 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.72 | **0.63** | 0.20 | -0.00 | 0.23 |
| unsmoothed (h0) | -0.52 | -0.55 | 0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.21 | 0.25 | 0.07 | -0.02 | 0.07 | 0.43 | -0.00 | 0.42 | -0.01 | -0.31 | -0.35 | -0.35 | -0.33 | 0.30 | 0.42 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.87 | -0.52 | -5.85% | 5.34% | 42.4% |
| 2 | -2.88 | -0.47 | -4.65% | 3.71% | 29.5% |
| 5 | -1.03 | 0.10 | -1.79% | 1.72% | 13.6% |
| 10 | -0.38 | 0.46 | -0.64% | 1.18% | 9.4% |
| 20 | 0.00 | 0.64 | 0.00% | 0.87% | 6.9% |
| 40 | 0.21 | 0.72 | 0.39% | 0.67% | 5.3% |
| 60 | 0.27 | 0.72 | 0.51% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.46 | -0.22 | -0.02 | 0.03 | 0.09 | -0.01 | -0.00 | 0.19 | 0.29 | 0.01 | -0.07 | -0.10 | -0.09 | 0.06 | 0.12 | 0.23 | -0.02 | 0.03 | -0.07 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | 0.46 | -0.59 | -0.05 | -7.02 | 0.46 | -0.59 |
| 2013 | -0.57 | 1.53 | 0.60 | -0.57 | -8.36 | 1.53 | 0.60 |
| 2014 | -0.13 | 0.93 | 0.18 | 0.10 | -8.82 | 0.93 | 0.18 |
| 2015 | 0.52 | 1.76 | 1.27 | 1.09 | -5.93 | 1.76 | 1.27 |
| 2016 | -0.88 | -1.19 | -1.65 | -0.76 | -6.65 | -1.19 | -1.65 |
| 2017 | -1.02 | 1.45 | 0.67 | -1.73 | -9.02 | 1.45 | 0.67 |
| 2018 | -0.33 | 1.37 | 0.78 | -1.08 | -8.46 | 1.37 | 0.78 |
| 2019 | -0.63 | 0.37 | 0.02 | -1.21 | -5.23 | 0.37 | 0.02 |
| 2020 | -0.85 | 1.95 | 1.70 | -0.70 | -3.88 | 1.95 | 1.70 |
| 2021 | -0.54 | -0.48 | -0.80 | -0.43 | -5.21 | -0.48 | -0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.72

- Top 1% of name-days: 31% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.31% against 1.35%).
- Against the market: long side 1.24% a year (Sharpe 1.16), short side 0.11% (Sharpe 0.07; positive = its names lagged the market); long share 92%. Raw: long 9.10%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.11% | 0.12 | 0.31 |
| mid | 21% | 0.29% | 0.29 | 0.33 |
| high | 71% | 0.96% | 0.86 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARWR@2004-09-03 | ARWR | 0.067% | 5.0% | 1107 |
| AGYS@2004-01-02 | AGYS | 0.058% | 4.3% | 440 |
| RDN@2004-01-02 | RDN | 0.049% | 3.6% | 2264 |
| CLNE@2007-05-25 | CLNE | -0.044% | -3.2% | 1132 |
| TWP@2004-01-02 | TREX | 0.042% | 3.1% | 2517 |
| DCO@2004-01-02 | DCO | 0.036% | 2.7% | 833 |
| OSTK@2004-01-02 | OSTK | -0.036% | -2.7% | 2179 |
| MED@2004-01-02 | MED | 0.036% | 2.7% | 2517 |
| GEB@2004-01-02 | INO | -0.036% | -2.7% | 978 |
| CDN@2004-01-02 | CDNS | 0.034% | 2.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00524 | 76.3% | 0.3998% | 3.0% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.00935 | 37.8% | -0.3533% | -2.6% |  |
| 2012-11-07 | JRCC@2005-01-25 | JRCC | 0.01033 | -30.0% | -0.3100% | -2.3% |  |
| 2013-02-11 | SPWRA@2008-09-30 | SPWR | -0.01307 | 19.0% | -0.2489% | -1.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00220 | 95.9% | -0.2114% | -1.6% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00229 | 91.1% | 0.2084% | 1.5% |  |
| 2012-11-09 | JRCC@2005-01-25 | JRCC | 0.01033 | -19.6% | -0.2029% | -1.5% |  |
| 2020-06-08 | RRC@2004-01-02 | RRC | 0.00921 | 21.9% | 0.2012% | 1.5% |  |
| 2012-10-11 | FON@2004-01-02 | S | -0.01382 | 14.3% | -0.1974% | -1.5% |  |
| 2020-11-05 | ACTY@2004-02-05 | PEIX | 0.00675 | 26.4% | 0.1783% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.52

- Top 1% of name-days: -28% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe -0.48 (return a year -0.42% against -0.45%).
- Against the market: long side -0.35% a year (Sharpe -0.55), short side -0.11% (Sharpe -0.18; positive = its names lagged the market); long share 76%. Raw: long 1.02%, short -1.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | -0.22% | -0.55 | 0.07 |
| mid | 26% | -0.12% | -0.28 | 0.08 |
| high | 26% | -0.12% | -0.22 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.016% | 3.4% | 539 |
| EXAS@2004-01-02 | EXAS | -0.015% | 3.4% | 577 |
| MTDR@2012-02-02 | MTDR | -0.014% | 3.0% | 389 |
| CYTK@2004-04-29 | CYTK | -0.013% | 3.0% | 204 |
| CGNX@2004-01-02 | CGNX | -0.013% | 2.9% | 589 |
| MTZ@2004-01-02 | MTZ | 0.013% | -2.8% | 589 |
| OLN@2004-01-02 | OLN | 0.012% | -2.6% | 589 |
| EQT@2004-01-02 | EQT | 0.012% | -2.5% | 589 |
| CLNE@2007-05-25 | CLNE | -0.011% | 2.5% | 272 |
| CLR@2007-05-15 | CLR | -0.011% | 2.5% | 589 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | SM@2004-01-02 | SM | 0.00167 | -61.3% | -0.1025% | 2.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00094 | 98.0% | -0.0922% | 2.0% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00136 | -64.1% | -0.0872% | 1.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00071 | 114.4% | 0.0809% | -1.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00046 | 172.2% | -0.0787% | 1.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00086 | -84.5% | 0.0730% | -1.6% | yes |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00109 | 60.8% | -0.0665% | 1.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00097 | 67.9% | 0.0655% | -1.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00052 | 119.6% | -0.0622% | 1.4% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00118 | -52.5% | -0.0619% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | -0.35 | -0.67 |

## Trials

Trials in this window, every evaluation counted: **24,880**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
