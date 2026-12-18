# r2_ea71_runup_reversal_into_release__w3

EA71: minus the industry-relative move over the last k sessions over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); k = 3, W(3), regular reporters, JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.12 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.28 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 41% / 95% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.38 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0023 / -0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.43 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -2.82 |
| annual return, net of 5 bps | -1.81% |
| daily turnover | 24.1% |
| cost-model cost a year | 16.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.05% / -0.68% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 46% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.45 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | 0.45 |
| residual Sharpe after momentum and reversal | 0.12 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.51 |
| rank IC x 100 | 0.03 | 0.16 |
| IC t-stat | 0.38 | 1.90 |
| P&L t-stat, gross, unsmoothed | 0.43 | 1.26 |
| Sharpe, gross, best-net half-life | 0.26 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.09 |
| best-net half-life | 2 | 2 |
| style R² | 0.04 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.26 | **0.12** | -0.00 | 0.26 | 0.03 |
| unsmoothed (h0) | 0.16 | 0.06 | -0.02 | 0.31 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.05 | 0.00 | -0.05 | 0.02 | -0.01 | 0.01 | -0.18 | 0.01 | -0.04 | 0.06 | 0.03 | 0.04 | 0.05 | -0.00 | 0.04 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | 0.16 | -5.41% | 6.73% | 53.4% |
| 2 | -0.34 | 0.26 | -1.81% | 3.04% | 24.1% |
| 5 | -0.55 | 0.19 | -1.60% | 2.00% | 15.8% |
| 10 | -0.91 | -0.18 | -2.12% | 1.51% | 12.0% |
| 20 | -0.54 | -0.06 | -1.05% | 0.74% | 5.9% |
| 40 | -0.50 | -0.10 | -0.92% | 0.53% | 4.2% |
| 60 | -0.53 | -0.16 | -0.98% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.07 | -0.05 | -0.05 | 0.14 | 0.09 | 0.04 | 0.07 | 0.06 | 0.12 | 0.00 | 0.07 | 0.09 | -0.02 | -0.03 | -0.08 | -0.11 | -0.01 | 0.07 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.09 | 0.01 | -0.75 | -0.50 | -1.68 | 0.01 | -0.75 |
| 2015 | 0.13 | -0.81 | -1.58 | -0.46 | -1.54 | -0.81 | -1.58 |
| 2016 | 0.13 | 0.40 | -0.29 | -0.82 | -1.69 | 0.40 | -0.29 |
| 2017 | -0.13 | -0.13 | -0.86 | -0.48 | -1.41 | -0.13 | -0.86 |
| 2018 | 0.12 | 2.01 | 1.41 | 2.25 | 1.39 | 2.01 | 1.41 |
| 2019 | -0.50 | -0.74 | -1.38 | -0.80 | -1.43 | -0.74 | -1.38 |
| 2020 | 0.33 | 0.49 | -0.09 | 0.72 | -0.08 | 0.49 | -0.09 |
| 2021 | 0.06 | 0.41 | -0.38 | 1.28 | 0.26 | 0.41 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.26

- Top 1% of name-days: 43% of the gross P&L (41% of the absolute contributions); top 10 names: 95%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 1.46% against 1.36%).
- Against the market: long side 2.05% a year (Sharpe 0.49), short side -0.68% (Sharpe -0.16; positive = its names lagged the market); long share 150%. Raw: long 4.56%, short -3.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 108% | 1.48% | 0.40 | 0.17 |
| mid | -57% | -0.77% | -0.25 | 0.17 |
| high | 48% | 0.66% | 0.24 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | 0.566% | 41.4% | 111 |
| GIII@2004-01-02 | GIII | -0.387% | -28.4% | 150 |
| COUP@2016-10-06 | COUP | -0.360% | -26.4% | 114 |
| FRAN@2011-07-22 | FRAN | 0.348% | 25.5% | 54 |
| GCO@2004-01-02 | GCO | 0.335% | 24.6% | 213 |
| CTRN@2005-05-18 | CTRN | -0.331% | -24.2% | 330 |
| HQY@2014-07-31 | HQY | 0.321% | 23.6% | 164 |
| CAMP@2004-01-02 | CAMP | 0.285% | 20.9% | 193 |
| AMBA@2012-10-10 | AMBA | 0.285% | 20.9% | 253 |
| DOCU@2018-04-27 | DOCU | 0.240% | 17.6% | 62 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.02013 | 124.5% | -2.5054% | -18.4% |  |
| 2014-12-03 | GIII@2004-01-02 | GIII | -0.13495 | 14.7% | -1.9868% | -14.6% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.03550 | -54.4% | 1.9316% | 14.2% |  |
| 2017-03-14 | PETX@2013-06-27 | PETX | -0.07999 | -23.5% | 1.8761% | 13.8% |  |
| 2015-03-13 | ANAC@2010-11-24 | ANAC | -0.11830 | 14.7% | -1.7409% | -12.8% |  |
| 2016-12-08 | MW@2004-01-02 | TLRD | -0.04347 | 39.7% | -1.7246% | -12.7% |  |
| 2014-12-05 | BLI@2004-01-02 | BIG | 0.10229 | -16.6% | -1.6959% | -12.4% |  |
| 2014-12-05 | GCO@2004-01-02 | GCO | -0.12385 | -13.2% | 1.6330% | 12.0% |  |
| 2016-12-06 | FRAN@2011-07-22 | FRAN | 0.05626 | 28.8% | 1.6184% | 11.9% |  |
| 2014-12-05 | FRAN@2011-07-22 | FRAN | 0.05116 | 30.5% | 1.5622% | 11.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: -58% of the gross P&L (30% of the absolute contributions); top 10 names: 100%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 1.64% against 1.42%).
- Against the market: long side -0.60% a year (Sharpe -0.09), short side 2.04% (Sharpe 0.28; positive = its names lagged the market); long share -42%. Raw: long 3.37%, short -1.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.73% | 0.12 | 0.14 |
| mid | 4% | 0.06% | 0.01 | 0.14 |
| high | 45% | 0.64% | 0.14 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HQY@2014-07-31 | HQY | 0.668% | 46.9% | 57 |
| ZAGG@2009-11-10 | ZAGG | 0.664% | 46.6% | 48 |
| LCI@2004-01-02 | LCI | 0.604% | 42.4% | 95 |
| COUP@2016-10-06 | COUP | -0.601% | -42.2% | 44 |
| DLTR@2004-01-02 | DLTR | 0.486% | 34.2% | 86 |
| PETX@2013-06-27 | PETX | 0.475% | 33.4% | 20 |
| URBN@2004-01-02 | URBN | -0.444% | -31.2% | 132 |
| VRA@2010-10-21 | VRA | -0.437% | -30.7% | 26 |
| KSS@2004-01-02 | KSS | 0.415% | 29.1% | 77 |
| CTRN@2005-05-18 | CTRN | -0.403% | -28.3% | 78 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.09673 | -54.4% | 5.2632% | 37.0% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | -0.08353 | -60.4% | 5.0430% | 35.4% |  |
| 2017-03-14 | PETX@2013-06-27 | PETX | -0.20916 | -23.5% | 4.9055% | 34.5% |  |
| 2021-12-07 | HQY@2014-07-31 | HQY | -0.14557 | -24.6% | 3.5808% | 25.2% |  |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.06803 | 50.9% | -3.4618% | -24.3% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.08981 | 33.8% | -3.0355% | -21.3% |  |
| 2018-12-06 | METH@2004-01-09 | MEI | -0.14213 | -19.8% | 2.8162% | 19.8% |  |
| 2019-08-22 | JWN@2004-01-02 | JWN | 0.17714 | 15.9% | 2.8099% | 19.8% |  |
| 2019-03-08 | LOCO@2014-07-25 | LOCO | -0.16367 | -17.1% | 2.7950% | 19.6% |  |
| 2015-03-13 | ANAC@2010-11-24 | ANAC | -0.18894 | 14.7% | -2.7804% | -19.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.04 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **69,708**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
