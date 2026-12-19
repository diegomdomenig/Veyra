# r2_an52_pt_batch_relative__u_h63

As u, DECAY over 63 sessions.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.57 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.80 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 16% / 2% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.22 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 3.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.23 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 1.00% |
| daily turnover | 8.7% |
| cost-model cost a year | 3.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.36% / 0.99% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.85 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.85 |
| residual Sharpe after momentum and reversal | 0.57 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.92 |
| rank IC x 100 | 0.14 | 0.13 |
| IC t-stat | 3.22 | 3.02 |
| P&L t-stat, gross, unsmoothed | 2.23 | 2.62 |
| Sharpe, gross, best-net half-life | 0.72 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.52 |
| best-net half-life | 0 | 0 |
| style R² | 0.06 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.57** | 0.04 | 0.16 | 0.04 |
| unsmoothed (h0) | 0.72 | 0.57 | 0.04 | 0.16 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.04 | 0.05 | -0.06 | 0.04 | 0.07 | 0.03 | -0.21 | 0.03 | -0.05 | -0.07 | 0.02 | -0.00 | -0.03 | 0.06 | 0.06 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.30 | 0.72 | 1.00% | 1.10% | 8.7% |
| 2 | 0.17 | 0.52 | 0.55% | 0.85% | 6.7% |
| 5 | 0.11 | 0.43 | 0.34% | 0.72% | 5.7% |
| 10 | 0.08 | 0.39 | 0.21% | 0.61% | 4.9% |
| 20 | 0.09 | 0.40 | 0.23% | 0.49% | 3.9% |
| 40 | 0.07 | 0.37 | 0.15% | 0.40% | 3.1% |
| 60 | 0.02 | 0.32 | 0.05% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.11 | 0.12 | 0.12 | 0.12 | 0.11 | 0.10 | 0.10 | 0.11 | 0.12 | 0.10 | 0.09 | 0.09 | 0.10 | 0.10 | 0.09 | 0.09 | 0.09 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.16 | -0.21 | 0.16 | -0.21 | 0.16 | -0.21 |
| 2013 | -0.08 | 0.06 | -0.47 | 0.06 | -0.47 | 0.06 | -0.47 |
| 2014 | 0.09 | 0.77 | 0.27 | 0.77 | 0.27 | 0.77 | 0.27 |
| 2015 | 0.09 | 1.24 | 0.88 | 1.24 | 0.88 | 1.24 | 0.88 |
| 2016 | 0.25 | 0.01 | -0.36 | 0.01 | -0.36 | 0.01 | -0.36 |
| 2017 | 0.21 | 0.70 | 0.39 | 0.70 | 0.39 | 0.70 | 0.39 |
| 2018 | -0.28 | -0.23 | -0.83 | -0.23 | -0.83 | -0.23 | -0.83 |
| 2019 | 0.29 | 1.60 | 1.03 | 1.60 | 1.03 | 1.60 | 1.03 |
| 2020 | 0.45 | 1.25 | 0.88 | 1.25 | 0.88 | 1.25 | 0.88 |
| 2021 | 0.18 | 2.04 | 1.52 | 2.04 | 1.52 | 2.04 | 1.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: 23% of the gross P&L (16% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.35% against 2.34%).
- Against the market: long side 1.36% a year (Sharpe 0.40), short side 0.99% (Sharpe 0.30; positive = its names lagged the market); long share 58%. Raw: long 9.24%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.74% | 0.47 | 0.10 |
| mid | 52% | 1.22% | 0.60 | 0.27 |
| high | 16% | 0.38% | 0.16 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.370% | 15.8% | 500 |
| WLL@2004-01-02 | WLL | -0.352% | -15.0% | 1371 |
| VRX@2004-01-02 | BHC | 0.239% | 10.2% | 872 |
| VVUS@2004-01-02 | VVUS | -0.224% | -9.6% | 237 |
| BLUE@2013-06-19 | BLUE | -0.203% | -8.6% | 816 |
| CIE@2009-12-16 | CIE | 0.202% | 8.6% | 276 |
| LPI@2011-12-15 | LPI | 0.195% | 8.3% | 680 |
| AMLN@2004-01-02 | AMLN | -0.189% | -8.1% | 121 |
| LEAP@2005-06-29 | LEAP | -0.174% | -7.4% | 137 |
| OAS@2010-06-17 | OAS | 0.173% | 7.4% | 906 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.02512 | 119.6% | 3.0049% | 12.8% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02643 | 77.5% | -2.0490% | -8.7% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | -0.02806 | -48.7% | 1.3664% | 5.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01192 | 112.4% | -1.3404% | -5.7% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.01774 | 54.5% | -0.9660% | -4.1% |  |
| 2015-12-07 | BLUE@2013-06-19 | BLUE | 0.02465 | -37.5% | -0.9253% | -4.0% |  |
| 2017-05-02 | THC@2004-01-02 | THC | 0.03908 | 21.6% | 0.8428% | 3.6% |  |
| 2015-10-23 | HZNP@2011-07-28 | HZNP | 0.02533 | 30.0% | 0.7607% | 3.2% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.01404 | -50.7% | -0.7118% | -3.0% |  |
| 2012-02-10 | CIE@2009-12-16 | CIE | 0.02085 | 32.6% | 0.6788% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.22 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **93,193**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
