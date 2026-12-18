# r2_ps56_rev_gate_ac_lag__lag1

Doubt test: the lag-1 gate on the close panel, z(t-1) * clip(rho_1)/0.3.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.38** |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.51 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.44 / -0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 96% / 16% / 22% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.76 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.16 |
| Sharpe, net, traded one session later | -1.07 |
| Sharpe, net of the cost model ($100M) | -3.90 |
| annual return, net of 5 bps | -1.96% |
| daily turnover | 18.7% |
| cost-model cost a year | 7.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.14 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.26 | -0.26 |
| residual Sharpe after momentum and reversal | 0.51 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.18 |
| rank IC x 100 | -0.04 | -0.05 |
| IC t-stat | -0.76 | -0.82 |
| P&L t-stat, gross, unsmoothed | -0.81 | -0.93 |
| Sharpe, gross, best-net half-life | 0.38 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.16 | -1.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.38 | **0.51** | 0.01 | -0.07 | 0.03 |
| unsmoothed (h0) | -0.26 | -0.05 | -0.00 | -0.09 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.12 | -0.03 | 0.05 | -0.00 | -0.11 | -0.00 | 0.15 | -0.02 | 0.05 | -0.02 | -0.06 | -0.05 | -0.09 | 0.01 | 0.06 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.84 | -0.26 | -16.46% | 15.87% | 126.0% |
| 2 | -8.23 | -0.66 | -11.59% | 10.41% | 82.7% |
| 5 | -5.90 | -0.59 | -8.26% | 7.18% | 57.0% |
| 10 | -4.14 | -0.28 | -5.88% | 5.24% | 41.6% |
| 20 | -2.64 | 0.08 | -3.92% | 3.78% | 30.0% |
| 40 | -1.57 | 0.32 | -2.52% | 2.78% | 22.0% |
| 60 | -1.16 | 0.38 | -1.96% | 2.36% | 18.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.06 | -0.02 | -0.09 | -0.12 | 0.04 | -0.04 | 0.05 | -0.07 | -0.00 | -0.09 | 0.04 | 0.02 | 0.02 | -0.02 | -0.01 | 0.04 | 0.00 | -0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 0.63 | -0.63 | 2.96 | -16.09 | 0.63 | -0.63 |
| 2013 | -0.11 | 0.84 | -1.55 | -0.52 | -22.71 | 0.84 | -1.55 |
| 2014 | 0.13 | 1.22 | 0.03 | 0.67 | -16.96 | 1.22 | 0.03 |
| 2015 | 0.17 | 0.66 | -1.11 | 0.55 | -16.61 | 0.66 | -1.11 |
| 2016 | -0.60 | 0.54 | -1.44 | -2.40 | -16.92 | 0.54 | -1.44 |
| 2017 | 0.05 | 0.89 | -1.24 | 0.05 | -19.76 | 0.89 | -1.24 |
| 2018 | 0.02 | 0.62 | -1.50 | 0.47 | -16.97 | 0.62 | -1.50 |
| 2019 | -0.14 | -0.74 | -2.72 | -1.06 | -16.51 | -0.74 | -2.72 |
| 2020 | -0.35 | 0.46 | -0.56 | -1.23 | -6.93 | 0.46 | -0.56 |
| 2021 | 0.04 | -1.25 | -2.77 | 0.15 | -12.71 | -1.25 | -2.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.38

- Top 1% of name-days: 96% of the gross P&L (16% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.63% against 0.65%).
- Against the market: long side 0.55% a year (Sharpe 0.47), short side 0.10% (Sharpe 0.09; positive = its names lagged the market); long share 84%. Raw: long 8.40%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.32% | 0.35 | 0.34 |
| mid | 25% | 0.16% | 0.14 | 0.34 |
| high | 26% | 0.17% | 0.22 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.204% | 31.5% | 2014 |
| AVII@2004-01-02 | SRPT | -0.157% | -24.2% | 2328 |
| AMC@2013-12-18 | AMC | 0.062% | 9.5% | 1491 |
| SM@2004-01-02 | SM | 0.058% | 9.0% | 2307 |
| CPE@2004-01-02 | CPE | -0.057% | -8.8% | 1426 |
| INHX@2004-06-04 |  | -0.040% | -6.2% | 40 |
| CVNA@2017-04-28 | CVNA | 0.038% | 5.8% | 903 |
| SI@2019-11-07 | SI | 0.037% | 5.8% | 232 |
| AMRS@2010-09-28 | AMRS | 0.036% | 5.6% | 296 |
| EHTH@2006-10-13 | EHTH | -0.036% | -5.6% | 1824 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00648 | 281.1% | 1.8212% | 28.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00799 | 199.7% | -1.5968% | -24.7% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01565 | -41.2% | 0.6447% | 10.0% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00620 | 61.6% | 0.3819% | 5.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00409 | 85.8% | -0.3507% | -5.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00246 | 140.1% | -0.3449% | -5.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00159 | 171.6% | 0.2730% | 4.2% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.00828 | -30.0% | -0.2483% | -3.8% |  |
| 2018-08-02 | STAA@2004-01-02 | STAA | -0.01138 | 21.5% | -0.2444% | -3.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00284 | -81.2% | 0.2304% | 3.6% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.26

- Top 1% of name-days: 77% of the gross P&L (11% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe -0.34 (return a year -0.40% against -0.34%).
- Against the market: long side -0.25% a year (Sharpe -0.35), short side -0.09% (Sharpe -0.12; positive = its names lagged the market); long share 73%. Raw: long 7.63%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | -0.25% | -0.34 | 0.34 |
| mid | -54% | 0.18% | 0.26 | 0.33 |
| high | 79% | -0.27% | -0.44 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ISIS@2004-01-02 | IONS | -0.040% | 11.9% | 2515 |
| UIS@2004-01-02 | UIS | 0.031% | -9.3% | 2517 |
| WATT@2014-03-28 | WATT | -0.027% | 8.1% | 669 |
| VRX@2004-01-02 | BHC | -0.027% | 8.0% | 2517 |
| MOV@2004-01-02 | MOV | -0.025% | 7.5% | 2517 |
| THC@2004-01-02 | THC | -0.025% | 7.4% | 2472 |
| ATRO@2004-01-02 | ATRO | -0.025% | 7.3% | 1890 |
| OSTK@2004-01-02 | OSTK | -0.024% | 7.2% | 2180 |
| VVI@2004-01-02 | VVI | 0.023% | -6.7% | 2517 |
| CMTL@2004-01-02 | CMTL | 0.023% | -6.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00095 | 281.1% | 0.2659% | -7.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 230.9% | 0.1937% | -5.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00098 | 168.1% | -0.1653% | 4.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00091 | 172.2% | 0.1573% | -4.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00090 | 171.6% | 0.1545% | -4.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00100 | 134.8% | 0.1347% | -4.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 130.4% | 0.1281% | -3.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00127 | -87.3% | 0.1111% | -3.3% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00077 | 145.0% | 0.1109% | -3.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00098 | 110.5% | -0.1087% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.05 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **65,893**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
