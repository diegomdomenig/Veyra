# r2_nw73_stale_news_fade__1530_spread

Post-hoc [1530]: as __1530 with the two legs: -z1530[t] (then -z[t]) where the staleness of the articles known by 15:30 of t is >= 0.6, +z where it is <= 0.2.

Family NW, catalogue idea NW73; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.19 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 15% / -189% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.01 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.09 |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -1.24 |
| annual return, net of 5 bps | -1.27% |
| daily turnover | 5.6% |
| cost-model cost a year | 1.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -2.36% / 2.05% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | -0.21 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.15 | -0.35 |
| residual Sharpe after momentum and reversal | 0.19 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.00 |
| rank IC x 100 | 0.00 | -0.07 |
| IC t-stat | 0.01 | -0.74 |
| P&L t-stat, gross, unsmoothed | 0.21 | -0.50 |
| Sharpe, gross, best-net half-life | -0.15 | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.68 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.15 | **0.19** | -0.14 | -0.27 | 0.02 |
| unsmoothed (h0) | 0.15 | 0.19 | -0.14 | -0.27 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.26 | -0.28 | -0.09 | -0.06 | -0.05 | -0.29 | 0.31 | 0.10 | -0.07 | 0.31 | 0.03 | 0.13 | 0.15 | 0.14 | -0.04 | 0.20 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.09 | 0.15 | -8.96% | 9.92% | 78.7% |
| 2 | -1.12 | -0.09 | -5.36% | 4.70% | 37.3% |
| 5 | -0.96 | -0.07 | -3.27% | 2.77% | 22.0% |
| 10 | -0.81 | -0.06 | -2.17% | 1.75% | 13.9% |
| 20 | -0.64 | -0.03 | -1.46% | 1.13% | 9.0% |
| 40 | -0.68 | -0.16 | -1.39% | 0.81% | 6.4% |
| 60 | -0.62 | -0.15 | -1.27% | 0.71% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.06 | -0.08 | 0.03 | 0.16 | 0.11 | 0.11 | 0.01 | -0.04 | 0.01 | 0.00 | 0.04 | 0.13 | 0.16 | 0.12 | -0.08 | -0.11 | -0.02 | -0.10 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.08 | 0.73 | -0.92 | 0.73 | -0.92 | 0.37 | -0.06 |
| 2023 | 0.08 | -0.21 | -1.24 | -0.21 | -1.24 | -0.84 | -1.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.15

- Top 1% of name-days: 58% of the gross P&L (15% of the absolute contributions); top 10 names: -189%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 3.81% against 1.21%).
- Against the market: long side 2.96% a year (Sharpe 0.59), short side -1.73% (Sharpe -0.23; positive = its names lagged the market); long share 241%. Raw: long 3.90%, short -2.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 167% | 2.03% | 0.64 | 0.16 |
| mid | 39% | 0.47% | 0.07 | 0.27 |
| high | -105% | -1.28% | -0.30 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -4.288% | -353.0% | 20 |
| FCBP@2004-01-02 |  | 1.341% | 110.4% | 35 |
| CHRS@2014-11-06 | CHRS | -1.186% | -97.6% | 32 |
| SBNY@2004-03-23 |  | 0.806% | 66.4% | 39 |
| SIVB@2004-01-02 |  | -0.800% | -65.9% | 41 |
| NTN@2004-01-02 | BTX | -0.738% | -60.8% | 1 |
| BILL@2019-12-12 | BILL | 0.683% | 56.3% | 72 |
| SI@2019-11-07 | SI | 0.679% | 55.9% | 50 |
| BBBY@2004-01-02 | BBBY | 0.627% | 51.6% | 24 |
| RTP@2020-11-09 | JOBY | 0.583% | 48.0% | 52 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.04263 | 198.9% | -8.4795% | -351.2% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.03386 | 81.7% | 2.7666% | 114.6% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | 0.03507 | -55.0% | -1.9289% | -79.9% |  |
| 2022-01-03 | NTN@2004-01-02 | BTX | -0.09136 | 16.1% | -1.4679% | -60.8% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.02438 | -55.0% | 1.3409% | 55.5% |  |
| 2022-12-29 | CHRS@2014-11-06 | CHRS | -0.07811 | 17.0% | -1.3312% | -55.1% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | 0.01956 | -50.6% | -0.9902% | -41.0% |  |
| 2022-01-03 | VIA.B@2004-01-02 | VIAC | -0.13370 | 6.8% | -0.9126% | -37.8% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | 0.01364 | 66.5% | 0.9065% | 37.5% |  |
| 2023-09-25 | MORF@2019-06-27 | MORF | -0.02340 | -36.9% | 0.8637% | 35.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.00 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **6,378**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
