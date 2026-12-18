# r2_fl31_voluntary_disclosure_abnormal__w126

FL31 abnormal voluntary disclosure: (V - base) / sqrt(base + 1), V the firm's count of voluntary 8-Ks (items within 7.01, 8.01, 9.01; no earnings 2.02 within a session, no M&A event within 5 sessions before) known on rows t-W .. t-1, base its count over the 504 sessions before scaled to W; W = 126.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.02** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.07 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.02 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1506% / 13% / -1427% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.83 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 21% |
| event IC (scored names only), mean / t-stat | 0.0006 / 1.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / -0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | -0.09 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.15 | -0.15 |
| residual Sharpe after momentum and reversal | -0.07 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | -0.12 |
| rank IC x 100 | 0.03 | 0.02 |
| IC t-stat | 0.83 | 0.44 |
| P&L t-stat, gross, unsmoothed | -0.47 | -0.47 |
| Sharpe, gross, best-net half-life | 0.02 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.58 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.02 | **-0.07** | 0.04 | 0.01 | 0.03 |
| unsmoothed (h0) | -0.15 | -0.21 | 0.04 | -0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.06 | 0.08 | -0.04 | 0.04 | -0.05 | 0.16 | -0.08 | 0.14 | -0.01 | -0.12 | -0.14 | -0.11 | -0.17 | 0.11 | 0.08 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.06 | -0.15 | -0.98% | 0.60% | 4.7% |
| 2 | -0.91 | -0.15 | -0.85% | 0.45% | 3.6% |
| 5 | -0.89 | -0.21 | -0.84% | 0.40% | 3.2% |
| 10 | -0.85 | -0.22 | -0.82% | 0.36% | 2.9% |
| 20 | -0.77 | -0.18 | -0.77% | 0.33% | 2.7% |
| 40 | -0.62 | -0.08 | -0.65% | 0.31% | 2.5% |
| 60 | -0.49 | 0.02 | -0.53% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.04 | 0.04 | 0.04 | 0.04 | 0.03 | 0.03 | 0.01 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | -0.00 | -0.00 | 0.01 | -0.00 | 0.00 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.88 | 0.30 | 0.59 | -0.43 | 0.88 | 0.30 |
| 2013 | -0.08 | 1.17 | 0.58 | -0.44 | -1.56 | 1.17 | 0.58 |
| 2014 | 0.11 | -0.14 | -0.71 | 0.39 | -0.68 | -0.14 | -0.71 |
| 2015 | -0.02 | 0.35 | -0.22 | -0.33 | -1.31 | 0.35 | -0.22 |
| 2016 | -0.21 | -1.66 | -2.18 | -1.85 | -2.74 | -1.66 | -2.18 |
| 2017 | -0.04 | -0.94 | -1.52 | -0.93 | -1.90 | -0.94 | -1.52 |
| 2018 | 0.23 | 0.43 | -0.09 | 0.96 | 0.02 | 0.43 | -0.09 |
| 2019 | 0.08 | 0.82 | 0.29 | -0.07 | -0.97 | 0.82 | 0.29 |
| 2020 | 0.09 | -0.22 | -0.61 | 0.51 | -0.27 | -0.22 | -0.61 |
| 2021 | -0.04 | -0.14 | -0.66 | -0.37 | -1.15 | -0.14 | -0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.02

- Top 1% of name-days: -1506% of the gross P&L (13% of the absolute contributions); top 10 names: -1427%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.02% against 0.02%).
- Against the market: long side 0.05% a year (Sharpe 0.07), short side -0.03% (Sharpe -0.04; positive = its names lagged the market); long share 212%. Raw: long 7.91%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.00% | 0.00 | 0.32 |
| mid | -466% | -0.09% | -0.11 | 0.33 |
| high | 558% | 0.10% | 0.14 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.098% | -521.3% | 2285 |
| WTW@2004-01-02 | WW | -0.042% | -225.0% | 2411 |
| STRP@2013-08-01 |  | -0.038% | -200.6% | 565 |
| ACAD@2004-05-27 | ACAD | 0.035% | 187.7% | 2245 |
| BWS@2004-01-02 | CAL | -0.034% | -180.6% | 2517 |
| AMHC@2004-01-02 | TVTY | -0.033% | -174.0% | 2517 |
| AMC@2013-12-18 | AMC | -0.030% | -159.3% | 1491 |
| BOOT@2014-10-30 | BOOT | -0.029% | -152.7% | 1471 |
| APPY@2007-08-28 | RIOT | -0.029% | -151.9% | 439 |
| CLF@2004-01-02 | CLF | 0.028% | 151.2% | 2223 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00134 | 295.4% | 0.3970% | 211.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00154 | 134.8% | -0.2076% | -110.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00137 | 145.0% | -0.1985% | -105.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00096 | 171.6% | -0.1649% | -87.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00078 | 199.7% | 0.1567% | 83.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00149 | 103.9% | -0.1544% | -82.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00089 | 170.8% | -0.1517% | -80.9% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00174 | 86.9% | 0.1508% | 80.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00076 | 193.5% | 0.1474% | 78.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00153 | 92.7% | -0.1422% | -75.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: 238% of the gross P&L (12% of the absolute contributions); top 10 names: 89%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.13% against -0.13%).
- Against the market: long side -0.04% a year (Sharpe -0.07), short side -0.07% (Sharpe -0.11; positive = its names lagged the market); long share 37%. Raw: long 7.81%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | -0.05% | -0.08 | 0.32 |
| mid | 205% | -0.28% | -0.35 | 0.33 |
| high | -139% | 0.19% | 0.27 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.069% | 51.0% | 2285 |
| BWS@2004-01-02 | CAL | -0.039% | 29.2% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.033% | 24.4% | 2181 |
| AMC@2013-12-18 | AMC | -0.032% | 23.9% | 1491 |
| OMI@2004-01-02 | OMI | 0.030% | -21.9% | 2367 |
| TGTX@2013-05-30 | TGTX | -0.028% | 20.7% | 1579 |
| CRC@2014-12-01 | CRC | -0.027% | 20.0% | 943 |
| AXSM@2015-11-19 | AXSM | 0.027% | -20.0% | 695 |
| FOLD@2007-05-31 | FOLD | 0.026% | -19.3% | 1783 |
| PRTA@2012-12-21 | PRTA | 0.026% | -19.0% | 1911 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00082 | 295.4% | 0.2431% | -18.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00086 | 193.5% | 0.1665% | -12.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00118 | 134.8% | -0.1590% | 11.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00088 | 172.2% | -0.1517% | 11.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00082 | 171.6% | -0.1404% | 10.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00080 | 170.8% | -0.1360% | 10.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00057 | 230.9% | -0.1325% | 9.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00082 | 145.0% | -0.1187% | 8.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00119 | 95.2% | -0.1132% | 8.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00104 | 108.0% | 0.1124% | -8.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.03 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **31,320**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
