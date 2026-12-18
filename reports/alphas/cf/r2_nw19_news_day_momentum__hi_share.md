# r2_nw19_news_day_momentum__hi_share

Main among names with 40% or more news days, gated.

Family NW, catalogue idea NW19; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.72** |
| Sharpe, gross, unsmoothed | -1.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.75 / -1.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.89 / -1.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4% / 20% / 132% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -1.25 |
| IC t-stat (Newey-West, 10 lags) | -1.81 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0171 / -2.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.81 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.81 |
| Sharpe, net, traded one session later | -0.86 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -6.91% |
| daily turnover | 4.3% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -5.64% / -0.51% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.62.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.72 | -0.64 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -1.20 | -1.03 |
| residual Sharpe after momentum and reversal | -0.75 | -0.81 |
| Sharpe, gross, returns clipped at ±30% | -0.89 | -1.02 |
| rank IC x 100 | -0.17 | -0.19 |
| IC t-stat | -1.81 | -1.64 |
| P&L t-stat, gross, unsmoothed | -1.61 | -1.60 |
| Sharpe, gross, best-net half-life | -0.72 | -0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.81 | -0.69 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.72 | **-0.75** | 0.18 | 0.09 | 0.01 |
| unsmoothed (h0) | -1.20 | -1.25 | 0.32 | -0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.06 | -0.05 | -0.06 | -0.10 | 0.04 | 0.10 | -0.03 | -0.00 | -0.04 | 0.03 | 0.01 | -0.03 | 0.07 | 0.00 | 0.07 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.40 | -1.20 | -13.85% | 1.76% | 14.0% |
| 2 | -1.31 | -1.19 | -12.49% | 0.92% | 7.3% |
| 5 | -1.19 | -1.08 | -10.92% | 0.71% | 5.7% |
| 10 | -1.08 | -0.98 | -9.78% | 0.63% | 5.0% |
| 20 | -1.01 | -0.92 | -8.97% | 0.59% | 4.7% |
| 40 | -0.92 | -0.83 | -7.98% | 0.56% | 4.4% |
| 60 | -0.81 | -0.72 | -6.91% | 0.55% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.19 | -0.23 | -0.25 | -0.24 | -0.23 | -0.19 | -0.19 | -0.20 | -0.21 | -0.24 | -0.26 | -0.21 | -0.15 | -0.21 | -0.22 | -0.24 | -0.26 | -0.20 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.11 | -0.88 | -0.96 | -0.93 | -1.13 | -0.88 | -0.96 |
| 2023 | -0.23 | -0.52 | -0.62 | -1.51 | -1.72 | -0.52 | -0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.72

- Top 1% of name-days: -4% of the gross P&L (20% of the absolute contributions); top 10 names: 132%.
- Returns clipped at ±30%: gross Sharpe -0.89 (return a year -7.29% against -6.12%).
- Against the market: long side -5.64% a year (Sharpe -0.64), short side -0.51% (Sharpe -0.07; positive = its names lagged the market); long share 92%. Raw: long -4.68%, short -1.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | 0.73% | 0.93 | 0.01 |
| mid | -12% | 0.75% | 1.11 | 0.01 |
| high | 124% | -7.59% | -0.89 | 0.98 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -4.141% | 67.7% | 417 |
| MRNA@2018-12-07 | MRNA | -2.834% | 46.3% | 501 |
| BA@2004-01-02 | BA | 2.221% | -36.3% | 501 |
| FB@2012-05-18 | META | 2.210% | -36.1% | 501 |
| RIVN@2021-11-10 | RIVN | -1.903% | 31.1% | 291 |
| ZM@2019-04-18 | ZM | 1.486% | -24.3% | 501 |
| MSFT@2004-01-02 | MSFT | -1.481% | 24.2% | 501 |
| TSLA@2010-06-29 | TSLA | -1.248% | 20.4% | 501 |
| INTC@2004-01-02 | INTC | -1.193% | 19.5% | 501 |
| F@2004-01-02 | F | -1.169% | 19.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-22 | AMC@2013-12-18 | AMC | 0.08011 | -42.0% | -3.3610% | 27.6% |  |
| 2022-03-28 | AMC@2013-12-18 | AMC | 0.05943 | 44.9% | 2.6689% | -21.9% |  |
| 2022-04-20 | NFLX@2004-01-02 | NFLX | -0.06586 | -35.1% | 2.3128% | -19.0% |  |
| 2022-05-24 | SNAP@2017-03-02 | SNAP | -0.04271 | -43.1% | 1.8400% | -15.1% |  |
| 2022-07-22 | SNAP@2017-03-02 | SNAP | -0.04556 | -39.1% | 1.7806% | -14.6% |  |
| 2022-10-21 | SNAP@2017-03-02 | SNAP | -0.05320 | -28.1% | 1.4941% | -12.3% |  |
| 2023-07-26 | BA@2004-01-02 | BA | 0.16340 | 8.7% | 1.4255% | -11.7% |  |
| 2023-10-05 | RIVN@2021-11-10 | RIVN | -0.06124 | -22.9% | 1.4011% | -11.5% |  |
| 2022-08-05 | AMC@2013-12-18 | AMC | 0.07373 | 18.9% | 1.3908% | -11.4% |  |
| 2022-11-10 | AMC@2013-12-18 | AMC | 0.07148 | 18.1% | 1.2947% | -10.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -1.20

- Top 1% of name-days: -32% of the gross P&L (10% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe -1.31 (return a year -12.10% against -11.84%).
- Against the market: long side -6.90% a year (Sharpe -0.74), short side -4.99% (Sharpe -0.56; positive = its names lagged the market); long share 58%. Raw: long -5.92%, short -5.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | 1.43% | 0.78 | 0.02 |
| mid | 0% | -0.03% | -0.03 | 0.00 |
| high | 112% | -13.23% | -1.39 | 0.98 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -3.764% | 31.8% | 427 |
| AMC@2013-12-18 | AMC | -3.329% | 28.1% | 399 |
| TSLA@2010-06-29 | TSLA | -2.976% | 25.1% | 501 |
| BA@2004-01-02 | BA | 2.876% | -24.3% | 501 |
| RIVN@2021-11-10 | RIVN | -2.136% | 18.0% | 230 |
| F@2004-01-02 | F | -2.041% | 17.2% | 501 |
| UBER@2019-05-10 | UBER | 1.509% | -12.7% | 501 |
| DKNG@2020-04-24 | DKNG | 1.453% | -12.3% | 290 |
| NFLX@2004-01-02 | NFLX | 1.408% | -11.9% | 399 |
| DWAC@2021-09-30 | DWAC | 1.395% | -11.8% | 309 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-22 | AMC@2013-12-18 | AMC | 0.09298 | -42.0% | -3.9009% | 16.6% |  |
| 2022-03-28 | AMC@2013-12-18 | AMC | 0.07158 | 44.9% | 3.2149% | -13.7% |  |
| 2022-05-24 | SNAP@2017-03-02 | SNAP | -0.05986 | -43.1% | 2.5787% | -11.0% |  |
| 2023-01-27 | LCID@2021-07-26 | LCID | -0.05455 | 43.0% | -2.3458% | 10.0% |  |
| 2022-04-20 | NFLX@2004-01-02 | NFLX | -0.05969 | -35.1% | 2.0960% | -8.9% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | 0.03624 | 50.3% | 1.8230% | -7.7% |  |
| 2023-07-07 | RIVN@2021-11-10 | RIVN | -0.09304 | 14.2% | -1.3255% | 5.6% |  |
| 2022-07-22 | SNAP@2017-03-02 | SNAP | -0.03336 | -39.1% | 1.3039% | -5.5% |  |
| 2022-10-21 | SNAP@2017-03-02 | SNAP | -0.04586 | -28.1% | 1.2879% | -5.5% |  |
| 2023-07-03 | RIVN@2021-11-10 | RIVN | -0.07379 | 17.4% | -1.2844% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.60 | -0.03 | -0.23 |

## Trials

Trials in this window, every evaluation counted: **5,174**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
