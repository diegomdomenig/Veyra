# r2_ma25_release_day_return_seasonality__beta_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control (dx_aday_beta_gate shape): 252-session market beta through t-1 on the main's eves.

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.13** |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.09 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.10 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 716% / 17% / 172% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.05 |
| IC t-stat (Newey-West, 10 lags) | 1.25 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.20% / -0.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: -0.07.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.13 | 0.46 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.21 | 0.46 |
| residual Sharpe after momentum and reversal | -0.09 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | -0.10 | 0.47 |
| rank IC x 100 | 0.46 | 1.09 |
| IC t-stat | 1.25 | 1.20 |
| P&L t-stat, gross, unsmoothed | -0.63 | 1.50 |
| Sharpe, gross, best-net half-life | -0.13 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | 0.24 |
| best-net half-life | 60 | 10 |
| style R² | 0.19 | 0.92 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.13 | **-0.09** | -0.00 | -0.03 | 0.00 |
| unsmoothed (h0) | -0.21 | -0.22 | 0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.10 | -0.18 | -0.05 | 0.01 | -0.21 | 0.01 | 0.07 | -0.03 | 0.05 | -0.01 | 0.08 | 0.29 | 0.12 | -0.05 | 0.19 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.91 | -0.21 | -3.16% | 2.98% | 23.6% |
| 2 | -1.77 | -0.32 | -2.84% | 2.20% | 17.4% |
| 5 | -0.93 | -0.28 | -1.81% | 1.05% | 8.3% |
| 10 | -0.57 | -0.28 | -1.11% | 0.32% | 2.5% |
| 20 | -0.52 | -0.24 | -1.01% | 0.30% | 2.4% |
| 40 | -0.42 | -0.14 | -0.81% | 0.29% | 2.3% |
| 60 | -0.41 | -0.13 | -0.78% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | -0.17 | -0.36 | -0.49 | -0.97 | 0.08 | -0.30 | 0.07 | -0.32 | 0.35 | -0.73 | -0.22 | 0.38 | -0.02 | -0.35 | -0.36 | -0.42 | 0.53 | 0.03 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.61 | -0.05 | -0.46 | -0.95 | -5.38 | -0.05 | -0.46 |
| 2013 | 1.07 | -0.47 | -0.86 | -0.71 | -5.36 | -0.47 | -0.86 |
| 2014 | 1.40 | -2.80 | -3.12 | -0.93 | -4.52 | -2.80 | -3.12 |
| 2015 | 0.83 | -0.74 | -1.05 | -0.01 | -3.14 | -0.74 | -1.05 |
| 2016 | 1.02 | 0.68 | 0.46 | -1.33 | -4.71 | 0.68 | 0.46 |
| 2017 | 0.74 | 0.16 | -0.09 | 0.73 | -2.90 | 0.16 | -0.09 |
| 2018 | -0.85 | 0.51 | 0.19 | -0.06 | -5.45 | 0.51 | 0.19 |
| 2019 | 0.70 | -0.43 | -0.72 | -1.59 | -5.73 | -0.43 | -0.72 |
| 2020 | 0.40 | 0.36 | 0.11 | 0.68 | -2.24 | 0.36 | 0.11 |
| 2021 | -1.15 | 0.43 | 0.16 | 0.52 | -2.62 | 0.43 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.13

- Top 1% of name-days: 716% of the gross P&L (17% of the absolute contributions); top 10 names: 172%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.18% against -0.24%).
- Against the market: long side -0.20% a year (Sharpe -0.16), short side -0.04% (Sharpe -0.02; positive = its names lagged the market); long share 84%. Raw: long 7.66%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -50% | 0.12% | 0.11 | 0.34 |
| mid | -23% | 0.06% | 0.05 | 0.34 |
| high | 173% | -0.42% | -0.47 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | 0.101% | -41.4% | 1380 |
| ARWR@2004-09-03 | ARWR | -0.096% | 39.3% | 1423 |
| NTLA@2016-05-06 | NTLA | -0.086% | 35.2% | 1047 |
| CPE@2004-01-02 | CPE | -0.082% | 33.7% | 1422 |
| RCPT@2013-05-09 |  | -0.069% | 28.2% | 337 |
| PTCT@2013-06-20 | PTCT | -0.068% | 27.8% | 1825 |
| CSIQ@2006-11-09 | CSIQ | -0.061% | 24.9% | 2140 |
| HEES@2006-01-31 | HEES | -0.060% | 24.7% | 2404 |
| MRNA@2018-12-07 | MRNA | 0.052% | -21.4% | 522 |
| CD@2004-01-02 | CAR | -0.052% | 21.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00145 | 295.4% | -0.4271% | 17.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00460 | 68.6% | 0.3157% | -12.9% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00389 | 74.3% | 0.2889% | -11.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00299 | -92.8% | 0.2774% | -11.4% | yes |
| 2019-11-01 | CRC@2014-12-01 | CRC | -0.00530 | 50.1% | -0.2653% | 10.9% |  |
| 2020-03-27 | CRC@2014-12-01 | CRC | -0.00531 | -46.6% | 0.2470% | -10.1% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.00420 | -57.8% | -0.2429% | 9.9% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00315 | 72.7% | -0.2286% | 9.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00112 | 193.5% | -0.2165% | 8.9% |  |
| 2015-01-13 | ECOM@2013-05-23 | ECOM | -0.00403 | -53.5% | 0.2155% | -8.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.21

- Top 1% of name-days: 496% of the gross P&L (17% of the absolute contributions); top 10 names: 117%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -0.14% against -0.15%).
- Against the market: long side 0.23% a year (Sharpe 0.51), short side -0.38% (Sharpe -0.51; positive = its names lagged the market); long share -150%. Raw: long 2.31%, short -2.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -29% | 0.04% | 0.11 | 0.04 |
| mid | 128% | -0.19% | -0.48 | 0.04 |
| high | 1% | -0.00% | -0.00 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | -0.030% | 20.0% | 234 |
| OCGN@2019-09-30 | OCGN | 0.030% | -19.9% | 27 |
| CENX@2004-01-02 | CENX | -0.027% | 17.8% | 242 |
| CWEI@2004-01-02 | CWEI | -0.023% | 15.1% | 165 |
| ARWR@2004-09-03 | ARWR | -0.022% | 14.7% | 177 |
| PBF@2012-12-13 | PBF | -0.022% | 14.5% | 241 |
| PETD@2004-01-02 | PDCE | -0.021% | 14.1% | 310 |
| CRC@2014-12-01 | CRC | -0.021% | 14.1% | 115 |
| GDP@2004-01-02 | GDP | -0.020% | 13.5% | 93 |
| PDC@2004-01-05 | PES | -0.020% | 12.9% | 100 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-11-01 | CRC@2014-12-01 | CRC | -0.00346 | 50.1% | -0.1733% | 11.5% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00202 | 78.6% | -0.1586% | 10.5% |  |
| 2017-05-05 | CRC@2014-12-01 | CRC | -0.00665 | 22.6% | -0.1505% | 10.0% |  |
| 2017-07-26 | LXU@2004-01-02 | LXU | -0.00487 | -28.0% | 0.1366% | -9.0% |  |
| 2014-11-07 | ECOM@2013-05-23 | ECOM | -0.00262 | 46.3% | -0.1214% | 8.0% |  |
| 2017-06-14 | RAME@2006-05-09 | HK | -0.00728 | -15.6% | 0.1136% | -7.5% |  |
| 2021-06-10 | OCGN@2019-09-30 | OCGN | -0.00394 | -28.1% | 0.1109% | -7.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00129 | -84.5% | 0.1090% | -7.2% | yes |
| 2020-09-16 | GEB@2004-01-02 | INO | 0.00294 | 35.9% | 0.1056% | -7.0% |  |
| 2021-05-07 | CPS@2013-10-17 | CPS | -0.00450 | 21.9% | -0.0986% | 6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.67 | 0.63 |

## Trials

Trials in this window, every evaluation counted: **52,404**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
