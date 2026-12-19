# r2_fq86_fscore__cont_lvl_vs

__cont_lvl sized by inverse volatility.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.99 / 0.99 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.08 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -49% / 11% / 13% |
| rank IC (1 session ahead), mean | 0.0077 |
| IC information ratio, annualised | 2.79 |
| IC t-stat (Newey-West, 10 lags) | 8.05 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0077 / 8.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.76 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.12% / 0.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.95 | 0.34 |
| residual Sharpe after momentum and reversal | 0.99 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.45 |
| rank IC x 100 | 0.77 | 0.97 |
| IC t-stat | 8.05 | 6.52 |
| P&L t-stat, gross, unsmoothed | 2.76 | 0.98 |
| Sharpe, gross, best-net half-life | 0.95 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.11 |
| best-net half-life | 0 | 0 |
| style R² | 0.30 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.95 | **0.99** | 0.05 | -0.04 | 0.03 |
| unsmoothed (h0) | 0.95 | 0.99 | 0.05 | -0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.12 | -0.30 | 0.09 | 0.00 | -0.21 | 0.10 | 0.10 | -0.05 | 0.19 | 0.03 | -0.08 | 0.39 | -0.03 | -0.05 | 0.30 | 0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.55 | 0.95 | 0.89% | 0.41% | 3.2% |
| 2 | 0.48 | 0.86 | 0.77% | 0.36% | 2.9% |
| 5 | 0.44 | 0.81 | 0.70% | 0.35% | 2.8% |
| 10 | 0.40 | 0.77 | 0.64% | 0.34% | 2.7% |
| 20 | 0.35 | 0.71 | 0.55% | 0.33% | 2.6% |
| 40 | 0.33 | 0.69 | 0.51% | 0.31% | 2.5% |
| 60 | 0.31 | 0.67 | 0.48% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.77 | 0.74 | 0.71 | 0.70 | 0.69 | 0.69 | 0.68 | 0.67 | 0.66 | 0.65 | 0.65 | 0.65 | 0.64 | 0.64 | 0.64 | 0.63 | 0.63 | 0.62 | 0.61 | 0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | -0.95 | -1.50 | -0.95 | -1.50 | -0.95 | -1.50 |
| 2013 | 0.42 | -0.54 | -1.18 | -0.54 | -1.18 | -0.54 | -1.18 |
| 2014 | 0.88 | 0.37 | -0.16 | 0.37 | -0.16 | 0.37 | -0.16 |
| 2015 | 0.82 | 1.43 | 0.92 | 1.43 | 0.92 | 1.43 | 0.92 |
| 2016 | 0.69 | 2.19 | 1.71 | 2.19 | 1.71 | 2.19 | 1.71 |
| 2017 | 1.14 | 1.50 | 1.01 | 1.50 | 1.01 | 1.50 | 1.01 |
| 2018 | 1.33 | 2.39 | 1.99 | 2.39 | 1.99 | 2.39 | 1.99 |
| 2019 | 0.05 | -1.48 | -1.98 | -1.48 | -1.98 | -1.48 | -1.98 |
| 2020 | 0.06 | -0.31 | -0.61 | -0.31 | -0.61 | -0.31 | -0.61 |
| 2021 | 1.94 | 3.57 | 3.29 | 3.57 | 3.29 | 3.57 | 3.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.95

- Top 1% of name-days: -49% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 1.72% against 1.55%).
- Against the market: long side 1.12% a year (Sharpe 0.67), short side 0.41% (Sharpe 0.27; positive = its names lagged the market); long share 73%. Raw: long 8.98%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.58% | 0.72 | 0.29 |
| mid | 25% | 0.39% | 0.47 | 0.33 |
| high | 37% | 0.57% | 0.68 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DPZ@2004-07-13 | DPZ | 0.065% | 4.2% | 2477 |
| NFLX@2004-01-02 | NFLX | -0.052% | -3.3% | 2517 |
| SRV@2004-01-02 | SCI | -0.050% | -3.2% | 2517 |
| IDXX@2004-01-02 | IDXX | 0.048% | 3.1% | 2517 |
| MED@2004-01-02 | MED | 0.048% | 3.1% | 2402 |
| ABMD@2004-01-02 | ABMD | 0.046% | 3.0% | 2410 |
| ADP@2004-01-02 | ADP | -0.046% | -3.0% | 2517 |
| SAM@2004-01-02 | SAM | 0.045% | 2.9% | 2481 |
| AAON@2004-01-02 | AAON | 0.044% | 2.8% | 2402 |
| WMI@2004-01-02 | WM | 0.044% | 2.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00058 | 281.1% | -0.1622% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00094 | 171.6% | -0.1619% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00052 | 230.9% | -0.1204% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00037 | 295.4% | -0.1085% | -0.7% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00167 | 58.5% | 0.0977% | 0.6% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00141 | 66.2% | 0.0933% | 0.6% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00112 | 80.4% | -0.0902% | -0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00045 | 199.7% | -0.0895% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00043 | 193.5% | -0.0822% | -0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00048 | 170.8% | -0.0822% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.81 | 0.66 | 0.85 |

## Trials

Trials in this window, every evaluation counted: **84,303**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
