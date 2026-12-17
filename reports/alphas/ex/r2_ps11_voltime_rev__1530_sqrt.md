# r2_ps11_voltime_rev__1530_sqrt

__1530 with the clock on q**0.5: half way between sessions and volume (PA3's best weight was half strength).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.45 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.88 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 2.00 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 2.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.23 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 17.8% |
| cost-model cost a year | 5.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.77% / 1.27% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.64 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.83 | 0.58 |
| residual Sharpe after momentum and reversal | 0.45 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.67 |
| rank IC x 100 | 0.33 | 0.43 |
| IC t-stat | 2.00 | 2.13 |
| P&L t-stat, gross, unsmoothed | 2.23 | 1.74 |
| Sharpe, gross, best-net half-life | 0.77 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.05 |
| best-net half-life | 10 | 10 |
| style R² | 0.65 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.85 | **0.45** | -0.02 | 0.98 | 0.90 |
| unsmoothed (h0) | 0.83 | 0.33 | 0.02 | 0.88 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.38 | 0.06 | -0.11 | 0.06 | 0.24 | -0.24 | -0.70 | -0.05 | -0.25 | 0.12 | 0.25 | 0.15 | 0.06 | -0.02 | 0.65 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | 0.83 | -4.09% | 6.96% | 55.3% |
| 2 | -0.27 | 0.85 | -1.04% | 4.09% | 32.5% |
| 5 | -0.00 | 0.81 | -0.01% | 2.96% | 23.5% |
| 10 | 0.14 | 0.77 | 0.55% | 2.24% | 17.8% |
| 20 | 0.11 | 0.59 | 0.45% | 1.67% | 13.3% |
| 40 | -0.02 | 0.33 | -0.11% | 1.26% | 10.0% |
| 60 | -0.12 | 0.18 | -0.54% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.04 | 0.02 | -0.04 | -0.11 | -0.13 | -0.12 | -0.10 | -0.05 | 0.00 | 0.07 | 0.08 | 0.02 | -0.07 | -0.11 | -0.06 | -0.03 | -0.04 | -0.07 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 1.73 | -0.78 | 2.06 | -2.26 | 1.90 | 0.75 |
| 2013 | 0.51 | 1.74 | -1.21 | 1.63 | -3.32 | 0.54 | -0.85 |
| 2014 | 0.18 | -0.15 | -1.87 | -0.18 | -3.33 | -0.57 | -1.41 |
| 2015 | 0.29 | 0.30 | -1.28 | 0.74 | -2.12 | -0.47 | -1.23 |
| 2016 | 0.10 | 0.21 | -1.46 | 0.53 | -2.17 | 1.26 | 0.35 |
| 2017 | 0.55 | 1.07 | -1.13 | 0.69 | -3.08 | 1.14 | -0.01 |
| 2018 | 0.50 | 1.68 | -0.40 | 1.81 | -1.71 | 0.53 | -0.50 |
| 2019 | -0.38 | -0.01 | -1.73 | -0.83 | -3.81 | 1.76 | 0.79 |
| 2020 | 1.14 | 1.86 | 1.38 | 1.98 | 1.15 | 1.26 | 0.99 |
| 2021 | 0.11 | 0.74 | -0.16 | 0.34 | -1.16 | 1.12 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.85

- Top 1% of name-days: 66% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 3.32% against 3.30%).
- Against the market: long side 1.85% a year (Sharpe 0.87), short side 1.45% (Sharpe 0.79; positive = its names lagged the market); long share 56%. Raw: long 9.70%, short -6.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.86% | 0.59 | 0.34 |
| mid | 42% | 1.38% | 0.92 | 0.34 |
| high | 32% | 1.07% | 0.69 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.037% | -1.1% | 2285 |
| ICPT@2004-01-02 | ICPT | -0.031% | -0.9% | 2014 |
| CWEI@2004-01-02 |  | -0.029% | -0.9% | 1340 |
| UNFI@2004-01-02 | UNFI | -0.029% | -0.9% | 2517 |
| NX@2004-01-02 | NX | 0.027% | 0.8% | 2517 |
| GCO@2004-01-02 | GCO | 0.026% | 0.8% | 2517 |
| X@2004-01-02 | X | -0.026% | -0.8% | 2517 |
| INSM@2004-01-02 | INSM | 0.026% | 0.8% | 2055 |
| CHRS@2014-11-06 | CHRS | 0.024% | 0.7% | 1491 |
| MGNX@2013-10-10 | MGNX | 0.023% | 0.7% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00087 | 281.1% | -0.2436% | -0.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00071 | 229.0% | -0.1633% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00116 | 134.8% | -0.1560% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00087 | 171.6% | 0.1499% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00100 | 145.0% | 0.1451% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00106 | 112.4% | -0.1193% | -0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00123 | 95.2% | -0.1169% | -0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00106 | 109.7% | 0.1160% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00121 | 95.1% | -0.1149% | -0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00087 | 124.5% | 0.1080% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: 43% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 3.15% against 3.13%).
- Against the market: long side 1.44% a year (Sharpe 0.71), short side 1.68% (Sharpe 0.92; positive = its names lagged the market); long share 46%. Raw: long 9.30%, short -6.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 1.49% | 1.05 | 0.34 |
| mid | 33% | 1.04% | 0.69 | 0.34 |
| high | 19% | 0.60% | 0.41 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.046% | -1.5% | 2285 |
| ICPT@2004-01-02 | ICPT | -0.044% | -1.4% | 2013 |
| CWEI@2004-01-02 |  | -0.035% | -1.1% | 1336 |
| GCO@2004-01-02 | GCO | 0.033% | 1.0% | 2517 |
| KOP@2006-02-01 | KOP | 0.028% | 0.9% | 2496 |
| NAHC@2005-04-21 | HOLI | 0.027% | 0.9% | 2390 |
| NX@2004-01-02 | NX | 0.027% | 0.9% | 2517 |
| CAKE@2004-01-02 | CAKE | 0.024% | 0.8% | 2517 |
| W@2014-10-02 | W | -0.023% | -0.7% | 1574 |
| WNC@2004-01-02 | WNC | 0.023% | 0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00067 | 281.1% | -0.1881% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00116 | 134.8% | -0.1561% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00163 | 95.2% | -0.1555% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00049 | 295.4% | 0.1452% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00090 | 145.0% | 0.1311% | 0.4% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00068 | 188.8% | -0.1278% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00106 | 119.6% | 0.1265% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00115 | 109.7% | 0.1264% | 0.4% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00051 | 229.0% | -0.1176% | -0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00092 | 124.5% | 0.1149% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.20 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **4,034**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
