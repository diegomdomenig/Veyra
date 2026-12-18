# r2_sh26_svr_deretailed_proxy__1530_vol_adev

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; as __1530_vol on a ⟂ the day's deviations of the proxies from the stock's own normal (__adev's split).

Family SH, catalogue idea SH26; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.03 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 28% / -57% |
| rank IC (1 session ahead), mean | -0.0046 |
| IC information ratio, annualised | -1.11 |
| IC t-stat (Newey-West, 10 lags) | -1.62 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | 0.0050 / 1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.59 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 7.4% |
| cost-model cost a year | 2.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / -0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.78 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.78 |
| residual Sharpe after momentum and reversal | 0.76 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 1.04 |
| rank IC x 100 | -0.46 | -0.31 |
| IC t-stat | -1.62 | -1.32 |
| P&L t-stat, gross, unsmoothed | 0.95 | 0.99 |
| Sharpe, gross, best-net half-life | 0.51 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.76** | -0.02 | 0.05 | 0.01 |
| unsmoothed (h0) | 0.76 | 0.76 | -0.02 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.20 | -0.16 | 0.04 | -0.08 | -0.17 | -0.08 | -0.09 | -0.13 | 0.14 | -0.11 | 0.15 | 0.04 | 0.17 | -0.18 | 0.19 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.59 | 0.76 | -16.06% | 18.00% | 142.9% |
| 2 | -3.18 | -0.09 | -7.30% | 6.85% | 54.3% |
| 5 | -2.16 | -0.28 | -4.53% | 3.69% | 29.3% |
| 10 | -1.56 | -0.24 | -3.05% | 2.32% | 18.5% |
| 20 | -0.92 | 0.09 | -1.63% | 1.54% | 12.2% |
| 40 | -0.51 | 0.28 | -0.87% | 1.10% | 8.7% |
| 60 | -0.18 | 0.51 | -0.31% | 0.93% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.46 | 0.04 | -0.17 | 0.02 | -0.45 | 0.02 | -0.16 | -0.53 | 0.35 | -0.09 | -0.02 | -0.58 | 0.14 | 0.20 | 0.22 | -0.02 | -0.68 | -0.20 | -0.08 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.86 | 0.41 | -5.94 | 0.41 | -5.94 | 1.42 | 0.74 |
| 2023 | -0.07 | 1.11 | -5.23 | 1.11 | -5.23 | -0.46 | -1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: 43% of the gross P&L (28% of the absolute contributions); top 10 names: -57%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 2.76% against 2.20%).
- Against the market: long side 3.32% a year (Sharpe 1.37), short side -1.13% (Sharpe -0.41; positive = its names lagged the market); long share 152%. Raw: long 4.25%, short -2.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 103% | 2.27% | 1.07 | 0.36 |
| mid | -53% | -1.16% | -0.60 | 0.34 |
| high | 50% | 1.09% | 0.66 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRBT@2005-11-09 | IRBT | 0.420% | 19.1% | 501 |
| BTAI@2018-03-08 | BTAI | -0.395% | -18.0% | 419 |
| AEHR@2004-01-02 | AEHR | -0.351% | -16.0% | 501 |
| TMDX@2019-05-02 | TMDX | -0.324% | -14.7% | 501 |
| RETA@2016-05-26 |  | -0.318% | -14.5% | 436 |
| GSAH@2018-07-30 | VRT | -0.285% | -13.0% | 501 |
| ACMR@2017-11-03 | ACMR | 0.244% | 11.1% | 501 |
| RUBI@2014-04-02 | MGNI | -0.241% | -11.0% | 501 |
| BBIO@2019-06-27 | BBIO | -0.214% | -9.7% | 501 |
| RXDX@2021-03-12 |  | 0.214% | 9.7% | 177 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-07-05 | BTAI@2018-03-08 | BTAI | -0.02664 | 42.3% | -1.1258% | -25.8% |  |
| 2023-11-27 | IRBT@2005-11-09 | IRBT | -0.04916 | -17.2% | 0.8450% | 19.4% |  |
| 2022-11-28 | SI@2019-11-07 | SI | -0.04048 | -11.1% | 0.4501% | 10.3% |  |
| 2023-11-27 | RILY@2015-07-16 | RILY | -0.05029 | -8.5% | 0.4273% | 9.8% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00553 | 75.9% | -0.4198% | -9.6% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00599 | 69.7% | 0.4177% | 9.6% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00181 | 198.9% | -0.3603% | -8.3% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00504 | -61.5% | -0.3097% | -7.1% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00443 | 68.5% | 0.3034% | 6.9% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00110 | 268.1% | 0.2944% | 6.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.53 | -0.74 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **4,726**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
