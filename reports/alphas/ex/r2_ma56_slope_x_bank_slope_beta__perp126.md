# r2_ma56_slope_x_bank_slope_beta__perp126

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): the state is the sum of the SPY-purged daily slope changes over the last 126 sessions (the part of the slope's move the equity market does not explain).

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.51** |
| Sharpe, gross, unsmoothed | -0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.62 / -0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.55 / -0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 11% / 63% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -1.58 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.87 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.07 |
| Sharpe, net, traded one session later | -0.90 |
| Sharpe, net of the cost model ($100M) | -1.11 |
| annual return, net of 5 bps | -1.79% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / -1.40% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.52.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.51 | -0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.51 | -0.68 |
| residual Sharpe after momentum and reversal | -0.62 | -0.83 |
| Sharpe, gross, returns clipped at ±30% | -0.55 | -0.71 |
| rank IC x 100 | -0.07 | -0.12 |
| IC t-stat | -1.58 | -2.01 |
| P&L t-stat, gross, unsmoothed | -1.70 | -2.22 |
| Sharpe, gross, best-net half-life | -0.59 | -0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.87 | -1.00 |
| best-net half-life | 60 | 5 |
| style R² | 0.08 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.51 | **-0.62** | 0.03 | 0.07 | 0.01 |
| unsmoothed (h0) | -0.51 | -0.62 | 0.03 | 0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.05 | 0.03 | -0.16 | 0.15 | -0.10 | 0.02 | -0.10 | -0.07 | -0.00 | 0.04 | -0.05 | 0.02 | -0.05 | -0.02 | 0.08 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | -0.51 | -2.39% | 1.00% | 7.9% |
| 2 | -1.06 | -0.61 | -2.35% | 0.75% | 5.9% |
| 5 | -0.93 | -0.57 | -2.04% | 0.55% | 4.3% |
| 10 | -1.02 | -0.69 | -2.24% | 0.47% | 3.7% |
| 20 | -0.97 | -0.66 | -2.10% | 0.43% | 3.4% |
| 40 | -1.00 | -0.72 | -2.11% | 0.35% | 2.8% |
| 60 | -0.87 | -0.59 | -1.79% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.08 | -0.09 | -0.09 | -0.10 | -0.11 | -0.09 | -0.08 | -0.08 | -0.09 | -0.09 | -0.10 | -0.07 | -0.08 | -0.07 | -0.07 | -0.04 | -0.05 | -0.06 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | -0.06 | -0.63 | -0.06 | -0.63 | -0.13 | -0.39 |
| 2013 | 0.04 | -0.74 | -1.55 | -0.74 | -1.55 | -0.84 | -1.23 |
| 2014 | -0.08 | 0.18 | -0.79 | 0.18 | -0.79 | 0.79 | 0.42 |
| 2015 | -0.17 | -0.66 | -1.43 | -0.66 | -1.43 | -1.39 | -1.66 |
| 2016 | -0.26 | -1.45 | -1.88 | -1.45 | -1.88 | -2.74 | -3.02 |
| 2017 | 0.09 | 0.82 | 0.23 | 0.82 | 0.23 | -0.51 | -0.91 |
| 2018 | 0.15 | 0.26 | -0.09 | 0.26 | -0.09 | 0.03 | -0.26 |
| 2019 | -0.13 | -0.37 | -0.90 | -0.37 | -0.90 | 0.11 | -0.16 |
| 2020 | -0.17 | -1.53 | -1.90 | -1.53 | -1.90 | -0.91 | -1.12 |
| 2021 | 0.00 | -0.06 | -0.86 | -0.06 | -0.86 | 0.17 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.51

- Top 1% of name-days: 62% of the gross P&L (11% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe -0.55 (return a year -1.19% against -1.14%).
- Against the market: long side 0.04% a year (Sharpe 0.01), short side -1.19% (Sharpe -0.25; positive = its names lagged the market); long share -4%. Raw: long 7.92%, short -9.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | -0.04% | -0.03 | 0.39 |
| mid | 29% | -0.33% | -0.21 | 0.33 |
| high | 68% | -0.77% | -0.49 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZION@2004-01-02 | ZION | -0.149% | 13.1% | 2517 |
| HBAN@2004-01-02 | HBAN | -0.124% | 10.9% | 2517 |
| FII@2004-01-02 | FHI | -0.113% | 10.0% | 2517 |
| EHTH@2006-10-13 | EHTH | -0.111% | 9.8% | 1824 |
| FITB@2004-01-02 | FITB | -0.107% | 9.4% | 2517 |
| FBC@2004-01-02 | FBC | -0.106% | 9.4% | 2266 |
| BMO@2004-01-02 | BMO | -0.104% | 9.1% | 1341 |
| EWBC@2004-01-02 | EWBC | 0.102% | -9.0% | 2517 |
| FTN@2004-01-02 | FHN | -0.099% | 8.7% | 2517 |
| AVZ@2004-01-02 | IVZ | 0.096% | -8.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00687 | 92.6% | 0.6366% | -5.6% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01175 | 47.9% | 0.5635% | -5.0% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01035 | 47.8% | 0.4950% | -4.4% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00625 | 50.4% | 0.3150% | -2.8% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | 0.00793 | 37.3% | 0.2959% | -2.6% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.00657 | 44.0% | -0.2892% | 2.6% |  |
| 2020-03-18 | ECPG@2004-01-02 | ECPG | 0.00744 | -38.7% | -0.2880% | 2.5% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00526 | -54.7% | -0.2880% | 2.5% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00643 | -42.9% | -0.2757% | 2.4% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | -0.00732 | -34.7% | 0.2538% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.16 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **73,355**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
