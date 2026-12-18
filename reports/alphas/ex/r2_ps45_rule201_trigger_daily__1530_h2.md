# r2_ps45_rule201_trigger_daily__1530_h2

__1530 held 2 sessions (events of day t at 15:30 and full days t-1 .. t-1): catalogue H.

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.06** |
| Sharpe, gross, unsmoothed | -1.61 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.10 / -1.61 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.16 / -1.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 294% / 24% / 334% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.69 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0280 / -7.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -4.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -1.64 |
| annual return, net of 5 bps | -1.48% |
| daily turnover | 7.9% |
| cost-model cost a year | 5.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.06% / -0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | -0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -1.61 | -1.54 |
| residual Sharpe after momentum and reversal | -0.10 | -0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.14 |
| rank IC x 100 | -0.13 | -0.33 |
| IC t-stat | -0.69 | -2.28 |
| P&L t-stat, gross, unsmoothed | -4.97 | -4.81 |
| Sharpe, gross, best-net half-life | -0.06 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.06 | **-0.10** | 0.00 | 0.04 | 0.00 |
| unsmoothed (h0) | -1.61 | -1.61 | -0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.15 | -0.24 | -0.02 | 0.06 | -0.10 | -0.02 | -0.04 | -0.04 | 0.13 | 0.05 | 0.01 | 0.16 | 0.08 | -0.06 | 0.11 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.65 | -1.61 | -24.80% | 13.59% | 107.9% |
| 2 | -2.90 | -1.52 | -12.87% | 5.87% | 46.6% |
| 5 | -1.98 | -1.01 | -7.18% | 3.27% | 25.9% |
| 10 | -1.28 | -0.59 | -4.34% | 2.10% | 16.6% |
| 20 | -0.78 | -0.27 | -2.59% | 1.43% | 11.4% |
| 40 | -0.50 | -0.11 | -1.74% | 1.10% | 8.7% |
| 60 | -0.41 | -0.06 | -1.48% | 1.00% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | 0.04 | -0.11 | -0.20 | -0.35 | -0.42 | -0.51 | -0.47 | -0.35 | -0.16 | -0.28 | -0.46 | -0.32 | -0.34 | -0.55 | -0.57 | -0.50 | -0.30 | -0.24 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.81 | -0.89 | -1.09 | -1.16 | -2.93 | -0.89 | -1.09 |
| 2013 | 0.01 | -0.22 | -0.64 | -1.38 | -3.42 | -0.22 | -0.64 |
| 2014 | -1.03 | 0.44 | 0.09 | 0.09 | -2.07 | 0.44 | 0.09 |
| 2015 | -0.66 | -0.55 | -0.94 | -3.33 | -5.74 | -0.55 | -0.94 |
| 2016 | 1.32 | 1.06 | 0.61 | 0.23 | -1.72 | 1.06 | 0.61 |
| 2017 | 0.02 | -1.31 | -1.69 | -2.61 | -4.78 | -1.31 | -1.69 |
| 2018 | -0.35 | -0.43 | -0.85 | -3.97 | -6.37 | -0.43 | -0.85 |
| 2019 | 0.13 | -0.76 | -1.14 | -1.54 | -3.34 | -0.76 | -1.14 |
| 2020 | 0.42 | 0.52 | 0.07 | -1.78 | -4.02 | 0.52 | 0.07 |
| 2021 | -0.37 | 1.23 | 0.93 | -1.61 | -3.43 | 1.23 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.06

- Top 1% of name-days: 294% of the gross P&L (24% of the absolute contributions); top 10 names: 334%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.48% against -0.23%).
- Against the market: long side 0.06% a year (Sharpe 0.02), short side -0.28% (Sharpe -0.07; positive = its names lagged the market); long share -25%. Raw: long 7.92%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 172% | -0.40% | -0.22 | 0.36 |
| mid | 73% | -0.17% | -0.07 | 0.36 |
| high | -145% | 0.34% | 0.19 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.468% | 201.7% | 2328 |
| MARA@2014-07-28 | MARA | 0.276% | -119.1% | 251 |
| ALLK@2018-07-19 | ALLK | -0.211% | 90.9% | 610 |
| PBYI@2012-10-19 | PBYI | -0.156% | 67.0% | 1951 |
| CWEI@2004-01-02 |  | 0.141% | -60.8% | 1340 |
| FUV@2017-09-21 | FUV | -0.122% | 52.6% | 232 |
| SPWRA@2008-09-30 | SPWR | -0.122% | 52.3% | 2331 |
| NLNK@2011-11-11 | NLNK | -0.116% | 50.1% | 1049 |
| FCEL@2004-01-02 | FCEL | 0.109% | -46.8% | 273 |
| NTLA@2016-05-06 | NTLA | -0.107% | 46.0% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.02353 | 199.7% | -4.6998% | 202.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.01626 | 110.5% | -1.7969% | 77.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00534 | 295.4% | -1.5771% | 68.0% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.02236 | 47.2% | 1.0541% | -45.4% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.02184 | 41.2% | -0.8991% | 38.8% |  |
| 2021-01-05 | MARA@2014-07-28 | MARA | 0.03325 | 23.4% | 0.7791% | -33.6% |  |
| 2017-11-02 | ZAGG@2009-11-10 | ZAGG | -0.03492 | 20.1% | -0.7007% | 30.2% |  |
| 2021-08-03 | MOXC@2016-11-15 | MOXC | -0.02809 | -24.7% | 0.6945% | -29.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00856 | -81.2% | -0.6945% | 29.9% | yes |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.01471 | 46.8% | 0.6883% | -29.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -1.61

- Top 1% of name-days: 115% of the gross P&L (53% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe -1.67 (return a year -10.26% against -10.96%).
- Against the market: long side -10.27% a year (Sharpe -1.68), short side -0.69% (Sharpe -0.10; positive = its names lagged the market); long share 94%. Raw: long -2.51%, short -8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | -6.59% | -1.54 | 0.35 |
| mid | 35% | -3.85% | -0.91 | 0.35 |
| high | 5% | -0.52% | -0.15 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZONA@2004-01-02 | RPRX | -0.485% | 4.4% | 673 |
| TACX@2004-01-27 | HMNY | -0.433% | 4.0% | 81 |
| I@2013-04-18 | I | -0.358% | 3.3% | 420 |
| BAS@2005-12-09 | BAS | -0.288% | 2.6% | 1381 |
| MDXG@2013-04-25 | MDXG | -0.253% | 2.3% | 949 |
| OMER@2009-10-08 | OMER | -0.250% | 2.3% | 1742 |
| DERM@2014-10-03 |  | -0.235% | 2.1% | 749 |
| MWK@2019-06-12 | ATER | 0.235% | -2.1% | 169 |
| IDIX@2004-07-22 |  | -0.217% | 2.0% | 212 |
| RCPT@2013-05-09 |  | -0.214% | 2.0% | 335 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.02094 | 199.7% | -4.1831% | 3.8% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.04561 | 73.9% | 3.3684% | -3.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.04319 | 76.3% | -3.2975% | 3.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01980 | 130.4% | 2.5819% | -2.4% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.04256 | -60.0% | 2.5534% | -2.3% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.02887 | 84.4% | -2.4350% | 2.2% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.02737 | -72.0% | -1.9700% | 1.8% |  |
| 2017-12-28 | TACX@2004-01-27 | HMNY | -0.06967 | 28.0% | -1.9518% | 1.8% |  |
| 2014-06-10 | RCPT@2013-05-09 | RCPT | -0.04847 | 36.8% | -1.7827% | 1.6% |  |
| 2014-01-02 | KNDI@2008-03-18 | KNDI | -0.10042 | 15.7% | -1.5757% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | -0.08 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **45,894**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
