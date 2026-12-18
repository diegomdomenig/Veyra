# r2_in5_buy_breadth__ge3

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; 1 where NB >= 3, else 0; W = 30 sessions (variant b).

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.03 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.06 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -27907% / 39% / -3511% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.41 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.02 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -1.73 |
| annual return, net of 5 bps | -1.24% |
| daily turnover | 6.3% |
| cost-model cost a year | 4.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.19% / -0.11% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | 0.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.01 | 0.15 |
| residual Sharpe after momentum and reversal | 0.03 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | 0.16 |
| rank IC x 100 | 0.12 | -0.14 |
| IC t-stat | 0.41 | -0.69 |
| P&L t-stat, gross, unsmoothed | -0.02 | 0.47 |
| Sharpe, gross, best-net half-life | -0.11 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.21 |
| best-net half-life | 5 | 0 |
| style R² | 0.18 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.01 | **0.03** | -0.15 | 0.06 | 0.09 |
| unsmoothed (h0) | -0.01 | 0.03 | -0.15 | 0.06 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.13 | -0.13 | -0.01 | 0.02 | 0.01 | -0.32 | -0.13 | -0.20 | -0.03 | 0.21 | 0.23 | 0.24 | 0.23 | -0.12 | 0.18 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | -0.01 | -1.25% | 1.11% | 8.8% |
| 2 | -0.61 | -0.19 | -1.48% | 0.88% | 7.0% |
| 5 | -0.48 | -0.11 | -1.24% | 0.79% | 6.3% |
| 10 | -0.55 | -0.25 | -1.62% | 0.69% | 5.5% |
| 20 | -0.49 | -0.25 | -1.46% | 0.48% | 3.8% |
| 40 | -0.64 | -0.41 | -1.75% | 0.37% | 3.0% |
| 60 | -0.69 | -0.46 | -1.83% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.19 | 0.26 | 0.09 | 0.22 | 0.47 | 0.38 | 0.46 | 0.60 | 0.60 | 0.59 | 0.64 | 0.65 | 0.72 | 0.81 | 0.78 | 0.64 | 0.65 | 0.88 | 0.80 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 0.43 | -0.14 | 0.43 | -0.14 | 0.03 | -0.41 |
| 2013 | 0.17 | -0.53 | -1.10 | -0.53 | -1.10 | 0.53 | 0.10 |
| 2014 | -0.35 | -0.83 | -1.26 | -0.83 | -1.26 | -0.61 | -0.92 |
| 2015 | 0.36 | -1.11 | -1.62 | -1.11 | -1.62 | -1.39 | -1.72 |
| 2016 | -1.39 | 0.83 | 0.22 | 0.83 | 0.22 | 0.29 | -0.08 |
| 2017 | 0.48 | 0.97 | 0.33 | 0.97 | 0.33 | 0.71 | 0.27 |
| 2018 | -0.21 | -0.63 | -1.26 | -0.63 | -1.26 | -0.54 | -0.96 |
| 2019 | 0.97 | 0.71 | 0.01 | 0.71 | 0.01 | 1.05 | 0.58 |
| 2020 | 0.82 | 0.24 | -0.23 | 0.24 | -0.23 | -0.47 | -0.78 |
| 2021 | -0.37 | 0.00 | -0.48 | 0.00 | -0.48 | 0.33 | -0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.01

- Top 1% of name-days: -27907% of the gross P&L (39% of the absolute contributions); top 10 names: -3511%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.12% against -0.01%).
- Against the market: long side 0.58% a year (Sharpe 0.18), short side -0.61% (Sharpe -0.33; positive = its names lagged the market); long share -1676%. Raw: long 5.30%, short -5.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3194% | 0.42% | 0.28 | 0.19 |
| mid | 769% | -0.10% | -0.06 | 0.17 |
| high | 2525% | -0.33% | -0.29 | 0.15 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.165% | -1254.2% | 1214 |
| CRC@2014-12-01 | CRC | 0.111% | -845.5% | 559 |
| RRGB@2004-01-02 | RRGB | 0.110% | -838.9% | 1296 |
| CRK@2004-01-02 | CRK | -0.093% | 704.1% | 360 |
| MAXR@2017-10-10 | MAXR | 0.090% | -680.1% | 390 |
| SPN@2004-01-02 | SPN | -0.089% | 674.0% | 901 |
| CWEI@2004-01-02 | CWEI | 0.087% | -660.8% | 642 |
| CLF@2004-01-02 | CLF | -0.084% | 635.5% | 1085 |
| ENPH@2012-03-30 | ENPH | 0.082% | -625.9% | 534 |
| ATNX@2017-06-14 | ATNX | 0.082% | -619.2% | 227 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.01176 | 67.6% | 0.7951% | -604.5% |  |
| 2019-11-19 | ATNX@2017-06-14 | ATNX | 0.01876 | 35.7% | 0.6689% | -508.5% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.01274 | 47.3% | 0.6024% | -457.9% |  |
| 2016-12-27 | ELGX@2004-01-02 | ELGX | 0.01994 | -26.7% | -0.5323% | 404.7% |  |
| 2020-05-08 | SIG@2004-11-16 | SIG | 0.01882 | 26.9% | 0.5059% | -384.6% |  |
| 2012-09-21 | HTI@2004-11-01 | HALO | 0.01901 | 24.0% | 0.4566% | -347.1% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00711 | -64.1% | -0.4560% | 346.7% |  |
| 2019-07-22 | CADE@2017-04-13 | CADE | 0.02258 | -19.1% | -0.4319% | 328.3% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00701 | -61.3% | -0.4295% | 326.5% |  |
| 2014-11-28 | EXXI@2007-08-01 | EXXI | 0.01164 | -36.7% | -0.4267% | 324.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.01 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **31,474**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
