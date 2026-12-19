# r2_an78_sr_defended_drop__w5

As main with the response window d .. d+5, DECAY from d+6.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.06** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.02 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.06 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -142% / 47% / 317% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.52 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / -0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.41.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.08 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.05 | 0.02 |
| residual Sharpe after momentum and reversal | 0.02 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | -0.03 |
| rank IC x 100 | 0.02 | 0.03 |
| IC t-stat | 0.52 | 0.69 |
| P&L t-stat, gross, unsmoothed | 0.16 | 0.06 |
| Sharpe, gross, best-net half-life | 0.01 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.27 |
| best-net half-life | 60 | 2 |
| style R² | 0.32 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.06 | **0.02** | 0.20 | -0.04 | 0.02 |
| unsmoothed (h0) | 0.05 | 0.01 | 0.20 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.10 | 0.21 | -0.01 | 0.01 | 0.04 | 0.51 | -0.02 | 0.26 | 0.04 | -0.25 | -0.24 | -0.28 | -0.24 | 0.21 | 0.32 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.05 | -3.78% | 3.85% | 30.6% |
| 2 | -0.33 | 0.06 | -2.15% | 2.30% | 18.3% |
| 5 | -0.40 | -0.05 | -2.10% | 1.59% | 12.6% |
| 10 | -0.50 | -0.17 | -2.01% | 1.10% | 8.7% |
| 20 | -0.50 | -0.19 | -1.60% | 0.74% | 5.9% |
| 40 | -0.35 | -0.07 | -0.95% | 0.52% | 4.1% |
| 60 | -0.26 | 0.01 | -0.66% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.06 | 0.03 | 0.05 | 0.05 | 0.02 | 0.02 | -0.00 | -0.02 | -0.03 | -0.01 | -0.01 | -0.04 | -0.03 | -0.04 | -0.01 | -0.07 | -0.03 | -0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | -0.38 | -0.91 | -0.15 | -0.95 | -1.12 | -1.42 |
| 2013 | -0.06 | -0.39 | -0.97 | -0.33 | -1.15 | -0.09 | -0.50 |
| 2014 | 0.14 | 1.04 | 0.83 | 0.93 | 0.59 | 1.63 | 1.32 |
| 2015 | -0.22 | -1.48 | -1.99 | -1.23 | -1.98 | -0.70 | -0.94 |
| 2016 | -0.08 | 1.08 | 0.60 | -0.05 | -0.76 | -0.44 | -0.75 |
| 2017 | -0.21 | -0.68 | -1.12 | -0.80 | -1.44 | 0.91 | 0.62 |
| 2018 | 0.04 | -1.08 | -1.48 | -1.14 | -1.70 | 0.44 | 0.13 |
| 2019 | 0.20 | 0.10 | -0.46 | 0.87 | 0.06 | -0.14 | -0.40 |
| 2020 | 0.25 | 0.15 | -0.21 | 0.30 | -0.27 | -0.10 | -0.33 |
| 2021 | 0.07 | 0.99 | 0.59 | 1.17 | 0.57 | 0.07 | -0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.06

- Top 1% of name-days: -142% of the gross P&L (47% of the absolute contributions); top 10 names: 317%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.34% against 0.40%).
- Against the market: long side 0.87% a year (Sharpe 0.20), short side -0.47% (Sharpe -0.08; positive = its names lagged the market); long share 218%. Raw: long 8.25%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.18% | 0.07 | 0.20 |
| mid | -62% | -0.25% | -0.07 | 0.33 |
| high | 117% | 0.47% | 0.10 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 1.034% | 257.5% | 124 |
| VRX@2004-01-02 | BHC | -0.310% | -77.3% | 1796 |
| MDV@2006-03-15 |  | 0.261% | 64.9% | 922 |
| MDLA@2019-07-19 |  | 0.231% | 57.5% | 286 |
| PBYI@2012-10-19 | PBYI | -0.221% | -55.0% | 1523 |
| PI@2016-07-21 | PI | 0.212% | 52.9% | 791 |
| TK@2004-01-02 | TK | 0.208% | 51.9% | 832 |
| FPTB@2004-01-02 | BANC | 0.174% | 43.4% | 922 |
| CIEN@2004-01-02 | CIEN | -0.165% | -41.2% | 2030 |
| WORK@2019-06-20 |  | -0.150% | -37.3% | 219 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.09645 | -92.8% | 8.9466% | 223.1% | yes |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.09753 | 51.2% | -4.9986% | -124.7% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.06479 | -51.9% | 3.3597% | 83.8% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.09234 | 35.7% | -3.2972% | -82.2% |  |
| 2014-10-10 | SOLR@2008-07-24 | GTAT | -0.07478 | -37.2% | 2.7825% | 69.4% |  |
| 2018-07-24 | NVRO@2014-11-06 | NVRO | -0.09232 | -26.3% | 2.4281% | 60.6% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.04688 | -44.4% | 2.0836% | 52.0% |  |
| 2021-01-14 | MSTR@2004-01-02 | MSTR | 0.08717 | 21.5% | 1.8758% | 46.8% |  |
| 2021-08-05 | ITRI@2004-01-02 | ITRI | 0.05524 | -26.4% | -1.4605% | -36.4% |  |
| 2014-10-09 | SOLR@2008-07-24 | GTAT | -0.07864 | 17.3% | -1.3583% | -33.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: 469% of the gross P&L (16% of the absolute contributions); top 10 names: 507%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.34% against 0.31%).
- Against the market: long side -0.29% a year (Sharpe -0.06), short side 0.60% (Sharpe 0.10; positive = its names lagged the market); long share -93%. Raw: long 7.19%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 160% | 0.50% | 0.16 | 0.20 |
| mid | -179% | -0.56% | -0.14 | 0.33 |
| high | 119% | 0.37% | 0.07 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.851% | 272.0% | 47 |
| TK@2004-01-02 | TK | 0.254% | 81.1% | 63 |
| MDV@2006-03-15 | MDVN | 0.242% | 77.4% | 84 |
| MSTR@2004-01-02 | MSTR | 0.237% | 75.8% | 109 |
| PI@2016-07-21 | PI | 0.230% | 73.6% | 116 |
| INSM@2004-01-02 | INSM | -0.215% | -68.6% | 84 |
| PBYI@2012-10-19 | PBYI | -0.190% | -60.7% | 190 |
| VRX@2004-01-02 | BHC | -0.190% | -60.7% | 253 |
| FPTB@2004-01-02 | BANC | 0.185% | 59.1% | 135 |
| CIR@2004-01-02 | CIR | 0.183% | 58.5% | 155 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.10204 | -92.8% | 9.4651% | 302.7% | yes |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.10389 | 51.2% | -5.3243% | -170.3% |  |
| 2018-07-24 | NVRO@2014-11-06 | NVRO | -0.13208 | -26.3% | 3.4738% | 111.1% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.07806 | 35.7% | -2.7872% | -89.1% |  |
| 2014-10-10 | SOLR@2008-07-24 | GTAT | -0.06335 | -37.2% | 2.3573% | 75.4% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.04406 | -51.9% | 2.2848% | 73.1% |  |
| 2021-01-14 | MSTR@2004-01-02 | MSTR | 0.09055 | 21.5% | 1.9486% | 62.3% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.04291 | -44.4% | 1.9070% | 61.0% |  |
| 2021-04-21 | THLD@2005-02-04 | MTEM | 0.19483 | 9.5% | 1.8601% | 59.5% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.04367 | -40.7% | 1.7760% | 56.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.09 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **93,907**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
