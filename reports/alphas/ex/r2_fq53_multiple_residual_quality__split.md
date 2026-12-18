# r2_fq53_multiple_residual_quality__split

As the main score fitted separately in the 1,000 largest names and the rest by previous-close market cap (variant d).

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 12% / -42% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -0.86 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.88 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / -0.07% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.32 |
| residual Sharpe after momentum and reversal | 0.61 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.28 |
| rank IC x 100 | -0.12 | -0.25 |
| IC t-stat | -0.86 | -1.59 |
| P&L t-stat, gross, unsmoothed | 0.88 | 0.95 |
| Sharpe, gross, best-net half-life | 0.30 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.04 |
| best-net half-life | 0 | 0 |
| style R² | 0.64 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.61** | -0.34 | 0.05 | 0.39 |
| unsmoothed (h0) | 0.30 | 0.61 | -0.34 | 0.05 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.07 | -0.35 | 0.01 | -0.05 | -0.00 | -0.61 | -0.06 | -0.47 | -0.01 | 0.35 | 0.39 | 0.47 | 0.46 | -0.25 | 0.64 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.30 | -0.13% | 0.64% | 5.1% |
| 2 | -0.06 | 0.20 | -0.16% | 0.40% | 3.2% |
| 5 | -0.11 | 0.12 | -0.28% | 0.34% | 2.7% |
| 10 | -0.15 | 0.07 | -0.39% | 0.30% | 2.4% |
| 20 | -0.20 | 0.01 | -0.52% | 0.28% | 2.2% |
| 40 | -0.25 | -0.05 | -0.64% | 0.27% | 2.1% |
| 60 | -0.27 | -0.06 | -0.68% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.13 | -0.16 | -0.18 | -0.20 | -0.18 | -0.20 | -0.20 | -0.19 | -0.20 | -0.21 | -0.22 | -0.23 | -0.24 | -0.24 | -0.24 | -0.24 | -0.25 | -0.25 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 0.42 | -0.05 | 0.42 | -0.05 | 0.42 | -0.05 |
| 2013 | 0.49 | 1.07 | 0.54 | 1.07 | 0.54 | 1.07 | 0.54 |
| 2014 | 0.59 | 1.86 | 1.40 | 1.86 | 1.40 | 1.86 | 1.40 |
| 2015 | -0.34 | 0.25 | -0.16 | 0.25 | -0.16 | 0.25 | -0.16 |
| 2016 | 0.56 | 2.64 | 2.21 | 2.64 | 2.21 | 2.64 | 2.21 |
| 2017 | -0.33 | -0.72 | -1.17 | -0.72 | -1.17 | -0.72 | -1.17 |
| 2018 | -0.56 | -0.83 | -1.21 | -0.83 | -1.21 | -0.83 | -1.21 |
| 2019 | -0.60 | -0.26 | -0.57 | -0.26 | -0.57 | -0.26 | -0.57 |
| 2020 | -1.01 | -0.99 | -1.27 | -0.99 | -1.27 | -0.99 | -1.27 |
| 2021 | 0.22 | 1.07 | 0.81 | 1.07 | 0.81 | 1.07 | 0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.69% against 0.76%).
- Against the market: long side 0.83% a year (Sharpe 0.65), short side -0.07% (Sharpe -0.04; positive = its names lagged the market); long share 110%. Raw: long 8.72%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.09% | -0.09 | 0.32 |
| mid | 40% | 0.31% | 0.22 | 0.34 |
| high | 71% | 0.54% | 0.34 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.070% | -9.2% | 565 |
| TSLA@2010-06-29 | TSLA | -0.055% | -7.3% | 2478 |
| ISIS@2004-01-02 | IONS | -0.055% | -7.2% | 2515 |
| IMMU@2004-01-02 |  | -0.051% | -6.8% | 781 |
| MPWR@2004-11-19 | MPWR | -0.049% | -6.4% | 2468 |
| KPTI@2013-11-06 | KPTI | 0.048% | 6.4% | 1688 |
| RH@2012-11-02 | RH | -0.045% | -6.0% | 2055 |
| RGEN@2004-01-02 | RGEN | -0.045% | -5.9% | 1911 |
| LYV@2005-12-22 | LYV | 0.044% | 5.8% | 2479 |
| BOOT@2014-10-30 | BOOT | -0.042% | -5.6% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00180 | 168.1% | -0.3032% | -4.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00169 | 151.2% | -0.2563% | -3.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00107 | 230.9% | 0.2465% | 3.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00139 | 170.8% | 0.2380% | 3.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00123 | 130.4% | 0.1604% | 2.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00139 | 112.2% | -0.1561% | -2.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00152 | 99.8% | -0.1519% | -2.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00115 | 130.0% | 0.1490% | 2.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00194 | 76.3% | -0.1480% | -2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00109 | 134.8% | 0.1473% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | 0.04 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **67,321**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
