# r2_fc82_early_reporter_nowcast__z_mkt

N = mean clipped (+-3) revenue_sue of the firm's 15 KNN peers (D10) whose latest released quarter ends within 45 days of its expected period end (at least 3), each dated at the peer's own release; while the firm waits for its own release of that quarter (at most 10 sessions after its expected release date); other names neutral; no position on sessions with fewer than 30 live names; z transform; neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 25% / 22% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0156 / 2.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.49 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -1.75 |
| annual return, net of 5 bps | 3.37% |
| daily turnover | 28.7% |
| cost-model cost a year | 21.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 5.25% / 1.88% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 63% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.77.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 1.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 1.19 |
| residual Sharpe after momentum and reversal | 0.89 | 1.27 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 1.18 |
| rank IC x 100 | 0.23 | 0.31 |
| IC t-stat | 1.37 | 1.31 |
| P&L t-stat, gross, unsmoothed | 1.49 | 1.93 |
| Sharpe, gross, best-net half-life | 0.87 | 1.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.84 |
| best-net half-life | 0 | 2 |
| style R² | 0.09 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.89** | -0.06 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.87 | 0.89 | -0.06 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.09 | 0.14 | 0.14 | -0.03 | 0.03 | -0.09 | -0.05 | -0.01 | -0.06 | -0.14 | -0.15 | -0.10 | -0.15 | 0.16 | 0.09 | 0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.41 | 0.87 | 3.37% | 3.61% | 28.7% |
| 2 | 0.08 | 0.45 | 0.55% | 2.36% | 18.7% |
| 5 | 0.04 | 0.42 | 0.19% | 1.83% | 14.5% |
| 10 | -0.15 | 0.21 | -0.71% | 1.47% | 11.6% |
| 20 | -0.33 | -0.13 | -1.41% | 0.59% | 4.7% |
| 40 | -0.33 | -0.16 | -1.38% | 0.45% | 3.6% |
| 60 | -0.34 | -0.18 | -1.42% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.16 | 0.19 | 0.15 | 0.07 | 0.26 | 0.33 | 0.28 | 0.18 | 0.13 | 0.17 | 0.16 | 0.18 | 0.19 | 0.17 | 0.25 | 0.21 | 0.25 | 0.15 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.13 | 0.39 | -0.07 | 0.39 | -0.07 | 0.39 | -0.07 |
| 2023 | 0.60 | 1.36 | 0.90 | 1.36 | 0.90 | 1.36 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 88% of the gross P&L (25% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 7.09% against 7.15%).
- Against the market: long side 5.25% a year (Sharpe 0.71), short side 1.88% (Sharpe 0.35; positive = its names lagged the market); long share 74%. Raw: long 7.22%, short -0.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | -0.80% | -0.21 | 0.19 |
| mid | 19% | 1.35% | 0.34 | 0.19 |
| high | 92% | 6.60% | 1.40 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LOVE@2018-06-27 | LOVE | 1.195% | 16.7% | 164 |
| NFLX@2004-01-02 | NFLX | -1.087% | -15.2% | 10 |
| ESTC@2018-10-05 | ESTC | 1.026% | 14.4% | 163 |
| GIII@2004-01-02 | GIII | -0.869% | -12.2% | 203 |
| COUP@2016-10-06 |  | -0.842% | -11.8% | 105 |
| RH@2012-11-02 | RH | 0.806% | 11.3% | 201 |
| ZUO@2018-04-12 | ZUO | -0.770% | -10.8% | 164 |
| ASAN@2020-09-30 | ASAN | 0.744% | 10.4% | 136 |
| PD@2019-04-11 | PD | 0.718% | 10.0% | 191 |
| AI@2020-12-09 | AI | 0.678% | 9.5% | 140 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-12-07 | CXM@2021-06-23 | CXM | 0.05027 | -33.5% | -1.6827% | -11.8% |  |
| 2022-03-17 | PD@2019-04-11 | PD | 0.07969 | 20.9% | 1.6620% | 11.7% |  |
| 2023-06-08 | SMAR@2018-04-27 | SMAR | 0.08706 | -17.5% | -1.5208% | -10.7% |  |
| 2022-03-15 | COUP@2016-10-06 | COUP | 0.06737 | -19.2% | -1.2953% | -9.1% |  |
| 2023-03-16 | PD@2019-04-11 | PD | 0.08150 | 14.8% | 1.2031% | 8.5% |  |
| 2023-06-08 | GME@2004-01-02 | GME | -0.05880 | -17.9% | 1.0516% | 7.4% |  |
| 2023-03-15 | SMAR@2018-04-27 | SMAR | 0.05891 | 17.8% | 1.0468% | 7.4% |  |
| 2022-09-08 | ASAN@2020-09-30 | ASAN | 0.04178 | 24.8% | 1.0358% | 7.3% |  |
| 2022-01-21 | NFLX@2004-01-02 | NFLX | 0.04690 | -21.8% | -1.0220% | -7.2% |  |
| 2022-09-06 | BBBY@2004-01-02 | BBBY | -0.05403 | -18.4% | 0.9954% | 7.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.19 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **7,022**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
