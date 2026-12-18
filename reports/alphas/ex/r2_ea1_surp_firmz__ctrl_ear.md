# r2_ea1_surp_firmz__ctrl_ear

EA1 consensus-free pair (decision 2): the announcement reaction, close of a-1 to 15:30 of a less the industry, over the 63-session volatility; linear decay over 42 sessions.

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -27% / 14% / -7% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.68 |
| IC t-stat (Newey-West, 10 lags) | 4.32 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 3.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.71 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / -0.28% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.42 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.48 | 0.38 |
| residual Sharpe after momentum and reversal | 0.48 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.48 |
| rank IC x 100 | 0.33 | 0.36 |
| IC t-stat | 4.32 | 4.52 |
| P&L t-stat, gross, unsmoothed | 1.29 | 1.04 |
| Sharpe, gross, best-net half-life | 0.28 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.55 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.48** | 0.16 | -0.06 | 0.20 |
| unsmoothed (h0) | 0.48 | 0.48 | 0.16 | -0.06 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.13 | 0.09 | 0.02 | -0.02 | -0.10 | 0.69 | -0.03 | 0.24 | 0.21 | -0.29 | -0.27 | -0.16 | -0.18 | 0.20 | 0.55 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | 0.48 | -1.21% | 1.77% | 14.0% |
| 2 | -0.75 | 0.15 | -1.20% | 1.19% | 9.4% |
| 5 | -0.64 | 0.08 | -0.97% | 0.84% | 6.6% |
| 10 | -0.49 | 0.09 | -0.73% | 0.62% | 4.9% |
| 20 | -0.33 | 0.14 | -0.52% | 0.49% | 3.9% |
| 40 | -0.15 | 0.24 | -0.26% | 0.42% | 3.4% |
| 60 | -0.07 | 0.28 | -0.13% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.31 | 0.31 | 0.28 | 0.28 | 0.29 | 0.27 | 0.26 | 0.26 | 0.23 | 0.24 | 0.20 | 0.18 | 0.19 | 0.18 | 0.18 | 0.14 | 0.12 | 0.11 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 1.77 | 0.69 | 1.77 | 0.69 | 1.66 | 1.29 |
| 2013 | 0.46 | 1.39 | -0.17 | 1.39 | -0.17 | 0.64 | 0.18 |
| 2014 | 0.31 | 1.89 | 0.45 | 1.89 | 0.45 | 0.86 | 0.41 |
| 2015 | 0.80 | 2.25 | 0.84 | 2.25 | 0.84 | 0.31 | -0.08 |
| 2016 | 0.39 | 1.01 | -0.40 | 1.01 | -0.40 | -0.73 | -1.15 |
| 2017 | 0.40 | 1.00 | -0.61 | 1.00 | -0.61 | 0.57 | 0.20 |
| 2018 | 0.17 | -0.96 | -2.16 | -0.96 | -2.16 | 0.90 | 0.54 |
| 2019 | 0.11 | -0.85 | -2.02 | -0.85 | -2.02 | -1.32 | -1.66 |
| 2020 | 0.21 | -1.12 | -1.99 | -1.12 | -1.99 | -0.66 | -0.92 |
| 2021 | 0.40 | 0.06 | -0.90 | 0.06 | -0.90 | 1.18 | 0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: -27% of the gross P&L (14% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.84% against 0.81%).
- Against the market: long side 0.78% a year (Sharpe 0.52), short side 0.03% (Sharpe 0.02; positive = its names lagged the market); long share 96%. Raw: long 8.65%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.07% | 0.07 | 0.31 |
| mid | 10% | 0.08% | 0.09 | 0.33 |
| high | 81% | 0.66% | 0.66 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | 0.096% | 11.8% | 1682 |
| ORCL@2004-01-02 | ORCL | -0.069% | -8.6% | 1688 |
| AYI@2004-01-02 | AYI | 0.063% | 7.8% | 1680 |
| CMN@2004-01-02 |  | 0.058% | 7.2% | 1599 |
| RHAT@2004-01-02 |  | -0.055% | -6.7% | 1281 |
| FCEL@2004-01-02 | FCEL | 0.053% | 6.6% | 165 |
| JBL@2004-01-02 | JBL | -0.053% | -6.5% | 1684 |
| KMX@2004-01-02 | KMX | -0.052% | -6.5% | 1674 |
| HB@2004-01-02 |  | -0.052% | -6.4% | 1676 |
| CAMP@2004-01-02 | CAMP | -0.046% | -5.6% | 1049 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.00869 | -36.9% | 0.3205% | 4.0% |  |
| 2012-01-17 | KGC@2004-01-02 | KGC | 0.01661 | -18.8% | -0.3126% | -3.9% |  |
| 2012-01-09 | CFN@2009-09-01 | CFN | -0.03509 | -8.6% | 0.3030% | 3.7% |  |
| 2012-01-18 | ADSK@2004-01-02 | ADSK | 0.04342 | 6.8% | 0.2943% | 3.6% |  |
| 2012-01-18 | APOL@2004-01-02 | APOL | 0.04569 | -6.4% | -0.2906% | -3.6% |  |
| 2021-01-27 | PETS@2004-01-23 | PETS | -0.00807 | 33.6% | -0.2716% | -3.4% |  |
| 2012-01-18 | MU@2004-01-02 | MU | 0.03768 | 6.8% | 0.2579% | 3.2% |  |
| 2012-01-03 | MU@2004-01-02 | MU | 0.03299 | 7.4% | 0.2439% | 3.0% |  |
| 2012-01-05 | TTWO@2004-01-02 | TTWO | 0.04742 | 4.7% | 0.2235% | 2.8% |  |
| 2012-01-10 | AYI@2004-01-02 | AYI | 0.04051 | 5.4% | 0.2197% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.33 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **12,812**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
