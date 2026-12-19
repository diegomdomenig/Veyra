# r2_an57_bk_skill_rc__vol_side

As main with the volatility-scaled skill measured separately per side.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.58 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -20% / 13% / 20% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.91 |
| IC t-stat (Newey-West, 10 lags) | 2.87 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 3.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.09 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 7.8% |
| cost-model cost a year | 2.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / -0.03% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.56 |
| residual Sharpe after momentum and reversal | 0.58 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.66 |
| rank IC x 100 | 0.13 | 0.19 |
| IC t-stat | 2.87 | 4.02 |
| P&L t-stat, gross, unsmoothed | 2.09 | 1.81 |
| Sharpe, gross, best-net half-life | 0.44 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.10 |
| best-net half-life | 5 | 2 |
| style R² | 0.10 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.58** | 0.11 | -0.01 | 0.04 |
| unsmoothed (h0) | 0.64 | 0.58 | 0.11 | -0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.07 | 0.09 | -0.01 | 0.04 | -0.08 | 0.24 | -0.10 | 0.10 | -0.02 | -0.09 | -0.09 | -0.06 | -0.08 | 0.05 | 0.10 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.64 | -0.37% | 1.75% | 13.9% |
| 2 | -0.12 | 0.49 | -0.29% | 1.23% | 9.7% |
| 5 | -0.10 | 0.44 | -0.22% | 0.98% | 7.8% |
| 10 | -0.15 | 0.34 | -0.31% | 0.78% | 6.2% |
| 20 | -0.18 | 0.26 | -0.35% | 0.60% | 4.8% |
| 40 | -0.16 | 0.25 | -0.28% | 0.46% | 3.7% |
| 60 | -0.15 | 0.24 | -0.25% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.11 | 0.11 | 0.13 | 0.13 | 0.11 | 0.11 | 0.13 | 0.15 | 0.15 | 0.16 | 0.14 | 0.13 | 0.09 | 0.07 | 0.07 | 0.08 | 0.07 | 0.08 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 1.68 | 0.90 | 1.68 | 0.90 | 1.42 | 0.89 |
| 2013 | 0.25 | 2.54 | 1.58 | 2.54 | 1.58 | 2.23 | 1.55 |
| 2014 | 0.10 | 0.84 | -0.10 | 0.84 | -0.10 | 0.85 | 0.21 |
| 2015 | 0.17 | 2.82 | 1.95 | 2.82 | 1.95 | 1.36 | 0.80 |
| 2016 | 0.26 | 0.06 | -0.75 | 0.06 | -0.75 | -0.40 | -0.93 |
| 2017 | 0.17 | -0.05 | -0.94 | -0.05 | -0.94 | -0.23 | -0.84 |
| 2018 | -0.19 | -1.62 | -2.48 | -1.62 | -2.48 | -0.70 | -1.31 |
| 2019 | 0.06 | -0.08 | -0.84 | -0.08 | -0.84 | -0.08 | -0.62 |
| 2020 | 0.10 | 0.47 | -0.15 | 0.47 | -0.15 | -0.21 | -0.63 |
| 2021 | 0.24 | 0.31 | -0.32 | 0.31 | -0.32 | 0.75 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: -20% of the gross P&L (13% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.77% against 1.63%).
- Against the market: long side 1.55% a year (Sharpe 0.78), short side 0.08% (Sharpe 0.03; positive = its names lagged the market); long share 95%. Raw: long 9.43%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.87% | 0.74 | 0.16 |
| mid | 37% | 0.60% | 0.38 | 0.31 |
| high | 9% | 0.15% | 0.08 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SEDG@2015-03-26 | SEDG | -0.110% | -6.7% | 540 |
| APA@2004-01-02 | APA | -0.107% | -6.6% | 792 |
| XEC@2004-01-02 | XEC | 0.102% | 6.3% | 1121 |
| FOLD@2007-05-31 | FOLD | 0.100% | 6.2% | 288 |
| PLUG@2004-01-02 | PLUG | 0.096% | 5.9% | 214 |
| TWTR@2013-11-07 | TWTR | 0.086% | 5.3% | 1053 |
| DK@2006-05-04 | DK | -0.084% | -5.2% | 1031 |
| VRX@2004-01-02 | BHC | 0.082% | 5.1% | 514 |
| ANF@2004-01-02 | ANF | 0.080% | 4.9% | 920 |
| NFLX@2004-01-02 | NFLX | 0.077% | 4.7% | 1141 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00599 | 106.0% | 0.6345% | 3.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00720 | 85.8% | -0.6183% | -3.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00668 | 87.0% | -0.5809% | -3.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00616 | 74.1% | 0.4566% | 2.8% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | -0.01582 | 28.7% | -0.4539% | -2.8% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.00771 | -53.5% | 0.4130% | 2.5% |  |
| 2012-04-27 | MDRX@2004-01-02 | MDRX | -0.01155 | -35.7% | 0.4125% | 2.5% |  |
| 2014-12-09 | GDP@2004-01-02 | GDP | -0.00998 | 38.2% | -0.3812% | -2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00280 | 134.8% | -0.3774% | -2.3% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.00822 | 45.5% | 0.3744% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.09 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **93,837**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
