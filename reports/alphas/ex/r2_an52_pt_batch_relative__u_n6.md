# r2_an52_pt_batch_relative__u_n6

As u with batches of at least 6 companies.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 18% / 21% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.89 |
| IC t-stat (Newey-West, 10 lags) | 2.77 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0063 / 3.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.50 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | 2.46% |
| daily turnover | 12.8% |
| cost-model cost a year | 6.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 3.52% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.78 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.81 | 0.78 |
| residual Sharpe after momentum and reversal | 0.72 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.87 |
| rank IC x 100 | 0.12 | 0.12 |
| IC t-stat | 2.77 | 2.64 |
| P&L t-stat, gross, unsmoothed | 2.50 | 2.39 |
| Sharpe, gross, best-net half-life | 0.81 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.51 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.81 | **0.72** | 0.03 | 0.15 | 0.01 |
| unsmoothed (h0) | 0.81 | 0.72 | 0.03 | 0.15 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.04 | 0.03 | -0.04 | 0.05 | 0.06 | 0.01 | -0.14 | 0.02 | -0.03 | -0.04 | 0.01 | -0.02 | -0.03 | 0.04 | 0.03 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.46 | 0.81 | 2.46% | 1.61% | 12.8% |
| 2 | 0.40 | 0.69 | 1.98% | 1.20% | 9.6% |
| 5 | 0.27 | 0.54 | 1.24% | 0.97% | 7.7% |
| 10 | 0.20 | 0.45 | 0.82% | 0.77% | 6.1% |
| 20 | 0.12 | 0.36 | 0.42% | 0.59% | 4.7% |
| 40 | 0.10 | 0.34 | 0.30% | 0.45% | 3.5% |
| 60 | 0.06 | 0.30 | 0.16% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.08 | 0.08 | 0.07 | 0.07 | 0.10 | 0.07 | 0.07 | 0.06 | 0.08 | 0.07 | 0.06 | 0.08 | 0.10 | 0.09 | 0.09 | 0.10 | 0.08 | 0.10 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | -0.73 | -1.05 | -0.73 | -1.05 | -0.73 | -1.05 |
| 2013 | 0.16 | 0.92 | 0.36 | 0.92 | 0.36 | 0.92 | 0.36 |
| 2014 | 0.03 | 0.50 | 0.14 | 0.50 | 0.14 | 0.50 | 0.14 |
| 2015 | 0.06 | 2.29 | 1.97 | 2.29 | 1.97 | 2.29 | 1.97 |
| 2016 | 0.04 | 0.14 | -0.18 | 0.14 | -0.18 | 0.14 | -0.18 |
| 2017 | 0.14 | 0.84 | 0.65 | 0.84 | 0.65 | 0.84 | 0.65 |
| 2018 | -0.17 | 0.36 | -0.26 | 0.36 | -0.26 | 0.36 | -0.26 |
| 2019 | 0.14 | 1.26 | 0.72 | 1.26 | 0.72 | 1.26 | 0.72 |
| 2020 | 0.42 | 1.43 | 0.99 | 1.43 | 0.99 | 1.43 | 0.99 |
| 2021 | 0.36 | 2.74 | 2.11 | 2.74 | 2.11 | 2.74 | 2.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.81

- Top 1% of name-days: 49% of the gross P&L (18% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 4.00% against 4.32%).
- Against the market: long side 0.81% a year (Sharpe 0.15), short side 3.52% (Sharpe 0.69; positive = its names lagged the market); long share 19%. Raw: long 8.15%, short -3.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.48% | 0.44 | 0.09 |
| mid | 51% | 2.19% | 0.72 | 0.25 |
| high | 15% | 0.65% | 0.18 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.926% | 21.5% | 318 |
| WLL@2004-01-02 | WLL | -0.610% | -14.1% | 985 |
| VRX@2004-01-02 | BHC | 0.374% | 8.7% | 336 |
| AMLN@2004-01-02 | AMLN | -0.355% | -8.2% | 81 |
| HPQ@2004-01-02 | HPQ | 0.320% | 7.4% | 500 |
| VVUS@2004-01-02 | VVUS | -0.278% | -6.4% | 42 |
| LPI@2011-12-15 | LPI | 0.261% | 6.0% | 380 |
| PTCT@2013-06-20 | PTCT | 0.259% | 6.0% | 168 |
| RIG@2004-01-02 | RIG | 0.248% | 5.8% | 539 |
| ENDP@2004-01-02 | ENDP | -0.222% | -5.1% | 333 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.07044 | 119.6% | 8.4249% | 19.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.03655 | 77.5% | -2.8338% | -6.6% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | -0.05612 | -48.7% | 2.7331% | 6.3% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.04107 | 54.5% | -2.2364% | -5.2% |  |
| 2014-08-04 | NE@2004-01-02 | NE | 0.15258 | -13.1% | -2.0029% | -4.6% |  |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | -0.03098 | -61.6% | 1.9098% | 4.4% |  |
| 2017-05-02 | THC@2004-01-02 | THC | 0.07724 | 21.6% | 1.6655% | 3.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01821 | 87.0% | -1.5842% | -3.7% |  |
| 2015-10-23 | HZNP@2011-07-28 | HZNP | 0.05010 | 30.0% | 1.5046% | 3.5% |  |
| 2015-12-07 | BLUE@2013-06-19 | BLUE | 0.03734 | -37.5% | -1.4018% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.18 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **93,221**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
