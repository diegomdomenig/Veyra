# r2_pm6_id_mom_term__sign_tot_xmom

Total-return up/down-day balance with the total 12-1 T-stat regressed out.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.31 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.59 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -181% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 2.58 |
| IC t-stat (Newey-West, 10 lags) | 8.41 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 8.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.45 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 0.63% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.20 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.46 | 0.19 |
| residual Sharpe after momentum and reversal | 0.31 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.29 |
| rank IC x 100 | 0.67 | 0.68 |
| IC t-stat | 8.41 | 6.74 |
| P&L t-stat, gross, unsmoothed | 1.45 | 0.62 |
| Sharpe, gross, best-net half-life | 0.47 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | -0.05 |
| best-net half-life | 10 | 10 |
| style R² | 0.51 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.48 | **0.31** | 0.28 | -0.00 | 0.43 |
| unsmoothed (h0) | 0.46 | 0.26 | 0.28 | 0.01 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.12 | -0.02 | 0.08 | -0.04 | -0.10 | 0.59 | 0.01 | 0.44 | 0.10 | -0.29 | -0.32 | -0.11 | -0.20 | 0.30 | 0.51 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.46 | -0.51% | 1.16% | 9.2% |
| 2 | 0.05 | 0.46 | 0.09% | 0.55% | 4.4% |
| 5 | 0.14 | 0.48 | 0.27% | 0.41% | 3.3% |
| 10 | 0.17 | 0.47 | 0.32% | 0.35% | 2.8% |
| 20 | 0.16 | 0.45 | 0.31% | 0.31% | 2.4% |
| 40 | 0.13 | 0.41 | 0.25% | 0.28% | 2.3% |
| 60 | 0.11 | 0.39 | 0.22% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | 0.66 | 0.65 | 0.66 | 0.66 | 0.66 | 0.66 | 0.68 | 0.68 | 0.67 | 0.67 | 0.68 | 0.68 | 0.68 | 0.68 | 0.67 | 0.67 | 0.67 | 0.66 | 0.66 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 0.54 | -0.05 | 0.06 | -1.23 | 0.77 | 0.24 |
| 2013 | 0.50 | 0.12 | -0.44 | 0.03 | -1.19 | 0.13 | -0.37 |
| 2014 | 0.44 | -0.45 | -1.01 | -0.35 | -1.57 | -0.48 | -0.98 |
| 2015 | 1.01 | 1.75 | 1.46 | 1.85 | 1.23 | 1.67 | 1.40 |
| 2016 | 0.31 | -0.25 | -0.58 | -0.11 | -0.82 | -0.36 | -0.66 |
| 2017 | 0.93 | 0.87 | 0.45 | 1.02 | 0.12 | 0.84 | 0.46 |
| 2018 | 0.74 | 1.26 | 0.83 | 1.09 | 0.18 | 1.35 | 0.96 |
| 2019 | 0.43 | -0.66 | -1.02 | -0.56 | -1.33 | -0.70 | -1.02 |
| 2020 | 1.05 | 1.03 | 0.79 | 0.95 | 0.49 | 1.04 | 0.82 |
| 2021 | 0.76 | 0.15 | -0.10 | 0.03 | -0.49 | 0.18 | -0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.48

- Top 1% of name-days: -181% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.13% against 0.93%).
- Against the market: long side 0.27% a year (Sharpe 0.27), short side 0.64% (Sharpe 0.56; positive = its names lagged the market); long share 30%. Raw: long 8.14%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.14% | 0.15 | 0.33 |
| mid | 60% | 0.56% | 0.53 | 0.34 |
| high | 25% | 0.24% | 0.26 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.067% | -7.2% | 2285 |
| NVAX@2004-01-02 | NVAX | -0.048% | -5.2% | 985 |
| AMC@2013-12-18 | AMC | -0.045% | -4.9% | 1491 |
| ICPT@2012-10-11 | ICPT | -0.035% | -3.7% | 2014 |
| TSLA@2010-06-29 | TSLA | 0.031% | 3.3% | 2517 |
| USNA@2004-01-02 | USNA | 0.030% | 3.2% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.030% | 3.2% | 2331 |
| PAYC@2014-04-15 | PAYC | 0.029% | 3.1% | 1701 |
| RGEN@2004-01-02 | RGEN | 0.029% | 3.1% | 1911 |
| TDSC@2004-01-02 | DDD | 0.027% | 2.9% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00106 | 295.4% | -0.3118% | -3.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00086 | 281.1% | -0.2412% | -2.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00194 | 95.2% | -0.1847% | -2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00120 | 134.8% | -0.1612% | -1.7% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00202 | 78.6% | 0.1591% | 1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00135 | 103.9% | -0.1403% | -1.5% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00151 | -91.8% | 0.1384% | 1.5% | yes |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00090 | 146.0% | -0.1314% | -1.4% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00174 | 75.0% | -0.1306% | -1.4% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00209 | 58.7% | -0.1228% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: -196% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.08% against 0.89%).
- Against the market: long side 0.24% a year (Sharpe 0.24), short side 0.62% (Sharpe 0.55; positive = its names lagged the market); long share 28%. Raw: long 8.12%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.09% | 0.10 | 0.33 |
| mid | 65% | 0.58% | 0.55 | 0.34 |
| high | 24% | 0.22% | 0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.064% | -7.2% | 2285 |
| NVAX@2004-01-02 | NVAX | -0.052% | -5.8% | 985 |
| AMC@2013-12-18 | AMC | -0.044% | -4.9% | 1491 |
| ICPT@2012-10-11 | ICPT | -0.035% | -3.9% | 2014 |
| TSLA@2010-06-29 | TSLA | 0.031% | 3.5% | 2517 |
| USNA@2004-01-02 | USNA | 0.031% | 3.4% | 2517 |
| RGEN@2004-01-02 | RGEN | 0.029% | 3.2% | 1911 |
| SPWRA@2008-09-30 | SPWR | 0.029% | 3.2% | 2331 |
| PAYC@2014-04-15 | PAYC | 0.028% | 3.2% | 1701 |
| CLVS@2011-11-16 | CLVS | 0.027% | 3.0% | 1913 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00100 | 295.4% | -0.2955% | -3.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00083 | 281.1% | -0.2329% | -2.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00187 | 95.2% | -0.1780% | -2.0% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00204 | 78.6% | 0.1606% | 1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00118 | 134.8% | -0.1589% | -1.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00132 | 103.9% | -0.1370% | -1.5% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00147 | -91.8% | 0.1353% | 1.5% | yes |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00090 | 146.0% | -0.1316% | -1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00070 | 172.2% | -0.1208% | -1.4% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00158 | 75.0% | -0.1187% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.80 | 0.78 |

## Trials

Trials in this window, every evaluation counted: **5,770**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
