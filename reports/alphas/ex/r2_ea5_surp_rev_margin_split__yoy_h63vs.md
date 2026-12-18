# r2_ea5_surp_rev_margin_split__yoy_h63vs

EA5 consensus-free pair (decision 2): the same split of the year-on-year EPS change (year-ago quarter in place of the consensus, street basis), z(rev) + 0.25 z(margin), where actual and year-ago EPS and revenue are positive; held 63 sessions, inverse-volatility sizing.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.08 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -208% / 12% / -61% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 1.72 |
| IC t-stat (Newey-West, 10 lags) | 5.10 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0059 / 4.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.84 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / -0.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.10 |
| residual Sharpe after momentum and reversal | -0.08 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.11 |
| rank IC x 100 | 0.52 | 0.51 |
| IC t-stat | 5.10 | 4.62 |
| P&L t-stat, gross, unsmoothed | 0.84 | 0.35 |
| Sharpe, gross, best-net half-life | 0.11 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.28 |
| best-net half-life | 20 | 20 |
| style R² | 0.52 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **-0.08** | 0.30 | 0.03 | 0.51 |
| unsmoothed (h0) | 0.26 | -0.08 | 0.30 | 0.03 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.13 | 0.09 | -0.01 | 0.01 | 0.07 | 0.61 | -0.11 | 0.32 | 0.13 | -0.32 | -0.28 | -0.14 | -0.18 | 0.41 | 0.52 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.26 | -0.50% | 0.76% | 6.0% |
| 2 | -0.25 | 0.15 | -0.48% | 0.53% | 4.2% |
| 5 | -0.23 | 0.13 | -0.44% | 0.46% | 3.6% |
| 10 | -0.22 | 0.12 | -0.42% | 0.41% | 3.3% |
| 20 | -0.21 | 0.11 | -0.40% | 0.37% | 3.0% |
| 40 | -0.22 | 0.08 | -0.43% | 0.34% | 2.7% |
| 60 | -0.25 | 0.05 | -0.48% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.49 | 0.48 | 0.46 | 0.46 | 0.46 | 0.46 | 0.47 | 0.46 | 0.44 | 0.44 | 0.43 | 0.42 | 0.40 | 0.40 | 0.40 | 0.39 | 0.39 | 0.38 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | -1.58 | -1.97 | -1.58 | -1.97 | -1.08 | -1.31 |
| 2013 | 0.55 | 1.04 | 0.05 | 1.04 | 0.05 | -0.07 | -0.63 |
| 2014 | 0.39 | 0.94 | -0.17 | 0.94 | -0.17 | 0.71 | 0.07 |
| 2015 | 1.20 | 1.87 | 1.32 | 1.87 | 1.32 | 1.66 | 1.32 |
| 2016 | -0.09 | -1.93 | -2.47 | -1.93 | -2.47 | -1.66 | -1.99 |
| 2017 | 1.36 | 3.16 | 2.44 | 3.16 | 2.44 | 2.58 | 2.16 |
| 2018 | -0.12 | -0.98 | -1.89 | -0.98 | -1.89 | -1.64 | -2.15 |
| 2019 | 0.40 | 0.49 | -0.27 | 0.49 | -0.27 | 0.27 | -0.20 |
| 2020 | 0.44 | -0.51 | -0.79 | -0.51 | -0.79 | -0.44 | -0.63 |
| 2021 | 0.87 | 2.15 | 1.55 | 2.15 | 1.55 | 1.65 | 1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: -208% of the gross P&L (12% of the absolute contributions); top 10 names: -61%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.52% against 0.49%).
- Against the market: long side 0.31% a year (Sharpe 0.17), short side 0.18% (Sharpe 0.09; positive = its names lagged the market); long share 63%. Raw: long 7.78%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.02% | 0.03 | 0.28 |
| mid | 80% | 0.40% | 0.44 | 0.30 |
| high | 16% | 0.08% | 0.08 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXK@2004-01-02 |  | -0.065% | -13.2% | 935 |
| LLY@2004-01-02 | LLY | -0.064% | -12.9% | 2142 |
| FFIV@2004-01-02 | FFIV | -0.056% | -11.4% | 2284 |
| BLK@2004-01-02 | BLK | 0.048% | 9.8% | 2356 |
| STT@2004-01-02 | STT | -0.046% | -9.4% | 2172 |
| FRC@2010-12-09 | FRC | 0.046% | 9.3% | 2237 |
| ROLL@2005-08-10 | ROLL | -0.043% | -8.8% | 2174 |
| TXN@2004-01-02 | TXN | -0.043% | -8.7% | 2287 |
| PFE@2004-01-02 | PFE | -0.043% | -8.6% | 2283 |
| BK@2004-01-02 | BK | -0.037% | -7.5% | 2295 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-20 | FFIV@2004-01-02 | FFIV | 0.07696 | -6.5% | -0.4981% | -10.1% |  |
| 2012-11-07 | PLXS@2004-01-02 | PLXS | 0.01255 | -26.6% | -0.3344% | -6.8% |  |
| 2012-07-23 | FCS@2004-01-02 | FCS | -0.05159 | -4.6% | 0.2398% | 4.9% |  |
| 2012-07-24 | FFIV@2004-01-02 | FFIV | 0.05119 | -4.4% | -0.2270% | -4.6% |  |
| 2012-08-02 | BMY@2004-01-02 | BMY | -0.02630 | -8.6% | 0.2253% | 4.6% |  |
| 2012-07-25 | BIIB@2004-01-02 | BIIB | 0.06848 | 2.8% | 0.1949% | 3.9% |  |
| 2012-07-20 | BK@2004-01-02 | BK | -0.07510 | -2.4% | 0.1834% | 3.7% |  |
| 2012-09-06 | SNDK@2004-01-02 | SNDK | -0.01957 | 8.4% | -0.1643% | -3.3% |  |
| 2012-08-28 | LXK@2004-01-02 | LXK | -0.01195 | 13.7% | -0.1640% | -3.3% |  |
| 2012-10-18 | GOOG@2004-08-19 | GOOG | 0.02047 | -8.0% | -0.1639% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.57 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **39,496**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
