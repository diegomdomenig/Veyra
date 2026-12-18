# r2_in25_sell_abnormal_breadth

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); score -(NS - b) / sqrt(b + 1), carried; W = 63 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.11** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.48 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.05 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 12% / -8% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.25 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 30% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.72 |
| Sharpe, net, traded one session later | 0.68 |
| Sharpe, net of the cost model ($100M) | 0.39 |
| annual return, net of 5 bps | 1.13% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.83% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 1.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.39 | 0.58 |
| residual Sharpe after momentum and reversal | 1.48 | 1.47 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 1.00 |
| rank IC x 100 | 0.03 | 0.07 |
| IC t-stat | 0.25 | 0.45 |
| P&L t-stat, gross, unsmoothed | 0.58 | 0.86 |
| Sharpe, gross, best-net half-life | 1.11 | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.72 | 0.76 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.11 | **1.48** | -0.16 | -0.03 | 0.28 |
| unsmoothed (h0) | 0.39 | 0.63 | -0.15 | 0.00 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | -0.04 | -0.33 | -0.06 | -0.03 | -0.01 | -0.51 | 0.01 | -0.03 | -0.02 | 0.12 | 0.21 | 0.29 | 0.19 | -0.24 | 0.45 | 0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.39 | -0.58% | 0.87% | 6.9% |
| 2 | -0.29 | 0.33 | -0.41% | 0.63% | 5.0% |
| 5 | -0.20 | 0.36 | -0.28% | 0.54% | 4.3% |
| 10 | 0.00 | 0.51 | 0.00% | 0.49% | 3.9% |
| 20 | 0.28 | 0.73 | 0.42% | 0.44% | 3.5% |
| 40 | 0.55 | 0.96 | 0.86% | 0.39% | 3.1% |
| 60 | 0.72 | 1.11 | 1.13% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.01 | 0.05 | 0.02 | -0.01 | 0.01 | 0.02 | 0.02 | 0.04 | 0.04 | 0.04 | 0.02 | 0.02 | 0.02 | 0.03 | 0.03 | 0.01 | -0.03 | -0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.15 | 2.02 | 1.57 | 1.14 | 0.36 | 2.02 | 1.57 |
| 2023 | -0.09 | 0.36 | 0.01 | -0.43 | -1.28 | 0.36 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.11

- Top 1% of name-days: 70% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 1.60% against 1.75%).
- Against the market: long side 0.91% a year (Sharpe 0.85), short side 0.83% (Sharpe 0.81; positive = its names lagged the market); long share 52%. Raw: long 1.84%, short -0.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.01% | 1.11 | 0.32 |
| mid | 20% | 0.35% | 0.41 | 0.31 |
| high | 22% | 0.39% | 0.47 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | -0.223% | -12.7% | 289 |
| UPST@2020-12-16 | UPST | -0.157% | -8.9% | 197 |
| QTRX@2017-12-07 | QTRX | 0.149% | 8.5% | 501 |
| OM@2020-09-15 | OM | 0.124% | 7.1% | 147 |
| EBS@2006-11-15 | EBS | -0.124% | -7.1% | 419 |
| HSAC@2019-06-21 | IMVT | -0.113% | -6.5% | 249 |
| CENX@2004-01-02 | CENX | 0.112% | 6.4% | 480 |
| BYND@2019-05-02 | BYND | -0.109% | -6.2% | 501 |
| EGHT@2004-01-02 | EGHT | 0.107% | 6.1% | 145 |
| WING@2015-06-12 | WING | 0.100% | 5.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00182 | 97.0% | -0.1771% | -5.1% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00137 | -83.1% | 0.1135% | 3.3% | yes |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | 0.00173 | 65.6% | 0.1133% | 3.3% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00088 | 118.4% | -0.1044% | -3.0% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | 0.00118 | 81.8% | 0.0966% | 2.8% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00036 | 268.1% | 0.0962% | 2.8% |  |
| 2023-10-13 | OM@2020-09-15 | OM | -0.00192 | -49.9% | 0.0956% | 2.7% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00154 | -57.7% | -0.0889% | -2.5% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00125 | 67.7% | 0.0847% | 2.4% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | 0.00140 | -59.6% | -0.0835% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: 11% of the gross P&L (10% of the absolute contributions); top 10 names: -45%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.45% against 0.54%).
- Against the market: long side 0.18% a year (Sharpe 0.17), short side 0.37% (Sharpe 0.37; positive = its names lagged the market); long share 33%. Raw: long 1.10%, short -0.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 0.45% | 0.59 | 0.31 |
| mid | 38% | 0.21% | 0.29 | 0.32 |
| high | -22% | -0.12% | -0.16 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | -0.125% | -23.1% | 289 |
| UPST@2020-12-16 | UPST | -0.099% | -18.2% | 197 |
| QTRX@2017-12-07 | QTRX | 0.099% | 18.2% | 501 |
| SMG@2004-01-02 | SMG | -0.096% | -17.6% | 501 |
| BLUE@2013-06-19 | BLUE | -0.093% | -17.0% | 209 |
| EBS@2006-11-15 | EBS | -0.092% | -17.0% | 419 |
| SIVB@2004-01-02 |  | -0.091% | -16.7% | 314 |
| W@2014-10-02 | W | 0.086% | 15.9% | 501 |
| TWST@2018-10-31 | TWST | 0.086% | 15.8% | 501 |
| OM@2020-09-15 | OM | 0.081% | 14.9% | 147 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00110 | 97.0% | -0.1068% | -9.9% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00039 | 268.1% | 0.1043% | 9.7% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00112 | -83.1% | 0.0934% | 8.6% | yes |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00091 | 92.9% | 0.0848% | 7.8% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | 0.00112 | 65.6% | 0.0733% | 6.8% |  |
| 2023-03-16 | LPSN@2004-01-02 | LPSN | 0.00122 | -57.7% | -0.0706% | -6.5% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00088 | 79.2% | 0.0700% | 6.5% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00093 | -74.6% | 0.0697% | 6.4% |  |
| 2022-08-03 | PING@2019-09-19 | PING | 0.00114 | 60.7% | 0.0692% | 6.4% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | 0.00112 | -59.6% | -0.0668% | -6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.03 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **4,068**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
