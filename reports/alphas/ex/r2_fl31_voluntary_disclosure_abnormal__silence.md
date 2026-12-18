# r2_fl31_voluntary_disclosure_abnormal__silence

FL31 silence (variant c): -min(sessions since the firm's last voluntary 8-K / its median gap between voluntary 8-Ks over the 480 sessions to that filing, 5), for firms with 6+ voluntary 8-Ks on rows t-504 .. t-1, else 0.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.52 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.73 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -89% / 11% / -51% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.39 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 64% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.53 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 0.45% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.34 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.50 | 0.28 |
| residual Sharpe after momentum and reversal | 0.52 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.46 |
| rank IC x 100 | 0.13 | 0.03 |
| IC t-stat | 2.39 | 0.56 |
| P&L t-stat, gross, unsmoothed | 1.53 | 0.91 |
| Sharpe, gross, best-net half-life | 0.57 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | -0.07 |
| best-net half-life | 20 | 20 |
| style R² | 0.19 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.57 | **0.52** | 0.08 | -0.02 | 0.10 |
| unsmoothed (h0) | 0.50 | 0.48 | 0.07 | -0.03 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.13 | 0.03 | 0.10 | -0.07 | -0.16 | 0.29 | 0.05 | 0.22 | 0.09 | -0.17 | -0.19 | -0.03 | -0.24 | 0.13 | 0.19 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.50 | -0.13% | 0.44% | 3.5% |
| 2 | 0.02 | 0.54 | 0.02% | 0.34% | 2.7% |
| 5 | 0.07 | 0.56 | 0.08% | 0.30% | 2.4% |
| 10 | 0.11 | 0.57 | 0.12% | 0.28% | 2.2% |
| 20 | 0.13 | 0.57 | 0.15% | 0.25% | 2.0% |
| 40 | 0.13 | 0.55 | 0.15% | 0.24% | 1.9% |
| 60 | 0.13 | 0.54 | 0.15% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.13 | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.12 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | -1.01 | -1.51 | -1.07 | -1.79 | -1.01 | -1.51 |
| 2013 | 0.11 | 0.63 | 0.06 | 0.65 | -0.17 | 0.63 | 0.06 |
| 2014 | 0.36 | 1.24 | 0.73 | 0.99 | 0.28 | 1.24 | 0.73 |
| 2015 | 0.12 | 1.01 | 0.49 | 0.88 | 0.16 | 1.01 | 0.49 |
| 2016 | -0.00 | 0.19 | -0.31 | 0.41 | -0.27 | 0.19 | -0.31 |
| 2017 | -0.12 | -0.29 | -0.80 | -0.54 | -1.25 | -0.29 | -0.80 |
| 2018 | 0.36 | 2.79 | 2.32 | 2.34 | 1.70 | 2.79 | 2.32 |
| 2019 | -0.10 | -0.26 | -0.70 | 0.12 | -0.46 | -0.26 | -0.70 |
| 2020 | 0.26 | 1.47 | 1.11 | 1.15 | 0.70 | 1.47 | 1.11 |
| 2021 | 0.24 | -0.22 | -0.56 | -0.14 | -0.62 | -0.22 | -0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.57

- Top 1% of name-days: -89% of the gross P&L (11% of the absolute contributions); top 10 names: -51%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 0.80% against 0.66%).
- Against the market: long side 0.21% a year (Sharpe 0.46), short side 0.45% (Sharpe 0.48; positive = its names lagged the market); long share 32%. Raw: long 8.08%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.32% | 0.50 | 0.31 |
| mid | 54% | 0.36% | 0.53 | 0.33 |
| high | -2% | -0.02% | -0.03 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | -0.038% | -5.9% | 926 |
| PCYC@2004-01-02 |  | -0.037% | -5.6% | 857 |
| PETS@2004-01-23 | PETS | -0.035% | -5.3% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.034% | -5.2% | 1595 |
| AMED@2004-01-02 | AMED | -0.034% | -5.1% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.034% | -5.1% | 985 |
| MU@2004-01-02 | MU | -0.033% | -5.0% | 2517 |
| MED@2004-01-02 | MED | -0.032% | -4.8% | 2517 |
| MELI@2007-08-10 | MELI | -0.029% | -4.5% | 2517 |
| TDG@2006-03-15 | TDG | -0.029% | -4.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00121 | 193.5% | -0.2349% | -3.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00127 | 171.6% | -0.2180% | -3.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00060 | 281.1% | 0.1684% | 2.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00051 | 295.4% | -0.1517% | -2.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00085 | 172.2% | -0.1456% | -2.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00074 | 170.8% | -0.1262% | -1.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00117 | 95.2% | -0.1118% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00047 | 230.9% | -0.1082% | -1.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00103 | 99.8% | -0.1027% | -1.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00087 | 114.4% | -0.1000% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: -122% of the gross P&L (12% of the absolute contributions); top 10 names: -45%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 0.71% against 0.57%).
- Against the market: long side 0.20% a year (Sharpe 0.43), short side 0.36% (Sharpe 0.39; positive = its names lagged the market); long share 35%. Raw: long 8.07%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 0.34% | 0.52 | 0.31 |
| mid | 48% | 0.27% | 0.40 | 0.33 |
| high | -8% | -0.05% | -0.07 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.043% | -7.6% | 1595 |
| PCYC@2004-01-02 |  | -0.035% | -6.2% | 857 |
| IMMU@2004-01-02 |  | -0.033% | -5.9% | 926 |
| AMED@2004-01-02 | AMED | -0.032% | -5.7% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.032% | -5.7% | 985 |
| ICPT@2012-10-11 | ICPT | 0.031% | 5.5% | 2014 |
| PETS@2004-01-23 | PETS | -0.029% | -5.1% | 2517 |
| MU@2004-01-02 | MU | -0.028% | -5.0% | 2517 |
| MELI@2007-08-10 | MELI | -0.028% | -4.9% | 2517 |
| MED@2004-01-02 | MED | -0.028% | -4.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00132 | 193.5% | -0.2546% | -4.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00124 | 171.6% | -0.2126% | -3.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00063 | 295.4% | -0.1853% | -3.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00096 | 172.2% | -0.1658% | -2.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00058 | 281.1% | 0.1634% | 2.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00090 | 170.8% | -0.1537% | -2.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00056 | 230.9% | -0.1296% | -2.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00123 | 95.2% | -0.1174% | -2.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00093 | 114.4% | -0.1061% | -1.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00103 | 95.9% | -0.0989% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.18 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **31,782**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
