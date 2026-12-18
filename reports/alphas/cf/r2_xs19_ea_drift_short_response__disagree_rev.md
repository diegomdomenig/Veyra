# r2_xs19_ea_drift_short_response__disagree_rev

As __disagree with S from revenue_sue only.

Family XS, catalogue idea XS19; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.23** |
| Sharpe, gross, unsmoothed | -0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.27 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.29 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 425% / 23% / 107% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 1.63 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0061 / 1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.30 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.83 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.89 |
| Sharpe, net, traded one session later | -0.88 |
| Sharpe, net of the cost model ($100M) | -1.87 |
| annual return, net of 5 bps | -3.93% |
| daily turnover | 15.3% |
| cost-model cost a year | 6.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.79% / 0.06% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.23 | -0.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.23 | -0.15 |
| residual Sharpe after momentum and reversal | -0.27 | -0.34 |
| Sharpe, gross, returns clipped at ±30% | -0.29 | -0.19 |
| rank IC x 100 | 0.19 | 0.20 |
| IC t-stat | 1.63 | 1.39 |
| P&L t-stat, gross, unsmoothed | -0.30 | -0.20 |
| Sharpe, gross, best-net half-life | -0.37 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.83 | -0.67 |
| best-net half-life | 2 | 0 |
| style R² | 0.27 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.23 | **-0.27** | 0.09 | 0.12 | 0.02 |
| unsmoothed (h0) | -0.23 | -0.27 | 0.09 | 0.12 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.15 | 0.23 | 0.13 | -0.01 | -0.04 | 0.06 | -0.04 | 0.20 | -0.04 | -0.22 | -0.34 | -0.19 | -0.26 | 0.32 | 0.27 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.89 | -0.23 | -4.56% | 3.16% | 25.1% |
| 2 | -0.83 | -0.37 | -3.93% | 1.93% | 15.3% |
| 5 | -0.91 | -0.54 | -3.67% | 1.25% | 10.0% |
| 10 | -1.06 | -0.76 | -3.82% | 0.83% | 6.6% |
| 20 | -1.12 | -0.87 | -3.86% | 0.59% | 4.7% |
| 40 | -1.15 | -0.94 | -3.87% | 0.47% | 3.7% |
| 60 | -1.12 | -0.92 | -3.75% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.10 | 0.09 | 0.13 | 0.13 | 0.09 | 0.14 | 0.06 | 0.03 | -0.00 | -0.00 | 0.04 | 0.01 | 0.01 | -0.01 | 0.03 | 0.05 | 0.07 | -0.02 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.33 | 0.29 | -0.33 | 0.29 | -0.33 | 0.14 | -0.29 |
| 2023 | 0.05 | -0.88 | -1.61 | -0.88 | -1.61 | -1.01 | -1.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.23

- Top 1% of name-days: 425% of the gross P&L (23% of the absolute contributions); top 10 names: 107%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -1.43% against -1.15%).
- Against the market: long side -1.85% a year (Sharpe -0.37), short side 0.74% (Sharpe 0.21; positive = its names lagged the market); long share 166%. Raw: long -0.96%, short -0.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -123% | 1.41% | 0.56 | 0.29 |
| mid | 272% | -3.13% | -1.13 | 0.31 |
| high | -49% | 0.57% | 0.17 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMTC@2004-01-02 | SMTC | -0.854% | 74.3% | 162 |
| PD@2019-04-11 | PD | -0.762% | 66.3% | 107 |
| GME@2004-01-02 | GME | 0.722% | -62.8% | 94 |
| BRZE@2021-11-17 | BRZE | 0.667% | -58.0% | 42 |
| DCT@2020-08-14 | DCT | -0.657% | 57.1% | 60 |
| AZZ@2004-01-02 | AZZ | 0.610% | -53.0% | 150 |
| WGO@2004-01-02 | WGO | -0.540% | 47.0% | 150 |
| BBBY@2004-01-02 | BBBY | 0.468% | -40.7% | 15 |
| AI@2020-12-09 | AI | -0.451% | 39.2% | 102 |
| AMBA@2012-10-10 | AMBA | -0.433% | 37.6% | 102 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.01980 | 81.7% | 1.6180% | -70.7% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | 0.02033 | -50.6% | -1.0293% | 45.0% |  |
| 2023-05-02 | FCBP@2004-01-02 | PACW | 0.03469 | -27.8% | -0.9637% | 42.1% |  |
| 2023-10-18 | APLD@2022-04-13 | APLD | 0.07974 | -11.1% | -0.8836% | 38.6% |  |
| 2022-10-21 | SGH@2017-05-24 | SGH | -0.11446 | 6.8% | -0.7794% | 34.1% |  |
| 2023-10-19 | SMTC@2004-01-02 | SMTC | 0.03849 | -19.8% | -0.7613% | 33.3% |  |
| 2022-10-25 | BBBY@2004-01-02 | BBBY | -0.03105 | 24.2% | -0.7507% | 32.8% |  |
| 2023-10-20 | APLD@2022-04-13 | APLD | 0.11534 | -6.4% | -0.7367% | 32.2% |  |
| 2022-01-31 | DCT@2020-08-14 | DCT | 0.10260 | 6.9% | 0.7129% | -31.2% |  |
| 2022-10-18 | AZZ@2004-01-02 | AZZ | 0.09626 | 7.4% | 0.7097% | -31.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | -0.00 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **2,528**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
