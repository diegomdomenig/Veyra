# r2_ea5_surp_rev_margin_split__pct_o84vs

EA5 in percent, own-scaled: rz + 0.25 msz (see __pct), held 84 sessions (in practice until the next release), inverse-volatility sizing (plateau of the hold).

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.88 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -27% / 11% / -6% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.87 |
| IC t-stat (Newey-West, 10 lags) | 5.11 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0060 / 5.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.12% / 0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.90 | 0.70 |
| residual Sharpe after momentum and reversal | 0.88 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.72 |
| rank IC x 100 | 0.45 | 0.48 |
| IC t-stat | 5.11 | 5.07 |
| P&L t-stat, gross, unsmoothed | 2.58 | 2.09 |
| Sharpe, gross, best-net half-life | 0.71 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.90 | **0.88** | 0.20 | -0.00 | 0.46 |
| unsmoothed (h0) | 0.90 | 0.88 | 0.20 | -0.00 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.20 | 0.06 | -0.04 | 0.08 | 0.67 | -0.03 | 0.40 | 0.09 | -0.40 | -0.35 | -0.30 | -0.30 | 0.38 | 0.58 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.30 | 0.90 | 0.39% | 0.57% | 4.5% |
| 2 | 0.20 | 0.70 | 0.27% | 0.46% | 3.6% |
| 5 | 0.15 | 0.61 | 0.21% | 0.42% | 3.4% |
| 10 | 0.14 | 0.57 | 0.21% | 0.40% | 3.2% |
| 20 | 0.19 | 0.58 | 0.29% | 0.37% | 2.9% |
| 40 | 0.31 | 0.65 | 0.50% | 0.33% | 2.7% |
| 60 | 0.39 | 0.71 | 0.65% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.41 | 0.39 | 0.39 | 0.38 | 0.38 | 0.37 | 0.37 | 0.38 | 0.38 | 0.39 | 0.39 | 0.38 | 0.37 | 0.37 | 0.37 | 0.37 | 0.37 | 0.38 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.24 | 1.69 | 0.95 | 1.69 | 0.95 | 0.63 | 0.20 |
| 2014 | 0.24 | 1.14 | 0.11 | 1.14 | 0.11 | 1.95 | 1.37 |
| 2015 | 0.86 | 1.86 | 1.26 | 1.86 | 1.26 | 1.77 | 1.42 |
| 2016 | 0.10 | -1.17 | -1.86 | -1.17 | -1.86 | -1.91 | -2.25 |
| 2017 | 0.67 | 2.12 | 1.41 | 2.12 | 1.41 | 2.28 | 1.89 |
| 2018 | 0.61 | 1.19 | 0.51 | 1.19 | 0.51 | 1.12 | 0.73 |
| 2019 | -0.06 | -0.98 | -1.56 | -0.98 | -1.56 | -0.92 | -1.27 |
| 2020 | 0.53 | 1.05 | 0.59 | 1.05 | 0.59 | 0.82 | 0.59 |
| 2021 | 0.73 | 2.14 | 1.51 | 2.14 | 1.51 | 1.99 | 1.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.90

- Top 1% of name-days: -27% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 1.20% against 1.18%).
- Against the market: long side 1.24% a year (Sharpe 0.66), short side -0.09% (Sharpe -0.05; positive = its names lagged the market); long share 108%. Raw: long 7.62%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.26% | 0.47 | 0.23 |
| mid | 31% | 0.36% | 0.56 | 0.27 |
| high | 47% | 0.56% | 0.75 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOBE@2004-01-02 |  | 0.134% | 11.4% | 1157 |
| SONC@2004-01-02 |  | -0.102% | -8.6% | 1329 |
| ESL@2004-01-02 |  | -0.091% | -7.8% | 1269 |
| RHAT@2004-01-02 |  | 0.088% | 7.5% | 1411 |
| PKE@2004-01-02 | PKE | -0.057% | -4.8% | 67 |
| CONN@2004-01-02 | CONN | 0.055% | 4.6% | 1243 |
| IHS@2005-11-11 | INFO | -0.052% | -4.4% | 2070 |
| CAG@2004-01-02 | CAG | -0.045% | -3.8% | 2076 |
| AYI@2004-01-02 | AYI | 0.043% | 3.6% | 2141 |
| BBBY@2004-01-02 | BBBY | -0.040% | -3.4% | 1940 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-27 | RHAT@2004-01-02 | RHT | 0.11306 | 3.6% | 0.4059% | 3.4% |  |
| 2013-06-26 | SONC@2004-01-02 | SONC | -0.15426 | 2.5% | -0.3881% | -3.3% |  |
| 2013-07-05 | SONC@2004-01-02 | SONC | -0.09679 | 4.0% | -0.3840% | -3.3% |  |
| 2013-06-26 | BOBE@2004-01-02 | BOBE | 0.15426 | 2.0% | 0.3010% | 2.6% |  |
| 2013-06-27 | BOBE@2004-01-02 | BOBE | 0.18285 | 1.6% | 0.2949% | 2.5% |  |
| 2013-07-11 | RHAT@2004-01-02 | RHT | 0.05970 | 4.6% | 0.2767% | 2.4% |  |
| 2013-06-26 | RHAT@2004-01-02 | RHT | 0.13536 | 2.0% | 0.2745% | 2.3% |  |
| 2013-07-01 | BOBE@2004-01-02 | BOBE | 0.12279 | 1.9% | 0.2300% | 2.0% |  |
| 2013-07-02 | BOBE@2004-01-02 | BOBE | 0.11637 | 1.9% | 0.2188% | 1.9% |  |
| 2013-07-01 | SONC@2004-01-02 | SONC | -0.12279 | 1.6% | -0.2025% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.40 | 0.77 |

## Trials

Trials in this window, every evaluation counted: **40,574**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
