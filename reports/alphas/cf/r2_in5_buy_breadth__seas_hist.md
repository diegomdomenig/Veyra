# r2_in5_buy_breadth__seas_hist

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; -SEAS(NB) where NB = 0, else 0: the habitual buyers who are silent now (windows ending 252, 504, 756 sessions before); W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.16** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.30 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.27 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -895% / 13% / -177% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 1.43 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | 0.0080 / 2.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.09 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / -0.27% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | -0.17 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | -0.08 | -0.34 |
| residual Sharpe after momentum and reversal | 0.30 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | -0.05 |
| rank IC x 100 | 0.33 | 0.28 |
| IC t-stat | 1.43 | 1.12 |
| P&L t-stat, gross, unsmoothed | -0.09 | -0.41 |
| Sharpe, gross, best-net half-life | 0.13 | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.60 |
| best-net half-life | 20 | 20 |
| style R² | 0.50 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.16 | **0.30** | -0.14 | -0.02 | 0.18 |
| unsmoothed (h0) | -0.08 | 0.01 | -0.11 | -0.03 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.24 | 0.08 | 0.31 | 0.05 | 0.15 | -0.45 | 0.00 | 0.00 | -0.28 | -0.26 | -0.42 | -0.31 | -0.45 | 0.07 | 0.50 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | -0.08 | -1.73% | 1.35% | 10.7% |
| 2 | -0.72 | 0.05 | -1.14% | 0.97% | 7.7% |
| 5 | -0.51 | 0.15 | -0.80% | 0.79% | 6.3% |
| 10 | -0.39 | 0.16 | -0.63% | 0.65% | 5.2% |
| 20 | -0.34 | 0.13 | -0.56% | 0.53% | 4.2% |
| 40 | -0.41 | -0.01 | -0.70% | 0.43% | 3.4% |
| 60 | -0.40 | -0.03 | -0.70% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.36 | 0.44 | 0.32 | 0.19 | 0.11 | 0.13 | 0.15 | 0.14 | 0.06 | 0.07 | 0.04 | 0.12 | 0.03 | 0.04 | 0.01 | 0.06 | 0.01 | -0.00 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.69 | -0.41 | -0.93 | -0.83 | -1.80 | -0.19 | -0.62 |
| 2023 | -0.03 | 0.86 | 0.26 | 0.73 | -0.28 | 0.53 | 0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.16

- Top 1% of name-days: -895% of the gross P&L (13% of the absolute contributions); top 10 names: -177%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.42% against 0.27%).
- Against the market: long side 0.60% a year (Sharpe 0.84), short side -0.33% (Sharpe -0.19; positive = its names lagged the market); long share 220%. Raw: long 1.50%, short -1.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 259% | 0.69% | 0.80 | 0.35 |
| mid | 36% | 0.10% | 0.10 | 0.33 |
| high | -194% | -0.52% | -0.58 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | 0.209% | 78.2% | 314 |
| HMST@2012-02-10 | HMST | 0.195% | 72.9% | 461 |
| RETA@2016-05-26 |  | -0.183% | -68.7% | 439 |
| AXSM@2015-11-19 | AXSM | -0.177% | -66.3% | 501 |
| CVNA@2017-04-28 | CVNA | -0.165% | -61.9% | 481 |
| MAXR@2017-10-10 |  | -0.147% | -55.2% | 355 |
| RCM@2017-03-15 | RCM | 0.107% | 40.1% | 501 |
| NFE@2019-01-31 | NFE | -0.104% | -39.0% | 501 |
| HIBB@2004-01-02 | HIBB | -0.103% | -38.7% | 501 |
| BBIO@2019-06-27 | BBIO | -0.102% | -38.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00186 | 198.9% | -0.3693% | -69.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00215 | 124.8% | -0.2685% | -50.6% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00187 | 97.0% | -0.1814% | -34.2% |  |
| 2023-03-06 | BBIO@2019-06-27 | BBIO | -0.00305 | 52.0% | -0.1585% | -29.9% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00178 | -74.6% | 0.1326% | 25.0% |  |
| 2023-08-07 | SAGE@2014-07-18 | SAGE | -0.00225 | -53.6% | 0.1205% | 22.7% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00163 | -70.5% | 0.1147% | 21.6% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00041 | 268.1% | 0.1101% | 20.7% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | -0.00155 | 68.5% | -0.1060% | -20.0% |  |
| 2023-03-02 | SI@2019-11-07 | SI | -0.00175 | -57.7% | 0.1009% | 19.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: 4767% of the gross P&L (15% of the absolute contributions); top 10 names: 104%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.07% against -0.13%).
- Against the market: long side 0.85% a year (Sharpe 0.83), short side -0.98% (Sharpe -0.48; positive = its names lagged the market); long share -610%. Raw: long 1.75%, short -1.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -306% | 0.39% | 0.40 | 0.35 |
| mid | -206% | 0.26% | 0.27 | 0.33 |
| high | 612% | -0.78% | -0.82 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | -0.246% | 193.3% | 481 |
| AXSM@2015-11-19 | AXSM | -0.233% | 183.1% | 501 |
| VTYX@2021-10-21 | VTYX | 0.178% | -139.9% | 230 |
| RYTM@2017-10-05 | RYTM | 0.159% | -124.6% | 437 |
| SI@2019-11-07 | SI | 0.132% | -103.6% | 314 |
| BBIO@2019-06-27 | BBIO | -0.130% | 102.2% | 501 |
| HMST@2012-02-10 | HMST | 0.123% | -96.7% | 461 |
| AAOI@2013-09-26 | AAOI | -0.113% | 89.0% | 82 |
| PTON@2019-09-26 | PTON | -0.112% | 88.2% | 480 |
| CUTR@2004-03-31 | CUTR | 0.111% | -86.9% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00364 | -80.6% | 0.2939% | -116.0% | yes |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00177 | 124.8% | -0.2209% | 87.2% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00244 | 81.7% | -0.1993% | 78.7% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00163 | 118.4% | -0.1923% | 75.9% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00194 | 97.0% | -0.1887% | 74.5% |  |
| 2022-08-03 | TUP@2004-01-02 | TUP | -0.00417 | 32.4% | -0.1348% | 53.2% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | -0.00177 | 68.5% | -0.1211% | 47.8% |  |
| 2023-11-06 | HLXA@2020-10-20 | MLTX | -0.00410 | -29.1% | 0.1192% | -47.1% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00143 | -83.1% | 0.1187% | -46.9% | yes |
| 2023-05-04 | FCBP@2004-01-02 | PACW | -0.00233 | -50.6% | 0.1182% | -46.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.57 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **2,276**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
