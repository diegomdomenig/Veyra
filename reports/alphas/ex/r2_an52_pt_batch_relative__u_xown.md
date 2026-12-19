# r2_an52_pt_batch_relative__u_xown

As u with the stock's own 42-session log return through t-1 regressed out per session over the live names.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 17% / 13% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.71 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 3.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | 1.24% |
| daily turnover | 12.9% |
| cost-model cost a year | 5.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.59% / 1.53% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.91 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.78 | 0.91 |
| residual Sharpe after momentum and reversal | 0.67 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.99 |
| rank IC x 100 | 0.12 | 0.14 |
| IC t-stat | 2.71 | 3.16 |
| P&L t-stat, gross, unsmoothed | 2.32 | 2.68 |
| Sharpe, gross, best-net half-life | 0.78 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.51 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.78 | **0.67** | 0.04 | 0.13 | 0.02 |
| unsmoothed (h0) | 0.78 | 0.67 | 0.04 | 0.13 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | 0.03 | -0.05 | 0.05 | 0.05 | 0.03 | -0.15 | 0.02 | -0.04 | -0.06 | -0.01 | -0.03 | -0.05 | 0.03 | 0.03 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.31 | 0.78 | 1.24% | 1.62% | 12.9% |
| 2 | 0.19 | 0.56 | 0.72% | 1.17% | 9.3% |
| 5 | 0.07 | 0.42 | 0.26% | 0.94% | 7.5% |
| 10 | 0.00 | 0.33 | 0.00% | 0.75% | 6.0% |
| 20 | 0.02 | 0.33 | 0.06% | 0.57% | 4.5% |
| 40 | 0.02 | 0.33 | 0.05% | 0.43% | 3.4% |
| 60 | 0.00 | 0.30 | 0.00% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.09 | 0.08 | 0.10 | 0.08 | 0.11 | 0.10 | 0.09 | 0.09 | 0.12 | 0.11 | 0.08 | 0.07 | 0.09 | 0.10 | 0.10 | 0.09 | 0.07 | 0.08 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.15 | -0.31 | 0.15 | -0.31 | 0.15 | -0.31 |
| 2013 | -0.07 | 0.35 | -0.40 | 0.35 | -0.40 | 0.35 | -0.40 |
| 2014 | 0.03 | 0.36 | -0.21 | 0.36 | -0.21 | 0.36 | -0.21 |
| 2015 | 0.23 | 1.91 | 1.48 | 1.91 | 1.48 | 1.91 | 1.48 |
| 2016 | 0.11 | 0.00 | -0.49 | 0.00 | -0.49 | 0.00 | -0.49 |
| 2017 | 0.16 | 0.94 | 0.68 | 0.94 | 0.68 | 0.94 | 0.68 |
| 2018 | -0.31 | -0.37 | -1.09 | -0.37 | -1.09 | -0.37 | -1.09 |
| 2019 | 0.22 | 1.73 | 1.04 | 1.73 | 1.04 | 1.73 | 1.04 |
| 2020 | 0.46 | 1.21 | 0.73 | 1.21 | 0.73 | 1.21 | 0.73 |
| 2021 | 0.17 | 1.74 | 1.09 | 1.74 | 1.09 | 1.74 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.78

- Top 1% of name-days: 34% of the gross P&L (17% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.91% against 3.11%).
- Against the market: long side 1.59% a year (Sharpe 0.38), short side 1.53% (Sharpe 0.41; positive = its names lagged the market); long share 51%. Raw: long 9.47%, short -6.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.41% | 0.58 | 0.09 |
| mid | 43% | 1.35% | 0.59 | 0.26 |
| high | 11% | 0.35% | 0.13 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.710% | 22.8% | 361 |
| WLL@2004-01-02 | WLL | -0.484% | -15.5% | 1100 |
| VRX@2004-01-02 | BHC | 0.363% | 11.7% | 599 |
| LPI@2011-12-15 | LPI | 0.233% | 7.5% | 472 |
| KMRT@2004-01-02 | SHLD | -0.229% | -7.4% | 42 |
| AMLN@2004-01-02 | AMLN | -0.227% | -7.3% | 81 |
| HPQ@2004-01-02 | HPQ | 0.214% | 6.9% | 715 |
| RIG@2004-01-02 | RIG | 0.201% | 6.4% | 784 |
| VVUS@2004-01-02 | VVUS | -0.197% | -6.3% | 190 |
| BLUE@2013-06-19 | BLUE | -0.175% | -5.6% | 591 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.05070 | 119.6% | 6.0648% | 19.5% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | -0.03840 | -48.7% | 1.8701% | 6.0% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02358 | 77.5% | -1.8280% | -5.9% |  |
| 2015-12-07 | BLUE@2013-06-19 | BLUE | 0.03448 | -37.5% | -1.2946% | -4.2% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.02058 | 54.5% | -1.1205% | -3.6% |  |
| 2015-10-23 | HZNP@2011-07-28 | HZNP | 0.03409 | 30.0% | 1.0236% | 3.3% |  |
| 2017-05-02 | THC@2004-01-02 | THC | 0.04713 | 21.6% | 1.0163% | 3.3% |  |
| 2012-02-08 | ONE@2010-06-17 | ONE | 0.05812 | -15.5% | -0.8999% | -2.9% |  |
| 2015-11-06 | HZNP@2011-07-28 | HZNP | 0.04049 | 21.7% | 0.8774% | 2.8% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.01627 | -50.7% | -0.8253% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.14 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **93,277**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
