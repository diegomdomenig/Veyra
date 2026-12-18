# r2_xs23_ea_surprise_x_cgo__xlt_cgo_o50vs

Control: OW38's main score alone on the own-scale release names; held flat from a to a+50 (51 sessions: the drift window the event study shows), inverse-volatility sizing.

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.95 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 15% / 17% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.16 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.91 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.97 | 0.74 |
| residual Sharpe after momentum and reversal | 0.95 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.74 |
| rank IC x 100 | 0.13 | 0.29 |
| IC t-stat | 2.16 | 3.61 |
| P&L t-stat, gross, unsmoothed | 2.91 | 2.22 |
| Sharpe, gross, best-net half-life | 0.77 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.28 |
| best-net half-life | 40 | 20 |
| style R² | 0.12 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.97 | **0.95** | 0.03 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.97 | 0.95 | 0.03 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | -0.08 | 0.07 | -0.03 | -0.17 | 0.12 | 0.04 | 0.13 | 0.07 | -0.23 | -0.14 | 0.00 | -0.09 | 0.01 | 0.12 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.97 | -0.15% | 1.32% | 10.5% |
| 2 | 0.03 | 0.83 | 0.04% | 0.85% | 6.8% |
| 5 | 0.12 | 0.74 | 0.16% | 0.60% | 4.7% |
| 10 | 0.25 | 0.77 | 0.33% | 0.45% | 3.6% |
| 20 | 0.33 | 0.79 | 0.43% | 0.37% | 2.9% |
| 40 | 0.34 | 0.77 | 0.43% | 0.33% | 2.6% |
| 60 | 0.31 | 0.74 | 0.39% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.12 | 0.12 | 0.13 | 0.11 | 0.09 | 0.10 | 0.12 | 0.14 | 0.15 | 0.16 | 0.14 | 0.15 | 0.14 | 0.14 | 0.14 | 0.13 | 0.14 | 0.15 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.07 | -0.26 | -0.99 | -0.26 | -0.99 | -1.23 | -1.58 |
| 2014 | 0.08 | 2.51 | 0.94 | 2.51 | 0.94 | 2.34 | 1.74 |
| 2015 | 0.38 | 2.04 | 0.63 | 2.04 | 0.63 | 1.46 | 0.89 |
| 2016 | 0.08 | 1.90 | 0.61 | 1.90 | 0.61 | 1.18 | 0.71 |
| 2017 | 0.04 | 0.46 | -1.07 | 0.46 | -1.07 | 1.38 | 0.78 |
| 2018 | 0.12 | 0.41 | -0.97 | 0.41 | -0.97 | 0.34 | -0.19 |
| 2019 | 0.08 | 0.55 | -0.70 | 0.55 | -0.70 | 1.61 | 1.12 |
| 2020 | 0.07 | 0.38 | -0.56 | 0.38 | -0.56 | -0.13 | -0.54 |
| 2021 | 0.34 | 1.88 | 1.03 | 1.88 | 1.03 | 1.83 | 1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.97

- Top 1% of name-days: 7% of the gross P&L (15% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.29% against 1.39%).
- Against the market: long side 1.14% a year (Sharpe 0.91), short side 0.26% (Sharpe 0.19; positive = its names lagged the market); long share 82%. Raw: long 7.36%, short -5.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.31% | 0.33 | 0.27 |
| mid | 56% | 0.77% | 0.89 | 0.28 |
| high | 22% | 0.30% | 0.33 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.127% | 9.2% | 1419 |
| ALOG@2004-01-02 |  | -0.085% | -6.1% | 1038 |
| HPQ@2004-01-02 | HPQ | -0.055% | -4.0% | 1708 |
| BKS@2004-01-02 | BKS | 0.055% | 3.9% | 999 |
| SM@2004-01-02 | SM | 0.054% | 3.9% | 1487 |
| ADS@2004-01-02 | ADS | 0.051% | 3.7% | 1671 |
| X@2004-01-02 | X | 0.048% | 3.5% | 1726 |
| ARIA@2004-01-02 | ARIA | 0.044% | 3.2% | 662 |
| FNSR@2004-01-02 |  | -0.044% | -3.1% | 1293 |
| SNX@2004-01-02 | SNX | 0.042% | 3.1% | 1678 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-20 | MOV@2004-01-02 | MOV | -0.10371 | -5.1% | 0.5329% | 3.8% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | 0.04718 | -11.2% | -0.5282% | -3.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00384 | 134.8% | 0.5183% | 3.7% |  |
| 2013-07-17 | AVAV@2007-01-23 | AVAV | -0.03007 | 14.1% | -0.4252% | -3.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00412 | 92.7% | 0.3815% | 2.8% |  |
| 2013-06-12 | MOV@2004-01-02 | MOV | -0.14502 | -2.4% | 0.3490% | 2.5% |  |
| 2013-06-27 | MOV@2004-01-02 | MOV | -0.05346 | 6.1% | -0.3262% | -2.4% |  |
| 2013-06-11 | ALOG@2004-01-02 | ALOG | 0.18130 | -1.8% | -0.3239% | -2.3% |  |
| 2013-06-10 | CIEN@2004-01-02 | CIEN | 0.14689 | 2.1% | 0.3124% | 2.3% |  |
| 2013-07-01 | BKS@2004-01-02 | BKS | 0.03420 | 9.0% | 0.3064% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.16 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **60,328**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
