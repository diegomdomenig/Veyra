# r2_pa7_resid_on_id_split__on63

PA7 with the overnight leg summed over 63 sessions (overnight momentum at a quarter), the intraday leg over 5.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.61 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.09 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.20 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.27 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.50 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 10.0% |
| cost-model cost a year | 2.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.74% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.90 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.02 | 0.90 |
| residual Sharpe after momentum and reversal | 0.61 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.95 |
| rank IC x 100 | 0.12 | 0.13 |
| IC t-stat | 1.20 | 1.18 |
| P&L t-stat, gross, unsmoothed | 2.27 | 1.99 |
| Sharpe, gross, best-net half-life | 0.86 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.07 |
| best-net half-life | 10 | 10 |
| style R² | 0.47 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.05 | **0.61** | 0.10 | 0.43 | 0.61 |
| unsmoothed (h0) | 1.02 | 0.57 | 0.09 | 0.50 | 0.70 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.22 | 0.07 | -0.12 | 0.09 | 0.25 | 0.20 | -0.59 | 0.12 | -0.05 | -0.04 | 0.07 | 0.05 | 0.06 | 0.14 | 0.47 | -1.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.78 | 1.02 | -4.04% | 6.12% | 48.6% |
| 2 | -0.50 | 1.05 | -1.05% | 3.02% | 24.0% |
| 5 | -0.10 | 0.97 | -0.21% | 1.89% | 15.0% |
| 10 | 0.04 | 0.86 | 0.07% | 1.26% | 10.0% |
| 20 | -0.01 | 0.66 | -0.01% | 0.85% | 6.8% |
| 40 | -0.21 | 0.38 | -0.31% | 0.61% | 4.9% |
| 60 | -0.37 | 0.19 | -0.51% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.17 | 0.19 | 0.17 | 0.14 | 0.11 | 0.13 | 0.16 | 0.20 | 0.18 | 0.19 | 0.15 | 0.15 | 0.14 | 0.12 | 0.14 | 0.04 | -0.03 | -0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 1.37 | -1.70 | 2.09 | -3.44 | 1.83 | 0.36 |
| 2013 | 0.28 | 2.81 | -0.65 | 2.85 | -3.41 | 1.99 | 0.39 |
| 2014 | 0.15 | 1.15 | -1.05 | 0.27 | -4.00 | 0.36 | -0.72 |
| 2015 | 0.24 | 1.53 | -1.02 | 1.35 | -3.58 | 0.06 | -1.22 |
| 2016 | -0.26 | -0.22 | -2.44 | -0.46 | -4.66 | -0.09 | -1.10 |
| 2017 | 0.72 | 2.43 | -0.36 | 3.30 | -2.26 | 2.06 | 0.69 |
| 2018 | -0.04 | -0.39 | -2.89 | 0.42 | -4.33 | -1.61 | -2.75 |
| 2019 | -0.77 | -1.12 | -3.47 | -1.89 | -6.58 | -0.61 | -1.83 |
| 2020 | 0.31 | 1.60 | 0.94 | 1.86 | 0.70 | 1.46 | 1.09 |
| 2021 | 0.43 | 2.52 | 1.11 | 1.79 | -0.86 | 3.36 | 2.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.05

- Top 1% of name-days: 40% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 2.22% against 2.22%).
- Against the market: long side 1.07% a year (Sharpe 0.98), short side 1.15% (Sharpe 1.02; positive = its names lagged the market); long share 48%. Raw: long 8.95%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.58% | 0.60 | 0.34 |
| mid | 45% | 0.99% | 1.03 | 0.33 |
| high | 29% | 0.65% | 0.71 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.042% | -1.9% | 1910 |
| MTW@2004-01-02 | MTW | 0.031% | 1.4% | 2328 |
| GME@2004-01-02 | GME | 0.031% | 1.4% | 2199 |
| GLNG@2004-01-02 | GLNG | 0.029% | 1.3% | 2517 |
| INSM@2004-01-02 | INSM | 0.026% | 1.2% | 1993 |
| NBL@2004-01-02 |  | 0.025% | 1.1% | 2210 |
| BWS@2004-01-02 | CAL | 0.025% | 1.1% | 2517 |
| MOH@2004-01-02 | MOH | 0.024% | 1.1% | 2517 |
| UFPI@2004-01-02 | UFPI | 0.023% | 1.0% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.023% | -1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00085 | 295.4% | -0.2506% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00111 | 171.6% | 0.1909% | 0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00111 | 172.2% | 0.1903% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00110 | 170.8% | 0.1883% | 0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00110 | 145.0% | 0.1594% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00068 | 193.5% | 0.1324% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00090 | 146.0% | 0.1319% | 0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00121 | 103.9% | 0.1253% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1235% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00108 | 112.2% | -0.1208% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.02

- Top 1% of name-days: 50% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.33% against 2.33%).
- Against the market: long side 1.19% a year (Sharpe 0.99), short side 1.15% (Sharpe 0.97; positive = its names lagged the market); long share 51%. Raw: long 9.06%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.67% | 0.66 | 0.34 |
| mid | 43% | 1.00% | 0.98 | 0.33 |
| high | 28% | 0.66% | 0.72 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.034% | -1.5% | 1910 |
| BWS@2004-01-02 | CAL | 0.032% | 1.4% | 2517 |
| CWEI@2004-01-02 |  | -0.029% | -1.3% | 1338 |
| GLNG@2004-01-02 | GLNG | 0.028% | 1.2% | 2517 |
| MTW@2004-01-02 | MTW | 0.026% | 1.1% | 2328 |
| PAAS@2004-01-02 | PAAS | 0.024% | 1.0% | 2517 |
| WNC@2004-01-02 | WNC | 0.024% | 1.0% | 2477 |
| APA@2004-01-02 | APA | -0.023% | -1.0% | 2452 |
| NBL@2004-01-02 |  | 0.022% | 0.9% | 2206 |
| RRGB@2004-01-02 | RRGB | -0.021% | -0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00074 | 295.4% | -0.2172% | -0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00104 | 193.5% | 0.2019% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00093 | 170.8% | 0.1585% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1441% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1341% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00107 | 119.6% | 0.1282% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00109 | 109.7% | 0.1199% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00113 | 103.9% | 0.1176% | 0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00097 | 120.1% | -0.1164% | -0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00092 | 121.7% | 0.1123% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.22 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **19,938**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
