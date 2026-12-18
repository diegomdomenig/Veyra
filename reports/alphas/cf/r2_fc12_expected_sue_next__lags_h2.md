# r2_fc12_expected_sue_next__lags_h2

The lag terms only, 0.20 sue[1] + 0.10 sue[2] - 0.25 sue[3], on the main's book: in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 15, kept 2 sessions after the window ends.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.37** |
| Sharpe, gross, unsmoothed | -0.96 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.59 / -0.98 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.29 / -0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 12% / 28% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.22 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.80 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.80 |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -1.23 |
| annual return, net of 5 bps | -1.38% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / -0.81% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.37 | -0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.96 | -1.09 |
| residual Sharpe after momentum and reversal | -0.59 | -0.55 |
| Sharpe, gross, returns clipped at ±30% | -0.29 | -0.12 |
| rank IC x 100 | 0.03 | 0.07 |
| IC t-stat | 0.22 | 0.56 |
| P&L t-stat, gross, unsmoothed | -1.44 | -1.69 |
| Sharpe, gross, best-net half-life | -0.37 | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.80 | -0.56 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.37 | **-0.59** | 0.17 | 0.07 | 0.26 |
| unsmoothed (h0) | -0.96 | -0.98 | 0.07 | 0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.13 | -0.14 | 0.07 | -0.12 | -0.19 | 0.43 | -0.16 | -0.10 | 0.28 | -0.09 | 0.13 | 0.28 | 0.23 | 0.12 | 0.38 | -1.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.63 | -0.96 | -10.44% | 4.07% | 32.3% |
| 2 | -1.48 | -0.95 | -7.25% | 2.35% | 18.6% |
| 5 | -1.49 | -0.83 | -3.60% | 1.34% | 10.7% |
| 10 | -1.20 | -0.55 | -2.08% | 0.87% | 6.9% |
| 20 | -1.14 | -0.58 | -1.82% | 0.64% | 5.1% |
| 40 | -0.98 | -0.51 | -1.60% | 0.53% | 4.2% |
| 60 | -0.80 | -0.37 | -1.38% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.03 | -0.08 | -0.13 | -0.16 | -0.15 | -0.15 | -0.09 | -0.12 | -0.12 | -0.16 | -0.13 | -0.11 | -0.12 | -0.09 | -0.05 | -0.06 | -0.06 | -0.05 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.24 | -0.45 | -0.85 | -0.08 | -1.02 | -0.45 | -0.85 |
| 2023 | -0.19 | -0.27 | -0.74 | -1.56 | -2.09 | -0.27 | -0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.37

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -0.47% against -0.63%).
- Against the market: long side 0.16% a year (Sharpe 0.14), short side -0.81% (Sharpe -0.67; positive = its names lagged the market); long share -25%. Raw: long 1.09%, short -1.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | -0.12% | -0.11 | 0.34 |
| mid | -58% | 0.37% | 0.39 | 0.31 |
| high | 139% | -0.88% | -1.12 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | -0.326% | 51.5% | 61 |
| RVNC@2014-02-06 | RVNC | 0.135% | -21.3% | 501 |
| SNTA@2007-02-06 | MDGL | 0.129% | -20.3% | 501 |
| CRTX@2019-05-09 | CRTX | -0.124% | 19.5% | 39 |
| BBIO@2019-06-27 | BBIO | 0.123% | -19.4% | 501 |
| SI@2019-11-07 | SI | -0.121% | 19.1% | 314 |
| ARCT@2017-11-16 | ARCT | 0.118% | -18.6% | 501 |
| PETQ@2017-07-21 | PETQ | -0.111% | 17.5% | 501 |
| SMCI@2007-03-29 | SMCI | 0.107% | -16.8% | 364 |
| CENX@2004-01-02 | CENX | -0.106% | 16.8% | 480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00271 | 259.7% | -0.7044% | 55.9% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00085 | 268.1% | 0.2283% | -18.1% |  |
| 2023-11-09 | CDLX@2018-02-09 | CDLX | -0.00402 | -54.4% | 0.2190% | -17.4% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00123 | 118.4% | -0.1460% | 11.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00104 | 124.8% | 0.1292% | -10.3% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00120 | 92.9% | -0.1119% | 8.9% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00108 | 97.0% | -0.1052% | 8.3% |  |
| 2022-08-05 | SIGA@2004-01-02 | SIGA | 0.00511 | 19.7% | 0.1006% | -8.0% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00112 | 87.8% | -0.0985% | 7.8% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00126 | 75.9% | 0.0952% | -7.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.96

- Top 1% of name-days: 108% of the gross P&L (28% of the absolute contributions); top 10 names: 97%.
- Returns clipped at ±30%: gross Sharpe -0.81 (return a year -4.01% against -6.13%).
- Against the market: long side -3.57% a year (Sharpe -0.73), short side -2.52% (Sharpe -0.40; positive = its names lagged the market); long share 59%. Raw: long 0.26%, short -6.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | -5.10% | -1.00 | 0.30 |
| mid | 7% | -0.44% | -0.14 | 0.28 |
| high | 10% | -0.60% | -0.18 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | -2.347% | 38.3% | 40 |
| DOCU@2018-04-27 | DOCU | -0.959% | 15.6% | 160 |
| METH@2004-01-09 | MEI | -0.768% | 12.5% | 160 |
| SMAR@2018-04-27 | SMAR | -0.708% | 11.5% | 159 |
| ABM@2004-01-02 | ABM | 0.667% | -10.9% | 141 |
| CAG@2004-01-02 | CAG | -0.659% | 10.7% | 127 |
| MDB@2017-10-19 | MDB | -0.593% | 9.7% | 152 |
| SMTC@2004-01-02 | SMTC | -0.549% | 9.0% | 173 |
| VRNT@2004-01-02 | VRNT | -0.547% | 8.9% | 152 |
| BBBY@2004-01-02 | BBBY | 0.487% | -7.9% | 12 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.01946 | 259.7% | -5.0546% | 41.4% |  |
| 2023-09-26 | UNFI@2004-01-02 | UNFI | -0.06085 | -27.4% | 1.6692% | -13.7% |  |
| 2023-06-13 | METH@2004-01-09 | MEI | 0.05991 | -18.1% | -1.0860% | 8.9% |  |
| 2022-12-08 | CIEN@2004-01-02 | CIEN | -0.04980 | 20.0% | -0.9939% | 8.2% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.01642 | 57.7% | -0.9468% | 7.8% |  |
| 2022-09-07 | KFY@2004-01-02 | KFY | -0.07605 | -11.6% | 0.8826% | -7.2% |  |
| 2023-03-22 | GME@2004-01-02 | GME | 0.02454 | 35.2% | 0.8647% | -7.1% |  |
| 2023-09-07 | RIMM@2004-01-02 | BB | -0.05446 | -15.5% | 0.8454% | -6.9% |  |
| 2022-06-14 | ORCL@2004-01-02 | ORCL | -0.08031 | 10.4% | -0.8363% | 6.9% |  |
| 2022-03-16 | LCA@2019-06-06 | GNOG | 0.05956 | 13.5% | 0.8030% | -6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.22 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **4,544**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
