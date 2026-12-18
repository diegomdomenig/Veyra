# r2_ea5_surp_rev_margin_split__pct_o42vs

EA5 in percent, own-scaled: rz + 0.25 msz (see __pct), held 42 sessions, inverse-volatility sizing (plateau of the hold).

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.73 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.81 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -19% / 13% / -19% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 2.04 |
| IC t-stat (Newey-West, 10 lags) | 5.58 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0065 / 5.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / -0.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.62 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.80 | 0.61 |
| residual Sharpe after momentum and reversal | 0.73 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.64 |
| rank IC x 100 | 0.42 | 0.41 |
| IC t-stat | 5.58 | 5.13 |
| P&L t-stat, gross, unsmoothed | 2.47 | 1.94 |
| Sharpe, gross, best-net half-life | 0.74 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **0.73** | 0.20 | -0.01 | 0.36 |
| unsmoothed (h0) | 0.80 | 0.73 | 0.20 | -0.01 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.20 | 0.05 | -0.04 | 0.07 | 0.67 | -0.04 | 0.40 | 0.09 | -0.40 | -0.35 | -0.29 | -0.30 | 0.38 | 0.58 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.80 | -0.72% | 1.68% | 13.4% |
| 2 | -0.20 | 0.75 | -0.27% | 1.06% | 8.4% |
| 5 | 0.03 | 0.75 | 0.04% | 0.73% | 5.8% |
| 10 | 0.16 | 0.70 | 0.21% | 0.52% | 4.2% |
| 20 | 0.22 | 0.66 | 0.32% | 0.42% | 3.3% |
| 40 | 0.33 | 0.69 | 0.51% | 0.36% | 2.8% |
| 60 | 0.40 | 0.74 | 0.66% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.38 | 0.37 | 0.34 | 0.36 | 0.35 | 0.36 | 0.37 | 0.36 | 0.36 | 0.34 | 0.34 | 0.31 | 0.31 | 0.29 | 0.27 | 0.26 | 0.27 | 0.31 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.48 | 2.39 | 1.30 | 2.39 | 1.30 | 0.73 | 0.28 |
| 2014 | 0.30 | 1.71 | -0.43 | 1.71 | -0.43 | 1.76 | 1.15 |
| 2015 | 0.56 | 1.07 | -0.28 | 1.07 | -0.28 | 1.96 | 1.59 |
| 2016 | 0.16 | -0.90 | -2.63 | -0.90 | -2.63 | -1.74 | -2.10 |
| 2017 | 0.54 | 1.04 | -0.65 | 1.04 | -0.65 | 2.28 | 1.87 |
| 2018 | 0.46 | 0.37 | -0.98 | 0.37 | -0.98 | 1.16 | 0.75 |
| 2019 | 0.24 | -0.18 | -1.65 | -0.18 | -1.65 | -0.91 | -1.28 |
| 2020 | 0.43 | 0.96 | 0.02 | 0.96 | 0.02 | 0.80 | 0.57 |
| 2021 | 0.66 | 1.65 | 0.29 | 1.65 | 0.29 | 1.88 | 1.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: -19% of the gross P&L (13% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.19% against 1.18%).
- Against the market: long side 1.02% a year (Sharpe 0.49), short side 0.14% (Sharpe 0.07; positive = its names lagged the market); long share 88%. Raw: long 7.41%, short -6.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.05% | 0.08 | 0.23 |
| mid | 31% | 0.37% | 0.47 | 0.27 |
| high | 64% | 0.76% | 0.84 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOBE@2004-01-02 |  | 0.128% | 10.9% | 773 |
| SONC@2004-01-02 |  | -0.101% | -8.6% | 882 |
| BBBY@2004-01-02 | BBBY | -0.094% | -8.0% | 1200 |
| RHAT@2004-01-02 |  | 0.092% | 7.8% | 949 |
| ESL@2004-01-02 |  | -0.089% | -7.6% | 863 |
| IHS@2005-11-11 | INFO | -0.073% | -6.2% | 1383 |
| CONN@2004-01-02 | CONN | 0.070% | 6.0% | 822 |
| PKE@2004-01-02 | PKE | -0.056% | -4.7% | 43 |
| CAG@2004-01-02 | CAG | -0.053% | -4.5% | 1386 |
| OXM@2004-01-02 | OXM | -0.047% | -4.0% | 1191 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-05 | SONC@2004-01-02 | SONC | -0.10287 | 4.0% | -0.4082% | -3.5% |  |
| 2013-06-27 | RHAT@2004-01-02 | RHT | 0.11306 | 3.6% | 0.4059% | 3.5% |  |
| 2013-06-26 | SONC@2004-01-02 | SONC | -0.15426 | 2.5% | -0.3881% | -3.3% |  |
| 2013-06-26 | BOBE@2004-01-02 | BOBE | 0.15426 | 2.0% | 0.3010% | 2.6% |  |
| 2013-07-11 | RHAT@2004-01-02 | RHT | 0.06410 | 4.6% | 0.2971% | 2.5% |  |
| 2013-06-27 | BOBE@2004-01-02 | BOBE | 0.18285 | 1.6% | 0.2949% | 2.5% |  |
| 2013-06-26 | RHAT@2004-01-02 | RHT | 0.13536 | 2.0% | 0.2745% | 2.3% |  |
| 2013-07-01 | BOBE@2004-01-02 | BOBE | 0.12279 | 1.9% | 0.2300% | 2.0% |  |
| 2013-07-02 | BOBE@2004-01-02 | BOBE | 0.11637 | 1.9% | 0.2188% | 1.9% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | -0.00502 | 43.4% | -0.2180% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.41 | 0.67 |

## Trials

Trials in this window, every evaluation counted: **40,518**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
