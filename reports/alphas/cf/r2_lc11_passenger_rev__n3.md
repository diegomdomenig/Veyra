# r2_lc11_passenger_rev__n3

[D], articles with 2-3 tickers only.

Family LC, catalogue idea LC11; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.17** |
| Sharpe, gross, unsmoothed | -0.48 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.16 / -0.51 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.17 / -0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 416% / 31% / 49% |
| rank IC (1 session ahead), mean | -0.0071 |
| IC information ratio, annualised | -0.76 |
| IC t-stat (Newey-West, 10 lags) | -0.86 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 5.5% |
| cost-model cost a year | 2.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -2.17% / 2.61% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.29 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.48 | -0.27 |
| residual Sharpe after momentum and reversal | 0.16 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.26 |
| rank IC x 100 | -0.71 | -0.05 |
| IC t-stat | -0.86 | -0.09 |
| P&L t-stat, gross, unsmoothed | -0.61 | -0.32 |
| Sharpe, gross, best-net half-life | 0.17 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.17 | **0.16** | -0.04 | 0.11 | 0.04 |
| unsmoothed (h0) | -0.48 | -0.51 | 0.10 | 0.12 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.12 | -0.01 | 0.04 | -0.04 | 0.08 | -0.08 | -0.21 | 0.09 | -0.06 | 0.04 | 0.14 | 0.02 | 0.12 | 0.09 | 0.09 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.70 | -0.48 | -19.61% | 15.93% | 126.4% |
| 2 | -1.57 | -0.55 | -8.94% | 5.56% | 44.1% |
| 5 | -1.52 | -0.78 | -6.37% | 2.85% | 22.6% |
| 10 | -1.19 | -0.61 | -4.09% | 1.74% | 13.8% |
| 20 | -0.80 | -0.33 | -2.32% | 1.10% | 8.7% |
| 40 | -0.33 | 0.06 | -0.87% | 0.79% | 6.3% |
| 60 | -0.20 | 0.17 | -0.52% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.71 | -0.55 | 0.27 | -0.39 | 0.45 | 0.81 | -0.22 | 1.46 | -1.19 | -0.64 | -0.52 | 0.26 | -0.10 | -1.69 | -0.18 | 0.38 | 1.05 | 0.17 | -0.20 | -0.76 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.01 | 0.76 | 0.39 | 0.27 | -1.71 | 0.76 | 0.39 |
| 2023 | -1.38 | -0.53 | -0.90 | -1.38 | -3.90 | -0.53 | -0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.17

- Top 1% of name-days: 416% of the gross P&L (31% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.42% against 0.42%).
- Against the market: long side -2.17% a year (Sharpe -0.76), short side 2.61% (Sharpe 1.06; positive = its names lagged the market); long share -501%. Raw: long -1.29%, short 1.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -232% | -0.98% | -0.65 | 0.18 |
| mid | 658% | 2.79% | 1.49 | 0.24 |
| high | -325% | -1.38% | -0.61 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CFVI@2021-04-14 | RUM | 0.729% | 172.1% | 251 |
| RIVN@2021-11-10 | RIVN | -0.701% | -165.4% | 291 |
| RCL@2004-01-02 | RCL | 0.448% | 105.9% | 501 |
| JWS@2020-07-06 | CANO | 0.361% | 85.3% | 103 |
| SNAP@2017-03-02 | SNAP | -0.356% | -83.9% | 501 |
| LYFT@2019-03-29 | LYFT | 0.344% | 81.1% | 501 |
| NVAX@2004-01-02 | NVAX | 0.339% | 80.0% | 501 |
| LCID@2021-07-26 | LCID | -0.333% | -78.7% | 316 |
| PLTR@2020-09-30 | PLTR | -0.328% | -77.4% | 501 |
| AMD@2004-01-02 | AMD | -0.297% | -70.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-07-07 | FRG@2019-11-15 | FRG | 0.14862 | 7.6% | 1.1255% | 133.6% |  |
| 2022-11-10 | RIVN@2021-11-10 | RIVN | 0.04781 | 17.4% | 0.8329% | 98.9% |  |
| 2022-07-06 | FRG@2019-11-15 | FRG | 0.14904 | -5.3% | -0.7842% | -93.1% |  |
| 2022-11-09 | RIVN@2021-11-10 | RIVN | 0.05301 | -11.9% | -0.6291% | -74.7% |  |
| 2023-01-23 | RIVN@2021-11-10 | RIVN | 0.04864 | 11.5% | 0.5604% | 66.5% |  |
| 2023-03-01 | RIVN@2021-11-10 | RIVN | 0.02987 | -18.3% | -0.5480% | -65.1% |  |
| 2022-07-14 | FRG@2019-11-15 | FRG | 0.09047 | -5.7% | -0.5128% | -60.9% |  |
| 2022-11-14 | CFVI@2021-04-14 | RUM | -0.04567 | -9.7% | 0.4422% | 52.5% |  |
| 2022-07-15 | FRG@2019-11-15 | FRG | 0.07577 | 5.4% | 0.4100% | 48.7% |  |
| 2022-11-11 | CFVI@2021-04-14 | RUM | -0.04598 | 8.9% | -0.4071% | -48.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.48

- Top 1% of name-days: 25% of the gross P&L (52% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe -0.50 (return a year -3.59% against -3.50%).
- Against the market: long side -5.99% a year (Sharpe -0.96), short side 2.69% (Sharpe 0.39; positive = its names lagged the market); long share 181%. Raw: long -4.64%, short 1.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | -2.34% | -0.74 | 0.18 |
| mid | -34% | 1.19% | 0.22 | 0.19 |
| high | 67% | -2.36% | -0.35 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UBER@2019-05-10 | UBER | 1.695% | -48.4% | 357 |
| CRSP@2016-10-19 | CRSP | -1.342% | 38.3% | 340 |
| EDR@2021-04-29 | EDR | -1.138% | 32.5% | 303 |
| SFIX@2017-11-17 | SFIX | 1.042% | -29.7% | 125 |
| RCL@2004-01-02 | RCL | 1.031% | -29.4% | 357 |
| PTEN@2004-01-02 | PTEN | -0.963% | 27.5% | 357 |
| GME@2004-01-02 | GME | 0.938% | -26.8% | 357 |
| OSK@2004-01-02 | OSK | -0.869% | 24.8% | 357 |
| SAGE@2014-07-18 | SAGE | 0.858% | -24.5% | 357 |
| LUV@2004-01-02 | LUV | -0.838% | 23.9% | 357 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-17 | CRSP@2016-10-19 | CRSP | -0.32108 | 8.3% | -2.6625% | 38.2% |  |
| 2022-01-07 | DISCA@2005-07-21 | DISCA | -0.15593 | 16.9% | -2.6312% | 37.8% |  |
| 2022-11-10 | UBER@2019-05-10 | UBER | 0.28801 | 8.7% | 2.4950% | -35.8% |  |
| 2023-09-05 | EDR@2021-04-29 | EDR | 0.39736 | -5.7% | -2.2746% | 32.7% |  |
| 2022-01-13 | SFIX@2017-11-17 | SFIX | -0.34561 | -6.1% | 2.1254% | -30.5% |  |
| 2023-06-01 | OSK@2004-01-02 | OSK | -0.43040 | 4.6% | -1.9587% | 28.1% |  |
| 2023-06-15 | PTEN@2004-01-02 | PTEN | -0.15639 | 12.1% | -1.8969% | 27.2% |  |
| 2022-11-15 | AMC@2013-12-18 | AMC | -0.20773 | 8.3% | -1.7264% | 24.8% |  |
| 2023-02-08 | SAGE@2014-07-18 | SAGE | -0.44756 | -3.8% | 1.6915% | -24.3% |  |
| 2022-06-22 | WLL@2004-01-02 | WLL | 0.33359 | -5.0% | -1.6789% | 24.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | -0.39 | -0.63 |

## Trials

Trials in this window, every evaluation counted: **946**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
