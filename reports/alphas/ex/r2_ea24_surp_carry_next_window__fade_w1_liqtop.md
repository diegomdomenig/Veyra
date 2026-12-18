# r2_ea24_surp_carry_next_window__fade_w1_liqtop

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; minus EA1's SZ in W(1), most liquid fifth (63-session dollar volume rank through t-1).

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.25 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 15% / 100% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 0.92 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0020 / 0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.84 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -1.03% |
| daily turnover | 15.1% |
| cost-model cost a year | 4.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.27% / 1.23% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 28% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.38.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.27 | 0.56 |
| residual Sharpe after momentum and reversal | 0.31 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.55 |
| rank IC x 100 | 0.08 | 0.14 |
| IC t-stat | 0.92 | 2.14 |
| P&L t-stat, gross, unsmoothed | 0.84 | 1.85 |
| Sharpe, gross, best-net half-life | 0.21 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | 0.19 |
| best-net half-life | 2 | 0 |
| style R² | 0.02 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.27 | **0.31** | -0.06 | -0.05 | 0.00 |
| unsmoothed (h0) | 0.27 | 0.31 | -0.06 | -0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | -0.02 | 0.03 | -0.00 | -0.04 | -0.07 | 0.01 | 0.03 | -0.00 | 0.02 | 0.04 | -0.01 | -0.02 | -0.04 | 0.02 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.27 | -1.79% | 3.34% | 26.5% |
| 2 | -0.22 | 0.21 | -1.03% | 1.90% | 15.1% |
| 5 | -0.33 | 0.08 | -1.22% | 1.41% | 11.2% |
| 10 | -0.61 | -0.20 | -2.16% | 1.30% | 10.3% |
| 20 | -0.70 | -0.35 | -1.85% | 0.72% | 5.7% |
| 40 | -0.71 | -0.46 | -1.55% | 0.35% | 2.8% |
| 60 | -0.73 | -0.48 | -1.55% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.12 | -0.03 | -0.06 | -0.24 | -0.08 | -0.04 | 0.07 | 0.01 | 0.02 | -0.08 | 0.09 | -0.12 | -0.07 | -0.08 | -0.16 | -0.13 | -0.05 | -0.09 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.77 | 2.28 | 2.04 | 2.28 | 2.04 | 2.26 | 2.04 |
| 2014 | -0.15 | 0.57 | -0.19 | 0.57 | -0.19 | -0.17 | -0.72 |
| 2015 | 0.05 | -0.56 | -1.43 | -0.56 | -1.43 | -1.31 | -1.82 |
| 2016 | 0.48 | 1.90 | 1.43 | 1.90 | 1.43 | 1.10 | 0.65 |
| 2017 | -0.09 | 0.54 | -0.12 | 0.54 | -0.12 | -0.07 | -0.68 |
| 2018 | 0.19 | 0.47 | -0.11 | 0.47 | -0.11 | 1.11 | 0.62 |
| 2019 | -0.12 | -1.25 | -1.76 | -1.25 | -1.76 | -0.71 | -1.08 |
| 2020 | 0.08 | -0.70 | -1.33 | -0.70 | -1.33 | 1.50 | 1.10 |
| 2021 | -0.07 | -0.30 | -0.99 | -0.30 | -0.99 | -1.03 | -1.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.27

- Top 1% of name-days: 30% of the gross P&L (15% of the absolute contributions); top 10 names: 100%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 1.48% against 1.60%).
- Against the market: long side 1.06% a year (Sharpe 0.24), short side 0.56% (Sharpe 0.11; positive = its names lagged the market); long share 65%. Raw: long 3.45%, short -1.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 0% | 0.00% | n/a | 0.00 |
| high | 100% | 1.60% | 0.27 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWLO@2016-06-23 | TWLO | -0.581% | -36.2% | 35 |
| MELI@2007-08-10 | MELI | 0.524% | 32.7% | 54 |
| TRIP@2011-12-21 | TRIP | 0.469% | 29.2% | 57 |
| LNKD@2011-05-19 | LNKD | 0.426% | 26.6% | 29 |
| TWTR@2013-11-07 | TWTR | 0.396% | 24.7% | 60 |
| MRO@2004-01-02 | MRO | 0.337% | 21.0% | 81 |
| ANET@2014-06-06 | ANET | 0.319% | 19.9% | 32 |
| XEC@2004-01-02 | XEC | 0.315% | 19.7% | 40 |
| TTD@2016-09-21 | TTD | -0.307% | -19.2% | 17 |
| BIIB@2004-01-02 | BIIB | -0.301% | -18.8% | 62 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-02-05 | LNKD@2011-05-19 | LNKD | -0.11809 | -43.6% | 5.1526% | 32.2% |  |
| 2018-11-07 | TWLO@2016-06-23 | TWLO | -0.11235 | 35.4% | -3.9819% | -24.9% |  |
| 2018-02-16 | ANET@2014-06-06 | ANET | -0.14300 | -19.0% | 2.7151% | 17.0% |  |
| 2019-02-27 | MELI@2007-08-10 | MELI | 0.12563 | 20.9% | 2.6245% | 16.4% |  |
| 2017-02-10 | ATVI@2004-01-02 | ATVI | -0.12806 | 18.9% | -2.4175% | -15.1% |  |
| 2016-08-09 | ENDP@2004-01-02 | ENDP | -0.10526 | 21.8% | -2.2973% | -14.3% |  |
| 2019-02-22 | TTD@2016-09-21 | TTD | -0.07008 | 31.4% | -2.1999% | -13.7% |  |
| 2020-04-17 | CFG@2014-09-24 | CFG | -0.12910 | 15.6% | -2.0128% | -12.6% |  |
| 2018-02-22 | WLL@2004-01-02 | WLL | -0.07760 | 25.2% | -1.9563% | -12.2% |  |
| 2020-08-07 | AYX@2017-03-24 | AYX | 0.06668 | -28.2% | -1.8789% | -11.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | 0.12 |

## Trials

Trials in this window, every evaluation counted: **62,876**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
