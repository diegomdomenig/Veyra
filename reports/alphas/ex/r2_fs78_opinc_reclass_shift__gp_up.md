# r2_fs78_opinc_reclass_shift__gp_up

Gross-profit version, upward leg only (-ro): cost of revenue moved out.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.06 / -0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.06 / -0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4242% / 46% / 1450% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 1.82 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 2.3% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / -0.47% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | 0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.31 | -0.26 |
| residual Sharpe after momentum and reversal | -0.06 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | 0.02 |
| rank IC x 100 | 0.39 | 0.62 |
| IC t-stat | 1.82 | 2.69 |
| P&L t-stat, gross, unsmoothed | -0.95 | -0.81 |
| Sharpe, gross, best-net half-life | -0.03 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.03 | **-0.06** | 0.02 | 0.02 | 0.00 |
| unsmoothed (h0) | -0.31 | -0.31 | -0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | -0.01 | -0.03 | -0.01 | -0.02 | 0.02 | -0.02 | 0.03 | 0.03 | 0.02 | -0.04 | -0.05 | -0.05 | 0.02 | 0.01 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | -0.31 | -1.50% | 0.38% | 3.0% |
| 2 | -0.41 | -0.26 | -1.29% | 0.32% | 2.5% |
| 5 | -0.44 | -0.30 | -1.44% | 0.32% | 2.5% |
| 10 | -0.50 | -0.36 | -1.67% | 0.32% | 2.5% |
| 20 | -0.42 | -0.28 | -1.44% | 0.31% | 2.4% |
| 40 | -0.43 | -0.29 | -1.47% | 0.29% | 2.3% |
| 60 | -0.18 | -0.03 | -0.60% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.46 | 0.41 | 0.40 | 0.45 | 0.48 | 0.44 | 0.42 | 0.41 | 0.41 | 0.32 | 0.34 | 0.36 | 0.34 | 0.33 | 0.34 | 0.33 | 0.30 | 0.36 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.89 | -0.41 | -0.53 | -1.00 | -1.14 | -0.41 | -0.53 |
| 2013 | 0.73 | 0.01 | -0.17 | -1.54 | -1.81 | 0.01 | -0.17 |
| 2014 | 0.39 | 1.50 | 1.29 | 0.77 | 0.53 | 1.50 | 1.29 |
| 2015 | 1.18 | 0.70 | 0.51 | -0.21 | -0.45 | 0.70 | 0.51 |
| 2016 | 0.14 | -1.65 | -1.79 | -0.72 | -0.89 | -1.65 | -1.79 |
| 2017 | 0.75 | 1.18 | 1.03 | 0.95 | 0.79 | 1.18 | 1.03 |
| 2018 | 0.31 | -1.56 | -1.72 | -1.39 | -1.58 | -1.56 | -1.72 |
| 2019 | -0.36 | 2.79 | 2.67 | -0.09 | -0.19 | 2.79 | 2.67 |
| 2020 | 2.11 | 0.15 | 0.09 | 1.24 | 1.14 | 0.15 | 0.09 |
| 2021 | -1.16 | -1.70 | -1.83 | -0.84 | -0.98 | -1.70 | -1.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.03

- Top 1% of name-days: 4242% of the gross P&L (46% of the absolute contributions); top 10 names: 1450%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.18% against -0.11%).
- Against the market: long side 0.39% a year (Sharpe 0.28), short side -0.47% (Sharpe -0.13; positive = its names lagged the market); long share -467%. Raw: long 6.26%, short -6.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -874% | 0.99% | 0.37 | 0.33 |
| mid | 618% | -0.70% | -0.32 | 0.27 |
| high | 355% | -0.40% | -0.29 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | -0.627% | 551.5% | 2045 |
| UNT@2004-01-02 | UNT | 0.603% | -529.9% | 1746 |
| IFSIA@2004-01-02 | TILE | -0.369% | 324.4% | 2045 |
| TMSTw@2014-06-19 | TMST | 0.360% | -316.3% | 1015 |
| AMHC@2004-01-02 | TVTY | -0.297% | 261.2% | 2045 |
| AIR@2004-01-02 | AIR | -0.274% | 241.3% | 341 |
| JBTw@2008-07-18 | JBT | -0.273% | 239.8% | 1208 |
| BW@2004-01-02 | MTRN | -0.268% | 236.0% | 2045 |
| RP@2010-08-12 |  | -0.255% | 224.0% | 1876 |
| ININ@2004-01-02 |  | -0.248% | 218.3% | 1089 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.03698 | 65.4% | -2.4186% | 212.9% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.02838 | -72.3% | 2.0519% | -180.7% |  |
| 2018-10-10 | ESL@2004-01-02 | ESL | -0.03929 | 30.0% | -1.1779% | 103.7% |  |
| 2019-08-01 | MODI@2004-01-02 | MOD | -0.03916 | -25.1% | 0.9847% | -86.7% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.04158 | -23.2% | 0.9660% | -85.0% |  |
| 2021-03-10 | UNFI@2004-01-02 | UNFI | -0.04951 | 18.2% | -0.8986% | 79.1% |  |
| 2016-07-29 | ININ@2004-01-02 | ININ | -0.04180 | 21.3% | -0.8888% | 78.3% |  |
| 2019-05-03 | REGI@2012-01-19 | REGI | -0.04257 | -20.6% | 0.8772% | -77.2% |  |
| 2013-04-23 | VECO@2004-01-02 | VECO | -0.05119 | 16.4% | -0.8386% | 73.8% |  |
| 2021-01-14 | UNFI@2004-01-02 | UNFI | -0.05284 | 15.5% | -0.8166% | 71.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.31

- Top 1% of name-days: 406% of the gross P&L (47% of the absolute contributions); top 10 names: 150%.
- Returns clipped at ±30%: gross Sharpe -0.36 (return a year -1.06% against -0.98%).
- Against the market: long side 0.38% a year (Sharpe 0.32), short side -1.32% (Sharpe -0.41; positive = its names lagged the market); long share -40%. Raw: long 3.40%, short -4.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | -0.48% | -0.19 | 0.24 |
| mid | 14% | -0.14% | -0.08 | 0.18 |
| high | 36% | -0.35% | -0.27 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGI@2012-01-19 | REGI | -0.369% | 37.8% | 1398 |
| MOH@2004-01-02 | MOH | -0.271% | 27.7% | 1484 |
| WDC@2004-01-02 | WDC | 0.270% | -27.6% | 1484 |
| CBIZ@2004-01-02 | CBZ | -0.264% | 27.1% | 1484 |
| BW@2015-07-01 | BW | 0.256% | -26.2% | 250 |
| MYL@2004-01-02 | MYL | -0.244% | 25.0% | 1334 |
| RP@2010-08-12 | RP | -0.219% | 22.4% | 1337 |
| CYBX@2004-01-02 | LIVN | -0.214% | 22.0% | 1484 |
| LMT@2004-01-02 | LMT | -0.214% | 21.9% | 1484 |
| VERI@2017-05-12 | VERI | -0.196% | 20.0% | 147 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.04327 | 65.4% | -2.8297% | 29.0% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.03652 | -72.3% | 2.6409% | -27.1% |  |
| 2018-10-10 | ESL@2004-01-02 | ESL | -0.04134 | 30.0% | -1.2395% | 12.7% |  |
| 2021-11-08 | CRON@2018-02-27 | CRON | -0.03706 | 25.7% | -0.9507% | 9.7% |  |
| 2016-02-05 | HUBS@2014-10-09 | HUBS | -0.04468 | -19.9% | 0.8870% | -9.1% |  |
| 2021-07-13 | VIVO@2004-01-02 | VIVO | -0.03731 | -22.9% | 0.8540% | -8.8% |  |
| 2016-02-24 | JBTw@2008-07-18 | JBT | -0.04435 | 18.0% | -0.7998% | 8.2% |  |
| 2018-03-29 | UNT@2004-01-02 | UNT | -0.03786 | 21.1% | -0.7980% | 8.2% |  |
| 2013-11-06 | ININ@2004-01-02 | ININ | -0.04185 | 18.0% | -0.7530% | 7.7% |  |
| 2021-09-28 | UNFI@2004-01-02 | UNFI | -0.03064 | 23.7% | -0.7270% | 7.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.45 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **39,874**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
