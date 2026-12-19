# r2_fq86_fscore__xcbop

Doubt test: rank of the F-score less its fit on the rank of cash-based operating profitability CBOP / A_lag (FQ2a): what the checks add at equal CBOP.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.22** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.37 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.10 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 453% / 11% / 27% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.57 |
| IC t-stat (Newey-West, 10 lags) | 4.72 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 4.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.70 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | -0.79 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | -1.05% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / -0.48% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.22 | -0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.22 | -0.22 |
| residual Sharpe after momentum and reversal | -0.37 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | -0.10 | -0.09 |
| rank IC x 100 | 0.35 | 0.45 |
| IC t-stat | 4.72 | 4.94 |
| P&L t-stat, gross, unsmoothed | -0.70 | -0.66 |
| Sharpe, gross, best-net half-life | -0.22 | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 | -0.58 |
| best-net half-life | 0 | 0 |
| style R² | 0.35 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.22 | **-0.37** | 0.11 | 0.01 | 0.10 |
| unsmoothed (h0) | -0.22 | -0.37 | 0.11 | 0.01 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.15 | -0.23 | -0.00 | 0.02 | -0.21 | 0.27 | -0.03 | 0.01 | 0.23 | 0.01 | 0.05 | 0.34 | 0.09 | 0.06 | 0.35 | -1.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | -0.22 | -1.05% | 0.47% | 3.7% |
| 2 | -0.72 | -0.29 | -1.07% | 0.39% | 3.1% |
| 5 | -0.74 | -0.33 | -1.09% | 0.36% | 2.9% |
| 10 | -0.74 | -0.34 | -1.09% | 0.34% | 2.7% |
| 20 | -0.76 | -0.37 | -1.10% | 0.32% | 2.5% |
| 40 | -0.76 | -0.38 | -1.09% | 0.30% | 2.4% |
| 60 | -0.78 | -0.40 | -1.12% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.33 | 0.31 | 0.31 | 0.31 | 0.30 | 0.30 | 0.30 | 0.29 | 0.27 | 0.27 | 0.26 | 0.26 | 0.26 | 0.26 | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | -0.77 | -1.46 | -0.77 | -1.46 | -0.77 | -1.46 |
| 2013 | 0.31 | -0.69 | -1.36 | -0.69 | -1.36 | -0.69 | -1.36 |
| 2014 | 0.70 | 1.04 | 0.48 | 1.04 | 0.48 | 1.04 | 0.48 |
| 2015 | 0.61 | 0.34 | -0.13 | 0.34 | -0.13 | 0.34 | -0.13 |
| 2016 | 0.45 | -0.22 | -0.72 | -0.22 | -0.72 | -0.22 | -0.72 |
| 2017 | 0.58 | 0.40 | -0.14 | 0.40 | -0.14 | 0.40 | -0.14 |
| 2018 | 0.14 | -0.91 | -1.45 | -0.91 | -1.45 | -0.91 | -1.45 |
| 2019 | -0.11 | -1.18 | -1.71 | -1.18 | -1.71 | -1.18 | -1.71 |
| 2020 | -0.14 | -1.50 | -1.85 | -1.50 | -1.85 | -1.50 | -1.85 |
| 2021 | 0.66 | 1.38 | 1.00 | 1.38 | 1.00 | 1.38 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.22

- Top 1% of name-days: 453% of the gross P&L (11% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.14% against -0.33%).
- Against the market: long side 0.14% a year (Sharpe 0.11), short side -0.48% (Sharpe -0.39; positive = its names lagged the market); long share -41%. Raw: long 8.01%, short -8.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | 0.05% | 0.07 | 0.31 |
| mid | -25% | 0.08% | 0.10 | 0.32 |
| high | 141% | -0.46% | -0.63 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.049% | 14.8% | 2517 |
| LE@2014-04-07 | LE | 0.044% | -13.2% | 1689 |
| SPWRA@2008-09-30 | SPWR | 0.042% | -12.7% | 2331 |
| REGN@2004-01-02 | REGN | -0.041% | 12.5% | 2517 |
| AVII@2004-01-02 | SRPT | -0.040% | 12.3% | 2328 |
| ALNY@2004-05-28 | ALNY | -0.039% | 11.8% | 2517 |
| AMHC@2004-01-02 | TVTY | -0.036% | 11.0% | 2215 |
| PI@2016-07-21 | PI | -0.035% | 10.6% | 919 |
| FLGT@2016-09-29 | FLGT | 0.034% | -10.2% | 442 |
| BOOT@2014-10-30 | BOOT | 0.033% | -10.0% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00102 | 199.7% | -0.2035% | 6.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00087 | 171.6% | -0.1494% | 4.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00158 | -92.8% | 0.1468% | -4.5% | yes |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.00296 | -48.6% | -0.1436% | 4.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00086 | 151.2% | -0.1303% | 4.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00086 | 146.0% | -0.1249% | 3.8% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00215 | 55.4% | 0.1191% | -3.6% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00142 | 81.1% | -0.1153% | 3.5% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00124 | 92.8% | -0.1149% | 3.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00105 | 99.8% | -0.1052% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.47 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **83,078**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
