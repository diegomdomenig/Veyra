# r2_fs88_line_item_withdrawal__h21

As the main score, events known in the last 21 sessions.

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.14** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.21 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.12 / -0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -320% / 39% / 9% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 1.46 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0093 / 0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.55 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 4.1% |
| cost-model cost a year | 2.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / -0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 30% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.11 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.18 | -0.23 |
| residual Sharpe after momentum and reversal | 0.21 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.08 |
| rank IC x 100 | 0.47 | 0.18 |
| IC t-stat | 1.46 | 0.61 |
| P&L t-stat, gross, unsmoothed | -0.55 | -0.73 |
| Sharpe, gross, best-net half-life | 0.14 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.10 |
| best-net half-life | 20 | 20 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.14 | **0.21** | 0.04 | -0.09 | 0.02 |
| unsmoothed (h0) | -0.18 | -0.09 | 0.01 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.03 | 0.03 | -0.02 | -0.01 | 0.01 | 0.06 | 0.12 | 0.03 | 0.04 | -0.01 | -0.08 | -0.05 | -0.05 | 0.00 | 0.03 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.18 | -1.39% | 0.95% | 7.5% |
| 2 | -0.48 | -0.08 | -0.98% | 0.72% | 5.7% |
| 5 | -0.40 | -0.05 | -0.87% | 0.66% | 5.2% |
| 10 | -0.28 | 0.04 | -0.66% | 0.61% | 4.8% |
| 20 | -0.10 | 0.14 | -0.29% | 0.52% | 4.1% |
| 40 | -0.40 | -0.15 | -0.84% | 0.30% | 2.4% |
| 60 | -0.26 | -0.01 | -0.52% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.53 | 0.45 | 0.28 | 0.38 | 0.44 | 0.33 | 0.65 | 0.65 | 0.42 | 0.40 | 0.48 | 0.32 | 0.30 | 0.19 | 0.24 | 0.36 | 0.34 | 0.40 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.65 | 1.42 | 1.27 | 1.60 | 1.35 | 1.42 | 1.27 |
| 2014 | 0.99 | 0.21 | -0.16 | -0.50 | -1.21 | 0.21 | -0.16 |
| 2015 | 0.06 | 0.64 | 0.47 | -1.87 | -2.51 | 0.64 | 0.47 |
| 2016 | 1.08 | -0.56 | -0.86 | 0.44 | -0.21 | -0.56 | -0.86 |
| 2017 | 1.04 | 0.26 | -0.04 | 0.82 | 0.11 | 0.26 | -0.04 |
| 2018 | -0.28 | -0.66 | -1.00 | -1.05 | -1.67 | -0.66 | -1.00 |
| 2019 | 1.03 | 0.67 | 0.34 | 0.21 | -0.40 | 0.67 | 0.34 |
| 2020 | 1.20 | -0.28 | -0.53 | 0.61 | 0.26 | -0.28 | -0.53 |
| 2021 | -0.78 | -0.29 | -0.57 | -1.82 | -2.36 | -0.29 | -0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.14

- Top 1% of name-days: -320% of the gross P&L (39% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.33% against 0.42%).
- Against the market: long side 0.47% a year (Sharpe 0.38), short side -0.05% (Sharpe -0.02; positive = its names lagged the market); long share 111%. Raw: long 3.85%, short -3.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 111% | 0.46% | 0.23 | 0.22 |
| mid | 44% | 0.18% | 0.09 | 0.26 |
| high | -55% | -0.23% | -0.16 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNXLD@2010-12-10 | UNXL | 0.280% | 66.8% | 276 |
| FXCM@2010-12-02 | FXCM | 0.236% | 56.3% | 276 |
| OMI@2004-01-02 | OMI | -0.203% | -48.5% | 1815 |
| SYNA@2004-01-02 | SYNA | -0.197% | -47.2% | 1966 |
| PBYI@2012-10-19 | PBYI | -0.190% | -45.3% | 1798 |
| NTRA@2015-07-02 | NTRA | -0.189% | -45.2% | 756 |
| SWC@2004-01-02 |  | 0.148% | 35.5% | 874 |
| LXU@2004-01-02 | LXU | 0.145% | 34.7% | 1083 |
| WFR@2004-01-02 | SUNE | 0.141% | 33.6% | 548 |
| LNCE@2004-01-02 |  | -0.131% | -31.4% | 1062 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.03489 | -87.3% | 3.0471% | 72.9% | yes |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.03448 | 45.6% | -1.5731% | -37.6% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | -0.03009 | 37.7% | -1.1335% | -27.1% |  |
| 2015-01-22 | FXCM@2010-12-02 | FXCM | -0.03377 | 33.0% | -1.1160% | -26.7% |  |
| 2020-02-04 | PBYI@2012-10-19 | PBYI | -0.03013 | 31.6% | -0.9519% | -22.8% |  |
| 2013-05-17 | UNXLD@2010-12-10 | UNXL | -0.03495 | -26.0% | 0.9085% | 21.7% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00988 | 81.4% | -0.8035% | -19.2% |  |
| 2013-05-31 | UNXLD@2010-12-10 | UNXL | -0.03471 | -23.1% | 0.8019% | 19.2% |  |
| 2015-01-23 | FXCM@2010-12-02 | FXCM | -0.03376 | -23.5% | 0.7950% | 19.0% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.01190 | 59.3% | -0.7055% | -16.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: 361% of the gross P&L (46% of the absolute contributions); top 10 names: -159%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.36% against -0.36%).
- Against the market: long side 0.38% a year (Sharpe 0.37), short side -0.72% (Sharpe -0.33; positive = its names lagged the market); long share -108%. Raw: long 0.73%, short -1.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | -0.16% | -0.13 | 0.09 |
| mid | -12% | 0.04% | 0.03 | 0.11 |
| high | 66% | -0.23% | -0.22 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNXLD@2010-12-10 | UNXL | 0.257% | -72.0% | 95 |
| MPET@2004-01-02 | TELL | -0.150% | 42.0% | 222 |
| CIT@2009-12-10 | CIT | 0.145% | -40.6% | 808 |
| CYBX@2004-01-02 | LIVN | 0.139% | -38.9% | 808 |
| OMI@2004-01-02 | OMI | -0.125% | 35.0% | 754 |
| HMHC@2013-11-14 | HMHC | 0.114% | -32.1% | 549 |
| ENDP@2004-01-02 | ENDP | 0.100% | -28.1% | 605 |
| GCP@2016-02-04 | GCP | -0.099% | 27.9% | 503 |
| TMSTw@2014-06-19 | TMST | 0.095% | -26.6% | 473 |
| SEM@2009-09-25 | SEM | 0.090% | -25.4% | 808 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-01 | AGS@2018-01-26 | AGS | -0.03352 | -34.0% | 1.1385% | -32.0% |  |
| 2013-05-31 | UNXLD@2010-12-10 | UNXL | -0.03928 | -23.1% | 0.9075% | -25.5% |  |
| 2020-03-30 | OMI@2004-01-02 | OMI | -0.01704 | 52.3% | -0.8907% | 25.0% |  |
| 2013-05-17 | UNXLD@2010-12-10 | UNXL | -0.03332 | -26.0% | 0.8663% | -24.3% |  |
| 2018-04-09 | PTBI@2014-12-19 | ABEO | -0.04086 | 18.2% | -0.7443% | 20.9% |  |
| 2020-06-11 | SGRY@2015-10-01 | SGRY | -0.03147 | -22.8% | 0.7188% | -20.2% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.01115 | 59.3% | -0.6611% | 18.6% |  |
| 2020-06-11 | SGMS@2004-01-02 | SGMS | -0.03237 | -18.9% | 0.6118% | -17.2% |  |
| 2020-06-11 | TGI@2004-01-02 | TGI | -0.03183 | -19.0% | 0.6040% | -17.0% |  |
| 2019-09-09 | MPET@2004-01-02 | TELL | -0.04606 | 12.9% | -0.5965% | 16.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.55 | 0.57 |

## Trials

Trials in this window, every evaluation counted: **48,890**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
