# r2_sh26_svr_deretailed_proxy__1530_vol125_noret

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; as __1530_vol_noret, volume at least 1.25 times normal (threshold plateau).

Family SH, catalogue idea SH26; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -15% / 23% / -59% |
| rank IC (1 session ahead), mean | -0.0028 |
| IC information ratio, annualised | -0.80 |
| IC t-stat (Newey-West, 10 lags) | -1.14 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 71% |
| event IC (scored names only), mean / t-stat | 0.0042 / 1.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.94 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.64 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -1.36 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 8.0% |
| cost-model cost a year | 2.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / -0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.60 |
| residual Sharpe after momentum and reversal | 0.66 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.83 |
| rank IC x 100 | -0.28 | -0.16 |
| IC t-stat | -1.14 | -0.76 |
| P&L t-stat, gross, unsmoothed | 0.94 | 0.80 |
| Sharpe, gross, best-net half-life | 0.32 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.66** | -0.00 | 0.09 | 0.02 |
| unsmoothed (h0) | 0.68 | 0.66 | -0.00 | 0.09 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.19 | -0.12 | 0.07 | -0.09 | -0.18 | -0.01 | -0.11 | -0.10 | 0.16 | -0.09 | 0.15 | 0.07 | 0.13 | -0.15 | 0.16 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.64 | 0.68 | -15.96% | 17.34% | 137.6% |
| 2 | -3.75 | -0.34 | -7.55% | 6.61% | 52.5% |
| 5 | -2.51 | -0.50 | -4.85% | 3.62% | 28.8% |
| 10 | -1.83 | -0.43 | -3.37% | 2.33% | 18.5% |
| 20 | -1.10 | -0.03 | -1.88% | 1.58% | 12.6% |
| 40 | -0.59 | 0.26 | -0.99% | 1.16% | 9.2% |
| 60 | -0.41 | 0.32 | -0.71% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.28 | -0.60 | -0.30 | 0.14 | -0.18 | -0.20 | -0.15 | 0.18 | 0.02 | -0.18 | -0.15 | -0.19 | 0.23 | -0.23 | -0.16 | 0.22 | -0.34 | 0.04 | -0.23 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.51 | 0.97 | -6.53 | 0.97 | -6.53 | 1.31 | 0.57 |
| 2023 | -0.05 | 0.40 | -6.73 | 0.40 | -6.73 | -0.68 | -1.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: -15% of the gross P&L (23% of the absolute contributions); top 10 names: -59%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 2.03% against 1.63%).
- Against the market: long side 3.62% a year (Sharpe 1.88), short side -1.99% (Sharpe -0.91; positive = its names lagged the market); long share 223%. Raw: long 4.55%, short -2.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.70% | 0.42 | 0.35 |
| mid | -50% | -0.81% | -0.49 | 0.34 |
| high | 107% | 1.74% | 1.37 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYTK@2004-04-29 | CYTK | -0.425% | -26.1% | 500 |
| RXDX@2021-03-12 |  | 0.301% | 18.5% | 145 |
| BTAI@2018-03-08 | BTAI | -0.244% | -15.0% | 419 |
| AEHR@2004-01-02 | AEHR | -0.244% | -15.0% | 501 |
| TMDX@2019-05-02 | TMDX | -0.222% | -13.6% | 501 |
| SILK@2019-04-04 | SILK | 0.220% | 13.5% | 501 |
| RETA@2016-05-26 |  | -0.182% | -11.2% | 436 |
| GSAH@2018-07-30 | VRT | -0.174% | -10.7% | 501 |
| SI@2019-11-07 | SI | 0.172% | 10.6% | 314 |
| MRTX@2013-07-15 | MRTX | -0.171% | -10.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00804 | 82.5% | -0.6634% | -20.5% |  |
| 2023-07-05 | BTAI@2018-03-08 | BTAI | -0.01562 | 42.3% | -0.6603% | -20.4% |  |
| 2023-11-27 | IRBT@2005-11-09 | IRBT | -0.02116 | -17.2% | 0.3638% | 11.2% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00198 | 165.7% | 0.3287% | 10.2% |  |
| 2022-11-28 | SI@2019-11-07 | SI | -0.02903 | -11.1% | 0.3228% | 10.0% |  |
| 2023-11-27 | SVFC@2021-03-09 | SYM | 0.02050 | 13.1% | 0.2695% | 8.3% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00349 | 69.7% | 0.2431% | 7.5% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00117 | 198.9% | -0.2326% | -7.2% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00311 | 68.5% | 0.2128% | 6.6% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00321 | 65.6% | -0.2108% | -6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | -0.48 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **4,698**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
