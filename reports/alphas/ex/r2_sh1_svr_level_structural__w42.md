# r2_sh1_svr_level_structural__w42

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 42 sessions (plateau around 21).

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.01** |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.84 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.09 / 1.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14% / 11% / 1% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.42 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 2.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.93 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.59% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 1.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.01 | 1.06 |
| residual Sharpe after momentum and reversal | 0.84 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 1.16 |
| rank IC x 100 | 0.18 | 0.23 |
| IC t-stat | 2.42 | 2.97 |
| P&L t-stat, gross, unsmoothed | 2.93 | 3.13 |
| Sharpe, gross, best-net half-life | 0.84 | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.60 |
| best-net half-life | 40 | 40 |
| style R² | 0.25 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.01 | **0.84** | 0.06 | 0.07 | 0.05 |
| unsmoothed (h0) | 1.01 | 0.84 | 0.06 | 0.07 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | -0.11 | -0.02 | 0.10 | -0.14 | 0.18 | -0.36 | 0.15 | 0.09 | -0.14 | 0.03 | 0.06 | 0.03 | 0.08 | 0.25 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.27 | 1.01 | 0.43% | 0.92% | 7.3% |
| 2 | 0.43 | 0.95 | 0.68% | 0.59% | 4.7% |
| 5 | 0.43 | 0.89 | 0.70% | 0.49% | 3.9% |
| 10 | 0.44 | 0.85 | 0.72% | 0.42% | 3.3% |
| 20 | 0.48 | 0.85 | 0.81% | 0.36% | 2.8% |
| 40 | 0.51 | 0.84 | 0.88% | 0.31% | 2.4% |
| 60 | 0.49 | 0.81 | 0.85% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.17 | 0.16 | 0.16 | 0.15 | 0.15 | 0.15 | 0.13 | 0.13 | 0.12 | 0.11 | 0.11 | 0.10 | 0.10 | 0.11 | 0.10 | 0.10 | 0.10 | 0.09 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 2.53 | 1.37 | 2.53 | 1.37 | 2.54 | 2.04 |
| 2013 | 0.27 | 1.50 | 0.12 | 1.50 | 0.12 | 0.22 | -0.33 |
| 2014 | 0.59 | 3.76 | 2.64 | 3.76 | 2.64 | 2.44 | 1.97 |
| 2015 | 0.13 | 1.39 | 0.38 | 1.39 | 0.38 | 1.29 | 0.80 |
| 2016 | 0.45 | 1.67 | 0.88 | 1.67 | 0.88 | 1.48 | 1.12 |
| 2017 | 0.12 | 2.17 | 1.23 | 2.17 | 1.23 | 1.93 | 1.50 |
| 2018 | -0.36 | -0.15 | -0.95 | -0.15 | -0.95 | -0.19 | -0.57 |
| 2019 | 0.22 | 1.75 | 0.88 | 1.75 | 0.88 | 2.37 | 1.94 |
| 2020 | -0.23 | -1.03 | -1.44 | -1.03 | -1.44 | -0.91 | -1.11 |
| 2021 | 0.33 | 1.28 | 0.69 | 1.28 | 0.69 | 1.31 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.01

- Top 1% of name-days: -14% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 1.71% against 1.59%).
- Against the market: long side 1.04% a year (Sharpe 1.24), short side 0.55% (Sharpe 0.65; positive = its names lagged the market); long share 65%. Raw: long 8.93%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 1.00% | 0.79 | 0.34 |
| mid | 5% | 0.08% | 0.07 | 0.34 |
| high | 32% | 0.52% | 0.75 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.043% | -2.7% | 2517 |
| CLR@2007-05-15 | CLR | -0.043% | -2.7% | 2517 |
| GME@2004-01-02 | GME | 0.033% | 2.1% | 2283 |
| AMD@2004-01-02 | AMD | -0.032% | -2.0% | 1531 |
| HEES@2006-01-31 | HEES | 0.030% | 1.9% | 2411 |
| W@2014-10-02 | W | -0.028% | -1.8% | 1573 |
| LC@2014-12-11 | LC | 0.027% | 1.7% | 814 |
| WAL@2005-06-30 | WAL | 0.027% | 1.7% | 2517 |
| NXPI@2010-08-06 | NXPI | 0.026% | 1.6% | 2517 |
| VC@2011-01-10 | VC | 0.026% | 1.6% | 2515 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00096 | 193.5% | -0.1858% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 230.9% | 0.1786% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00088 | 171.6% | -0.1506% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00110 | 121.7% | -0.1344% | -0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00107 | 110.5% | -0.1181% | -0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00094 | 120.1% | -0.1133% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00038 | 295.4% | 0.1125% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00076 | 134.8% | 0.1029% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00091 | 112.2% | -0.1021% | -0.6% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00095 | 106.0% | 0.1010% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.18 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **16,382**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
