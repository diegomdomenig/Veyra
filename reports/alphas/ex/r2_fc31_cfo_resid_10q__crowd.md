# r2_fc31_cfo_resid_10q__crowd

The main where at least 40 universe names' 10-Qs became usable on the same session as the name's own (crowded days); other names neutral.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.96 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 19% / 0% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 3.04 |
| IC t-stat (Newey-West, 10 lags) | 6.17 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0087 / 4.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.81 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.81 |
| residual Sharpe after momentum and reversal | 0.89 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.84 |
| rank IC x 100 | 0.44 | 0.43 |
| IC t-stat | 6.17 | 6.01 |
| P&L t-stat, gross, unsmoothed | 2.86 | 2.57 |
| Sharpe, gross, best-net half-life | 0.45 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.89** | 0.06 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.93 | 0.89 | 0.06 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.04 | -0.02 | -0.00 | 0.00 | -0.11 | 0.26 | 0.04 | 0.07 | 0.03 | -0.07 | -0.11 | 0.03 | -0.08 | 0.13 | 0.11 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | 0.93 | -0.89% | 2.33% | 18.5% |
| 2 | -0.29 | 0.84 | -0.43% | 1.55% | 12.3% |
| 5 | -0.23 | 0.80 | -0.34% | 1.38% | 10.9% |
| 10 | -0.46 | 0.44 | -0.70% | 1.16% | 9.2% |
| 20 | -0.10 | 0.45 | -0.14% | 0.49% | 3.9% |
| 40 | -0.01 | 0.45 | -0.02% | 0.39% | 3.1% |
| 60 | 0.02 | 0.45 | 0.03% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.27 | 0.25 | 0.22 | 0.21 | 0.16 | 0.20 | 0.20 | 0.22 | 0.27 | 0.23 | 0.21 | 0.19 | 0.20 | 0.22 | 0.23 | 0.17 | 0.17 | 0.19 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 2.09 | 0.66 | 2.09 | 0.66 | 2.40 | 2.01 |
| 2013 | 0.52 | 1.78 | -0.11 | 1.78 | -0.11 | 1.15 | 0.59 |
| 2014 | 0.66 | 2.20 | 0.20 | 2.20 | 0.20 | 0.56 | 0.02 |
| 2015 | 0.41 | 0.72 | -0.31 | 0.72 | -0.31 | 1.68 | 1.19 |
| 2016 | 0.53 | 0.86 | -0.46 | 0.86 | -0.46 | -0.64 | -1.09 |
| 2017 | 0.80 | 1.84 | -0.07 | 1.84 | -0.07 | 0.58 | 0.19 |
| 2018 | 0.51 | 2.00 | 0.07 | 2.00 | 0.07 | 1.83 | 1.39 |
| 2019 | 0.29 | 0.25 | -1.51 | 0.25 | -1.51 | -1.16 | -1.60 |
| 2020 | 0.02 | -0.86 | -1.98 | -0.86 | -1.98 | -2.33 | -2.69 |
| 2021 | 0.34 | 0.32 | -1.13 | 0.32 | -1.13 | 1.94 | 1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: 22% of the gross P&L (19% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.59% against 1.56%).
- Against the market: long side 0.70% a year (Sharpe 0.47), short side 0.86% (Sharpe 0.59; positive = its names lagged the market); long share 45%. Raw: long 4.05%, short -2.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.78% | 0.76 | 0.16 |
| mid | 5% | 0.08% | 0.07 | 0.17 |
| high | 45% | 0.71% | 0.73 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRSN@2004-01-02 | VRSN | 0.115% | 7.3% | 720 |
| OMER@2009-10-08 | OMER | -0.112% | -7.2% | 520 |
| ANR@2005-02-15 | ANR | 0.079% | 5.0% | 180 |
| JBL@2004-01-02 | JBL | 0.075% | 4.8% | 20 |
| EFX@2004-01-02 | EFX | -0.070% | -4.5% | 680 |
| OYOG@2004-01-02 | GEOS | 0.070% | 4.5% | 212 |
| ERTS@2004-01-02 | EA | -0.070% | -4.5% | 360 |
| ACXM@2004-01-02 | RAMP | -0.069% | -4.4% | 520 |
| ANAC@2010-11-24 | ANAC | -0.068% | -4.4% | 180 |
| ASPS@2009-08-10 | ASPS | 0.057% | 3.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-04-08 | NLNK@2011-11-11 | NLNK | 0.15716 | 5.3% | 0.8304% | 5.3% |  |
| 2019-02-08 | ERTS@2004-01-02 | EA | -0.04822 | 16.1% | -0.7741% | -5.0% |  |
| 2015-04-15 | NLNK@2011-11-11 | NLNK | 0.15790 | -4.6% | -0.7297% | -4.7% |  |
| 2015-10-26 | ATHN@2007-09-20 | ATHN | -0.08186 | -8.3% | 0.6830% | 4.4% |  |
| 2019-10-28 | ASPS@2009-08-10 | ASPS | -0.08735 | -7.5% | 0.6531% | 4.2% |  |
| 2015-04-02 | OVAS@2013-04-30 | OVAS | -0.04692 | 12.6% | -0.5890% | -3.8% |  |
| 2015-04-07 | OVAS@2013-04-30 | OVAS | -0.04494 | -11.6% | 0.5198% | 3.3% |  |
| 2012-06-11 | ANR@2005-02-15 | ANR | -0.05505 | -9.2% | 0.5080% | 3.3% |  |
| 2015-10-28 | CAB@2004-06-25 | CAB | 0.02852 | 17.5% | 0.4984% | 3.2% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.00640 | 72.9% | -0.4664% | -3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.35 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **74,209**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
