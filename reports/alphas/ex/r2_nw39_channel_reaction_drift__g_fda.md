# r2_nw39_channel_reaction_drift__g_fda

Single group FDA (fda): +z[k] of a FOC article in the group with |z[k]| >= 0.5, decayed over rows k+1 .. k+10 (variant a; the sign is the drift); sessions with fewer than 10 live names empty.

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.02** |
| Sharpe, gross, unsmoothed | -0.63 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.06 / -0.59 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.04 / -0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -953% / 21% / 1727% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.42 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.85% |
| daily turnover | 5.8% |
| cost-model cost a year | 5.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.76% / -2.70% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | -0.15 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.63 | -0.39 |
| residual Sharpe after momentum and reversal | -0.06 | -0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | -0.13 |
| rank IC x 100 | -0.02 | -0.03 |
| IC t-stat | -0.42 | -0.52 |
| P&L t-stat, gross, unsmoothed | -2.09 | -1.21 |
| Sharpe, gross, best-net half-life | 0.02 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.02 | **-0.06** | 0.31 | 0.03 | 0.03 |
| unsmoothed (h0) | -0.63 | -0.59 | 0.16 | -0.35 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.03 | 0.04 | -0.00 | -0.04 | 0.03 | 0.15 | -0.01 | 0.04 | 0.04 | -0.04 | -0.05 | 0.02 | -0.05 | 0.06 | 0.04 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | -0.63 | -16.52% | 5.84% | 46.3% |
| 2 | -0.72 | -0.46 | -9.72% | 3.28% | 26.0% |
| 5 | -0.55 | -0.33 | -6.02% | 2.19% | 17.4% |
| 10 | -0.45 | -0.26 | -4.21% | 1.50% | 11.9% |
| 20 | -0.26 | -0.11 | -2.27% | 1.04% | 8.3% |
| 40 | -0.14 | -0.01 | -1.18% | 0.81% | 6.4% |
| 60 | -0.10 | 0.02 | -0.85% | 0.74% | 5.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.02 | 0.04 | -0.01 | 0.02 | -0.05 | 0.01 | 0.05 | 0.04 | 0.04 | 0.04 | 0.09 | 0.06 | 0.04 | 0.06 | 0.05 | 0.02 | 0.01 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.62 | 0.48 | -1.44 | -1.79 | 0.62 | 0.48 |
| 2013 | 0.11 | 0.90 | 0.84 | -0.02 | -0.34 | 0.90 | 0.84 |
| 2014 | -0.15 | -0.51 | -0.59 | -0.61 | -1.08 | -0.51 | -0.59 |
| 2015 | -0.06 | -1.02 | -1.18 | -1.59 | -2.01 | -1.02 | -1.18 |
| 2016 | -0.08 | -0.86 | -1.03 | -1.05 | -1.38 | -0.86 | -1.03 |
| 2017 | -0.08 | 0.84 | 0.69 | -0.45 | -0.83 | 0.84 | 0.69 |
| 2018 | -0.07 | 0.91 | 0.75 | -0.83 | -1.26 | 0.91 | 0.75 |
| 2019 | 0.27 | 0.62 | 0.47 | 0.75 | 0.41 | 0.62 | 0.47 |
| 2020 | 0.13 | -0.66 | -0.79 | -1.24 | -1.60 | -0.66 | -0.79 |
| 2021 | -0.14 | -1.10 | -1.23 | -0.07 | -0.39 | -1.10 | -1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.02

- Top 1% of name-days: -953% of the gross P&L (21% of the absolute contributions); top 10 names: 1727%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.27% against 0.13%).
- Against the market: long side 2.76% a year (Sharpe 0.25), short side -2.70% (Sharpe -0.25; positive = its names lagged the market); long share 4416%. Raw: long 10.66%, short -10.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1090% | 1.44% | 0.26 | 0.26 |
| mid | 617% | 0.81% | 0.14 | 0.35 |
| high | -1607% | -2.12% | -0.55 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -1.319% | -1000.9% | 1847 |
| ZONA@2004-01-02 | RPRX | 0.915% | 694.6% | 670 |
| XOMA@2004-01-02 | XOMA | 0.614% | 465.8% | 46 |
| VVUS@2004-01-02 | VVUS | 0.469% | 355.8% | 628 |
| ARIA@2004-01-02 |  | -0.451% | -342.2% | 1257 |
| PRTA@2012-12-21 | PRTA | 0.436% | 331.2% | 1781 |
| DVAX@2004-02-19 | DVAX | 0.424% | 321.9% | 855 |
| RCPT@2013-05-09 |  | 0.402% | 305.4% | 309 |
| VNDA@2006-04-12 | VNDA | 0.395% | 299.4% | 2065 |
| REGN@2004-01-02 | REGN | 0.389% | 295.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.15134 | 76.3% | 11.5538% | 877.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.03441 | 295.4% | -10.1666% | -772.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.04663 | 95.9% | 4.4731% | 339.8% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.03622 | 77.5% | 2.8080% | 213.3% |  |
| 2013-06-18 | MNKD@2004-07-28 | MNKD | 0.19060 | -12.4% | -2.3635% | -179.6% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.03363 | -64.0% | 2.1529% | 163.6% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.07060 | -30.0% | -2.1166% | -160.8% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | 0.18024 | 11.2% | 2.0148% | 153.1% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | -0.03229 | -58.3% | 1.8822% | 143.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.01348 | 130.4% | -1.7583% | -133.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.63

- Top 1% of name-days: 97% of the gross P&L (16% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe -0.69 (return a year -10.10% against -10.47%).
- Against the market: long side -6.68% a year (Sharpe -0.48), short side -3.82% (Sharpe -0.26; positive = its names lagged the market); long share 64%. Raw: long -1.37%, short -9.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | -1.95% | -0.20 | 0.20 |
| mid | 27% | -2.83% | -0.26 | 0.28 |
| high | 54% | -5.69% | -0.64 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -3.317% | 31.7% | 585 |
| RETA@2016-05-26 | RETA | 1.945% | -18.6% | 84 |
| OMER@2009-10-08 | OMER | -1.182% | 11.3% | 367 |
| VVUS@2004-01-02 | VVUS | -1.031% | 9.9% | 92 |
| CYTK@2004-04-29 | CYTK | -0.850% | 8.1% | 233 |
| ZFGN@2014-06-19 | ZFGN | -0.819% | 7.8% | 40 |
| VRX@2004-01-02 | BHC | 0.797% | -7.6% | 340 |
| EDIT@2016-02-03 | EDIT | 0.797% | -7.6% | 115 |
| ALNY@2004-05-28 | ALNY | -0.678% | 6.5% | 564 |
| WVE@2015-11-11 | WVE | -0.663% | 6.3% | 35 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.13994 | 73.9% | -10.3351% | 9.9% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.17550 | 57.0% | 10.0023% | -9.6% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.11733 | 77.5% | -9.0975% | 8.7% |  |
| 2012-07-16 | ALNY@2004-05-28 | ALNY | -0.15039 | 53.0% | -7.9760% | 7.6% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.17597 | -40.7% | 7.1559% | -6.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.06286 | 103.9% | 6.5304% | -6.2% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | -0.12990 | 43.1% | -5.5948% | 5.4% |  |
| 2021-01-28 | VIR@2019-10-11 | VIR | 0.18181 | -29.3% | -5.3272% | 5.1% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.10094 | 51.7% | -5.2189% | 5.0% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.05813 | 83.9% | -4.8770% | 4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.01 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **76,246**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
