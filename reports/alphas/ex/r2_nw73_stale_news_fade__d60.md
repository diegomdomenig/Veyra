# r2_nw73_stale_news_fade__d60

As main with a dummy: -z[k] on events with ST >= 0.6 only (variant b).

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.17** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.09 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.14 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 165% / 27% / -46% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.04 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0031 / -0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.19 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / -0.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 30% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.32 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | -0.06 | 0.12 |
| residual Sharpe after momentum and reversal | 0.09 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.32 |
| rank IC x 100 | 0.00 | 0.11 |
| IC t-stat | 0.04 | 1.15 |
| P&L t-stat, gross, unsmoothed | -0.19 | 0.44 |
| Sharpe, gross, best-net half-life | 0.10 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.15 |
| best-net half-life | 40 | 60 |
| style R² | 0.03 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.17 | **0.09** | -0.05 | 0.12 | 0.02 |
| unsmoothed (h0) | -0.06 | -0.22 | -0.00 | 0.28 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.04 | -0.04 | 0.03 | -0.01 | 0.06 | -0.11 | -0.07 | -0.09 | -0.01 | 0.05 | 0.11 | 0.07 | 0.07 | -0.04 | 0.03 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | -0.06 | -4.14% | 3.78% | 30.0% |
| 2 | -0.66 | -0.18 | -2.87% | 2.00% | 15.8% |
| 5 | -0.25 | 0.09 | -1.04% | 1.29% | 10.3% |
| 10 | -0.11 | 0.17 | -0.39% | 0.84% | 6.7% |
| 20 | -0.11 | 0.11 | -0.37% | 0.58% | 4.6% |
| 40 | -0.07 | 0.10 | -0.25% | 0.43% | 3.4% |
| 60 | -0.08 | 0.08 | -0.30% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.13 | -0.10 | 0.03 | -0.11 | -0.04 | -0.02 | 0.08 | -0.00 | 0.00 | -0.09 | -0.09 | -0.02 | 0.03 | -0.05 | 0.13 | 0.03 | 0.11 | 0.15 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | -0.86 | -1.26 | -0.19 | -1.43 | -0.76 | -1.12 |
| 2013 | -0.21 | -1.83 | -2.20 | -1.49 | -2.56 | -0.77 | -1.21 |
| 2014 | 0.13 | 0.60 | 0.07 | -0.85 | -2.10 | 0.59 | 0.19 |
| 2015 | 0.31 | -0.25 | -0.56 | 0.24 | -0.47 | -0.37 | -0.69 |
| 2016 | -0.34 | 1.44 | 1.32 | 0.01 | -0.32 | 0.82 | 0.72 |
| 2017 | nan | n/a | n/a | n/a | n/a | -0.19 | -0.26 |
| 2018 | -0.90 | 0.78 | 0.72 | 1.00 | 0.85 | 1.19 | 1.15 |
| 2019 | 0.30 | -1.21 | -1.44 | 0.32 | -0.22 | -1.44 | -1.57 |
| 2020 | 0.02 | 2.30 | 1.97 | 0.63 | -0.17 | 2.14 | 1.86 |
| 2021 | -0.08 | 0.01 | -0.30 | 0.61 | -0.23 | 0.31 | 0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.17

- Top 1% of name-days: 165% of the gross P&L (27% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.47% against 0.59%).
- Against the market: long side -1.63% a year (Sharpe -0.49), short side 2.22% (Sharpe 0.74; positive = its names lagged the market); long share -279%. Raw: long 2.27%, short -1.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -33% | -0.20% | -0.11 | 0.09 |
| mid | 150% | 0.89% | 0.38 | 0.17 |
| high | -16% | -0.10% | -0.04 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLL@2004-01-02 | WLL | -0.472% | -79.4% | 497 |
| DNDN@2004-01-02 | DNDN | 0.378% | 63.7% | 122 |
| CLB@2004-01-02 | CLB | 0.372% | 62.6% | 317 |
| CXO@2007-08-03 |  | 0.284% | 47.8% | 820 |
| DVN@2004-01-02 | DVN | -0.243% | -40.9% | 688 |
| JCP@2004-01-02 | JCP | -0.222% | -37.3% | 369 |
| AVII@2004-01-02 | SRPT | -0.185% | -31.2% | 586 |
| DRNA@2014-01-30 |  | -0.174% | -29.3% | 113 |
| PPO@2007-06-28 | PPO | -0.172% | -29.0% | 386 |
| CARG@2017-10-12 | CARG | 0.159% | 26.8% | 130 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AKCA@2017-07-14 | AKCA | 0.02070 | 60.6% | 1.2551% | 21.1% |  |
| 2012-02-16 | DGIT@2004-01-02 | DGIT | 0.06065 | -20.4% | -1.2357% | -20.8% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.02448 | -46.1% | -1.1297% | -19.0% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | 0.02670 | -40.7% | -1.0859% | -18.3% |  |
| 2012-02-27 | DNDN@2004-01-02 | DNDN | -0.05246 | -20.5% | 1.0768% | 18.1% |  |
| 2012-02-10 | DNDN@2004-01-02 | DNDN | -0.20066 | -4.9% | 0.9911% | 16.7% |  |
| 2016-01-21 | WPXw@2011-12-12 | WPX | 0.04855 | 20.2% | 0.9820% | 16.5% |  |
| 2016-01-21 | RSPP@2014-01-17 | RSPP | -0.07760 | 12.1% | -0.9419% | -15.9% |  |
| 2018-12-18 | WLL@2004-01-02 | WLL | 0.11434 | -8.2% | -0.9369% | -15.8% |  |
| 2013-10-08 | GEVA@2011-11-04 | GEVA | -0.09720 | -9.2% | 0.8926% | 15.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 188% of the gross P&L (13% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.36% against -0.29%).
- Against the market: long side -2.15% a year (Sharpe -0.50), short side 1.90% (Sharpe 0.47; positive = its names lagged the market); long share 854%. Raw: long -0.29%, short 0.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -251% | 0.73% | 0.31 | 0.05 |
| mid | 181% | -0.53% | -0.16 | 0.09 |
| high | 170% | -0.50% | -0.14 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 | ARIA | -0.363% | 124.5% | 35 |
| WLL@2004-01-02 | WLL | -0.319% | 109.6% | 31 |
| JCP@2004-01-02 | JCP | -0.319% | 109.6% | 13 |
| YMAB@2018-09-21 | YMAB | 0.296% | -101.5% | 2 |
| ICPT@2012-10-11 | ICPT | 0.269% | -92.3% | 9 |
| PXD@2004-01-02 | PXD | 0.257% | -88.1% | 81 |
| TRHC@2016-09-29 | TRHC | 0.242% | -83.0% | 5 |
| LNG@2004-01-02 | LNG | 0.216% | -74.3% | 28 |
| PING@2019-09-19 | PING | -0.216% | 74.0% | 4 |
| GDP@2004-01-02 | GDP | -0.202% | 69.3% | 14 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-18 | ARIA@2004-01-02 | ARIA | 0.08313 | -40.7% | -3.3808% | 116.2% |  |
| 2021-05-07 | YMAB@2018-09-21 | YMAB | 0.14681 | 19.4% | 2.8439% | -97.7% |  |
| 2021-02-25 | PING@2019-09-19 | PING | 0.08411 | -28.0% | -2.3537% | 80.9% |  |
| 2021-12-17 | ICPT@2012-10-11 | ICPT | 0.15951 | 14.0% | 2.2393% | -77.0% |  |
| 2012-05-01 | ITMN@2004-01-02 | ITMN | 0.16714 | 12.3% | 2.0492% | -70.4% |  |
| 2021-11-05 | TRHC@2016-09-29 | TRHC | -0.03844 | -52.3% | 2.0097% | -69.1% |  |
| 2014-10-15 | EXXI@2007-08-01 | EXXI | 0.10350 | 15.8% | 1.6391% | -56.3% |  |
| 2014-12-15 | WLL@2004-01-02 | WLL | 0.15588 | -9.3% | -1.4509% | 49.9% |  |
| 2020-03-05 | GDI@2017-05-12 | IR | 0.10474 | -13.3% | -1.3943% | 47.9% |  |
| 2020-03-13 | PETD@2004-01-02 | PDCE | -0.04235 | 31.8% | -1.3451% | 46.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.05 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **83,351**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
