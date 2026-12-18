# r2_ma25_release_day_return_seasonality__long_payrolls

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: ``__long`` on payroll eves only.

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.12 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.16 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -112% / 11% / -27% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.89 |
| IC t-stat (Newey-West, 10 lags) | 0.65 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.33 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / 0.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 5% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.33 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.11 | 0.20 |
| residual Sharpe after momentum and reversal | 0.12 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.31 |
| rank IC x 100 | 0.19 | 0.32 |
| IC t-stat | 0.65 | 0.87 |
| P&L t-stat, gross, unsmoothed | 0.33 | 0.63 |
| Sharpe, gross, best-net half-life | 0.15 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | 0.03 |
| best-net half-life | 20 | 20 |
| style R² | 0.08 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.15 | **0.12** | 0.06 | -0.02 | 0.04 |
| unsmoothed (h0) | 0.11 | 0.08 | 0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.05 | -0.02 | 0.11 | -0.12 | -0.03 | 0.16 | -0.01 | 0.06 | 0.11 | -0.08 | 0.01 | -0.01 | 0.06 | -0.02 | 0.08 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.92 | 0.11 | -1.18% | 1.20% | 9.5% |
| 2 | -1.85 | -0.16 | -1.42% | 1.24% | 9.9% |
| 5 | -1.69 | -0.32 | -1.76% | 1.30% | 10.3% |
| 10 | -0.53 | 0.15 | -0.70% | 0.66% | 5.2% |
| 20 | -0.28 | 0.15 | -0.33% | 0.25% | 2.0% |
| 40 | -0.39 | 0.04 | -0.45% | 0.25% | 2.0% |
| 60 | -0.44 | -0.01 | -0.51% | 0.25% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | -0.50 | -0.12 | -0.30 | 0.24 | 0.42 | -0.52 | 0.21 | -0.04 | -0.52 | 0.13 | -0.08 | 0.30 | -0.08 | 0.30 | 0.17 | -0.68 | 0.86 | 0.39 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 1.51 | 0.63 | 0.49 | -3.73 | 1.27 | 0.79 |
| 2013 | 0.03 | -1.16 | -2.15 | -0.65 | -4.55 | -0.32 | -0.85 |
| 2014 | 1.14 | -0.84 | -1.75 | 0.15 | -4.07 | -0.28 | -0.77 |
| 2015 | 0.07 | -0.76 | -1.60 | 0.22 | -2.27 | -1.55 | -2.05 |
| 2016 | 0.45 | 0.01 | -0.68 | -0.07 | -3.59 | 0.73 | 0.31 |
| 2017 | 1.34 | 0.97 | 0.13 | 1.12 | -2.27 | 0.44 | 0.02 |
| 2018 | -1.01 | -0.28 | -1.00 | -0.40 | -3.70 | -0.59 | -1.01 |
| 2019 | -1.00 | 0.46 | -0.31 | -0.92 | -3.61 | 1.42 | 0.96 |
| 2020 | -0.39 | 0.00 | -0.50 | -1.13 | -3.23 | 0.27 | -0.10 |
| 2021 | 0.99 | 0.80 | 0.33 | 1.21 | -0.94 | -0.11 | -0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.15

- Top 1% of name-days: -112% of the gross P&L (11% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.21% against 0.20%).
- Against the market: long side 0.24% a year (Sharpe 0.35), short side -0.04% (Sharpe -0.05; positive = its names lagged the market); long share 117%. Raw: long 6.99%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -74% | -0.14% | -0.17 | 0.32 |
| mid | 70% | 0.14% | 0.19 | 0.32 |
| high | 104% | 0.20% | 0.31 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CROX@2006-02-08 | CROX | -0.033% | -16.7% | 2385 |
| EXAS@2004-01-02 | EXAS | 0.030% | 15.4% | 2385 |
| SGMS@2004-01-02 | SGMS | -0.030% | -15.3% | 2385 |
| CWEI@2004-01-02 |  | 0.030% | 15.2% | 1264 |
| AMD@2004-01-02 | AMD | -0.028% | -14.1% | 1457 |
| ZGNX@2010-11-23 | ZGNX | 0.025% | 12.5% | 1497 |
| ABFS@2004-01-02 | ARCB | -0.024% | -12.3% | 2385 |
| WING@2015-06-12 | WING | 0.023% | 11.8% | 1157 |
| SEDG@2015-03-26 | SEDG | -0.023% | -11.6% | 1218 |
| PI@2016-07-21 | PI | -0.023% | -11.6% | 899 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00112 | 172.2% | 0.1926% | 9.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00118 | 121.7% | -0.1435% | -7.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00086 | 140.1% | 0.1210% | 6.2% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00154 | 76.2% | -0.1175% | -6.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00121 | 95.2% | 0.1154% | 5.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00121 | -81.2% | -0.0980% | -5.0% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00056 | 170.8% | 0.0961% | 4.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00032 | 295.4% | 0.0952% | 4.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00055 | 171.6% | -0.0944% | -4.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00108 | 87.3% | 0.0941% | 4.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: 27% of the gross P&L (11% of the absolute contributions); top 10 names: 197%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.03% against 0.04%).
- Against the market: long side 0.03% a year (Sharpe 0.16), short side 0.01% (Sharpe 0.03; positive = its names lagged the market); long share 81%. Raw: long 1.56%, short -1.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 251% | 0.09% | 0.42 | 0.02 |
| mid | -190% | -0.07% | -0.37 | 0.02 |
| high | 38% | 0.01% | 0.09 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CHRS@2014-11-06 | CHRS | 0.011% | 30.4% | 66 |
| NUS@2004-01-02 | NUS | 0.010% | 29.0% | 120 |
| ERII@2008-07-02 | ERII | 0.010% | 28.3% | 62 |
| ITT@2004-01-02 | ITT | 0.009% | 25.0% | 120 |
| GCO@2004-01-02 | GCO | 0.009% | 24.3% | 120 |
| PBYI@2012-10-19 | PBYI | 0.007% | 20.8% | 87 |
| BLUE@2013-06-19 | BLUE | 0.007% | 20.3% | 82 |
| UEIC@2004-01-02 | UEIC | 0.007% | 20.2% | 116 |
| ALEC@2019-02-07 | ALEC | -0.007% | -20.1% | 14 |
| EXAS@2004-01-02 | EXAS | 0.007% | 18.6% | 120 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00087 | 96.0% | -0.0837% | -23.8% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00099 | 57.0% | 0.0566% | 16.1% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | 0.00098 | 56.9% | 0.0558% | 15.9% |  |
| 2021-07-02 | ALEC@2019-02-07 | ALEC | -0.00094 | 57.1% | -0.0536% | -15.3% |  |
| 2015-11-06 | LXU@2004-01-02 | LXU | -0.00116 | -44.0% | 0.0512% | 14.6% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.00105 | -48.0% | 0.0503% | 14.3% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00059 | -69.4% | -0.0411% | -11.7% |  |
| 2018-04-06 | NLNK@2011-11-11 | NLNK | -0.00095 | -42.6% | 0.0404% | 11.5% |  |
| 2018-05-04 | UEIC@2004-01-02 | UEIC | -0.00109 | -36.1% | 0.0394% | 11.2% |  |
| 2019-12-06 | GCO@2004-01-02 | GCO | 0.00121 | 32.3% | 0.0392% | 11.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | -0.37 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **55,246**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
