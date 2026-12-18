# r2_nw7_large_move_no_news_reversal__ctrl_news_up_hold42

Contrast for __up_hold42: up moves (z[k] >= 2.5) with a non-LIST article on k, held 42, against every other name at 0.

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.21** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.29 / -0.40 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.25 / -0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 317% / 13% / 4% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.15 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | -0.0018 / -1.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.70 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.85 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.89 |
| Sharpe, net, traded one session later | -0.85 |
| Sharpe, net of the cost model ($100M) | -1.56 |
| annual return, net of 5 bps | -1.32% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / -0.48% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.21 | -0.12 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | -0.25 | -0.18 |
| residual Sharpe after momentum and reversal | -0.29 | -0.13 |
| Sharpe, gross, returns clipped at ±30% | -0.25 | -0.10 |
| rank IC x 100 | -0.14 | 0.11 |
| IC t-stat | -1.15 | 1.07 |
| P&L t-stat, gross, unsmoothed | -0.70 | -0.51 |
| Sharpe, gross, best-net half-life | -0.24 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.85 | -0.70 |
| best-net half-life | 5 | 5 |
| style R² | 0.37 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.21 | **-0.29** | -0.12 | 0.10 | 0.18 |
| unsmoothed (h0) | -0.25 | -0.40 | -0.11 | 0.12 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.39 | 0.26 | -0.14 | 0.03 | 0.24 | -0.29 | -0.18 | -0.07 | -0.40 | 0.11 | 0.21 | 0.05 | 0.07 | -0.03 | 0.37 | -1.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | -0.25 | -1.69% | 1.05% | 8.4% |
| 2 | -0.89 | -0.21 | -1.37% | 0.80% | 6.4% |
| 5 | -0.85 | -0.24 | -1.32% | 0.69% | 5.5% |
| 10 | -0.91 | -0.37 | -1.43% | 0.60% | 4.8% |
| 20 | -1.03 | -0.56 | -1.66% | 0.52% | 4.1% |
| 40 | -1.13 | -0.72 | -1.94% | 0.45% | 3.6% |
| 60 | -1.17 | -0.79 | -2.08% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.15 | -0.15 | -0.17 | -0.17 | -0.18 | -0.19 | -0.18 | -0.18 | -0.23 | -0.24 | -0.24 | -0.24 | -0.23 | -0.23 | -0.21 | -0.20 | -0.21 | -0.23 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.45 | 0.02 | -0.66 | -0.01 | -0.87 | 0.03 | -0.56 |
| 2013 | -0.52 | -1.40 | -2.26 | -1.42 | -2.51 | -1.24 | -1.98 |
| 2014 | -0.35 | -1.37 | -2.14 | -1.54 | -2.51 | -1.37 | -2.05 |
| 2015 | -0.51 | -1.94 | -2.67 | -2.09 | -3.02 | -1.67 | -2.30 |
| 2016 | 0.29 | 1.18 | 0.42 | 1.07 | 0.16 | 1.16 | 0.48 |
| 2017 | 0.26 | -0.72 | -1.60 | -0.57 | -1.68 | -1.12 | -1.89 |
| 2018 | 0.15 | -0.59 | -1.39 | -0.58 | -1.57 | -0.66 | -1.37 |
| 2019 | 0.17 | 0.24 | -0.49 | 0.15 | -0.77 | 0.50 | -0.16 |
| 2020 | 0.51 | 2.03 | 1.52 | 2.11 | 1.50 | 1.73 | 1.25 |
| 2021 | -0.99 | -1.02 | -1.56 | -1.31 | -1.97 | -0.94 | -1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.21

- Top 1% of name-days: 317% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.38% against -0.32%).
- Against the market: long side 0.20% a year (Sharpe 0.22), short side -0.53% (Sharpe -0.43; positive = its names lagged the market); long share -62%. Raw: long 8.08%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | -0.31% | -0.40 | 0.31 |
| mid | 12% | -0.04% | -0.05 | 0.34 |
| high | -8% | 0.03% | 0.03 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.039% | 12.2% | 2285 |
| PTLA@2013-05-22 |  | -0.033% | 10.4% | 1446 |
| CROX@2006-02-08 | CROX | -0.033% | 10.2% | 2517 |
| TLRY@2018-07-19 | TLRY | 0.032% | -10.1% | 588 |
| ASPS@2009-08-10 | ASPS | 0.030% | -9.5% | 2223 |
| INHX@2004-06-04 |  | -0.030% | 9.4% | 40 |
| TGI@2004-01-02 | TGI | 0.030% | -9.4% | 2517 |
| MDR@2004-01-02 | MDR | 0.029% | -9.0% | 1576 |
| ALNY@2004-05-28 | ALNY | 0.028% | -8.8% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.027% | 8.5% | 545 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00206 | 140.1% | -0.2880% | 9.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00065 | 295.4% | 0.1918% | -6.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00139 | 134.8% | -0.1869% | 5.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00090 | 199.7% | 0.1799% | -5.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00062 | 281.1% | 0.1745% | -5.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00110 | 146.0% | -0.1603% | 5.0% |  |
| 2013-01-23 | MAPP@2007-10-05 | MAPP | -0.00254 | 58.6% | -0.1491% | 4.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00109 | 130.4% | -0.1421% | 4.4% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | -0.00275 | -45.4% | 0.1250% | -3.9% |  |
| 2016-10-27 | CYH@2004-01-02 | CYH | -0.00249 | -49.7% | 0.1238% | -3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: 358% of the gross P&L (13% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe -0.30 (return a year -0.45% against -0.39%).
- Against the market: long side 0.21% a year (Sharpe 0.24), short side -0.61% (Sharpe -0.48; positive = its names lagged the market); long share -54%. Raw: long 8.09%, short -8.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | -0.17% | -0.22 | 0.31 |
| mid | 25% | -0.10% | -0.11 | 0.34 |
| high | 30% | -0.12% | -0.14 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.059% | 15.3% | 2285 |
| TLRY@2018-07-19 | TLRY | 0.046% | -11.8% | 588 |
| CROX@2006-02-08 | CROX | -0.035% | 9.2% | 2517 |
| INHX@2004-06-04 |  | -0.032% | 8.4% | 40 |
| IPOA@2017-09-29 | SPCE | -0.032% | 8.3% | 545 |
| CCXI@2012-02-08 | CCXI | 0.031% | -7.9% | 483 |
| MGNX@2013-10-10 | MGNX | -0.030% | 7.9% | 1742 |
| PTLA@2013-05-22 |  | -0.030% | 7.7% | 1446 |
| EXAS@2004-01-02 | EXAS | -0.029% | 7.6% | 2517 |
| FTCH@2018-09-21 | FTCH | -0.029% | 7.5% | 568 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00223 | 140.1% | -0.3120% | 8.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00178 | 134.8% | -0.2398% | 6.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00059 | 295.4% | 0.1741% | -4.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00084 | 199.7% | 0.1687% | -4.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00180 | 92.7% | -0.1667% | 4.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00056 | 281.1% | 0.1581% | -4.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00107 | 146.0% | -0.1557% | 4.0% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00273 | 57.0% | -0.1554% | 4.0% |  |
| 2013-01-23 | MAPP@2007-10-05 | MAPP | -0.00241 | 58.6% | -0.1413% | 3.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00100 | 130.4% | -0.1299% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.43 | -0.24 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **54,784**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
