# r2_xs11_uncovered_filing__sign

As main with the sign of z0 only (direction of the reaction, not its size).

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.21** |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.26 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.18 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 141% / 19% / 33% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.00 |
| IC t-stat (Newey-West, 10 lags) | -0.01 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.50 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / 0.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.29 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.19 | -0.23 |
| residual Sharpe after momentum and reversal | 0.26 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.27 |
| rank IC x 100 | -0.00 | 0.00 |
| IC t-stat | -0.01 | 0.09 |
| P&L t-stat, gross, unsmoothed | -0.57 | -0.69 |
| Sharpe, gross, best-net half-life | 0.15 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.21 | **0.26** | 0.05 | -0.05 | 0.04 |
| unsmoothed (h0) | -0.19 | -0.04 | 0.00 | -0.15 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.15 | -0.04 | 0.04 | -0.00 | -0.10 | 0.22 | 0.07 | 0.01 | 0.12 | -0.07 | -0.06 | -0.04 | -0.06 | 0.06 | 0.09 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.70 | -0.19 | -4.84% | 4.06% | 32.2% |
| 2 | -1.14 | -0.01 | -2.74% | 2.46% | 19.6% |
| 5 | -0.87 | 0.11 | -1.77% | 1.74% | 13.8% |
| 10 | -0.67 | 0.18 | -1.17% | 1.23% | 9.8% |
| 20 | -0.50 | 0.21 | -0.77% | 0.84% | 6.7% |
| 40 | -0.41 | 0.19 | -0.58% | 0.60% | 4.8% |
| 60 | -0.40 | 0.15 | -0.56% | 0.52% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.01 | 0.01 | 0.02 | 0.02 | 0.09 | 0.10 | 0.13 | 0.16 | 0.10 | 0.11 | 0.10 | 0.08 | 0.05 | 0.04 | 0.07 | 0.08 | 0.07 | 0.04 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | -0.51 | -1.26 | -1.24 | -2.81 | 0.37 | -0.21 |
| 2013 | -0.01 | -0.92 | -1.79 | -0.91 | -2.77 | -1.49 | -2.20 |
| 2014 | -0.22 | -0.09 | -0.85 | -0.71 | -2.53 | -0.23 | -0.81 |
| 2015 | 0.05 | 1.45 | 0.70 | -0.31 | -1.94 | 0.66 | 0.08 |
| 2016 | 0.07 | 0.14 | -0.60 | 1.91 | 0.38 | -0.13 | -0.72 |
| 2017 | 0.08 | 0.30 | -0.49 | -1.76 | -3.30 | 0.11 | -0.52 |
| 2018 | -0.03 | 0.00 | -0.81 | -0.39 | -1.98 | -0.10 | -0.67 |
| 2019 | 0.08 | -0.16 | -0.92 | -0.87 | -2.61 | -0.64 | -1.22 |
| 2020 | -0.01 | 0.56 | 0.04 | 0.64 | -0.44 | 0.41 | -0.03 |
| 2021 | 0.10 | 0.88 | 0.23 | 0.84 | -0.53 | 1.69 | 1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.21

- Top 1% of name-days: 141% of the gross P&L (19% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.26% against 0.33%).
- Against the market: long side -0.07% a year (Sharpe -0.06), short side 0.39% (Sharpe 0.33; positive = its names lagged the market); long share -22%. Raw: long 7.79%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.00% | 0.00 | 0.34 |
| mid | 87% | 0.28% | 0.27 | 0.35 |
| high | 12% | 0.04% | 0.05 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.069% | -21.1% | 251 |
| BCEI@2011-12-15 |  | 0.066% | 20.4% | 1480 |
| NVAX@2004-01-02 | NVAX | 0.060% | 18.6% | 710 |
| PBYI@2012-10-19 | PBYI | 0.055% | 16.9% | 1951 |
| TRNE@2019-05-03 | DM | 0.052% | 16.0% | 224 |
| EXEL@2004-01-02 | EXEL | -0.050% | -15.5% | 1495 |
| AVM@2004-01-02 |  | -0.050% | -15.4% | 2244 |
| TEN@2004-01-02 | TEN | -0.049% | -14.9% | 2172 |
| AAOI@2013-09-26 | AAOI | 0.047% | 14.3% | 1494 |
| SN@2011-12-14 | SN | 0.046% | 14.2% | 1082 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00209 | 295.4% | 0.6161% | 19.0% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00427 | 87.0% | 0.3716% | 11.4% |  |
| 2014-03-26 | EXEL@2004-01-02 | EXEL | 0.00684 | -39.4% | -0.2694% | -8.3% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | 0.00442 | 59.0% | 0.2606% | 8.0% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00302 | 81.4% | 0.2453% | 7.6% |  |
| 2015-11-06 | LXU@2004-01-02 | LXU | -0.00531 | -44.0% | 0.2338% | 7.2% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | 0.01145 | -20.0% | -0.2290% | -7.1% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | -0.00665 | 31.8% | -0.2119% | -6.5% |  |
| 2021-11-05 | BLUE@2013-06-19 | BLUE | 0.00442 | -47.8% | -0.2112% | -6.5% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00285 | -69.4% | 0.1978% | 6.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.19

- Top 1% of name-days: 13% of the gross P&L (12% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.30% against -0.53%).
- Against the market: long side -1.40% a year (Sharpe -0.67), short side 0.87% (Sharpe 0.41; positive = its names lagged the market); long share 262%. Raw: long 6.44%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | -0.29% | -0.15 | 0.34 |
| mid | 84% | -0.45% | -0.24 | 0.35 |
| high | -39% | 0.21% | 0.15 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAVL@2014-07-31 | ADVM | -0.137% | 25.8% | 219 |
| ZGNX@2010-11-23 | ZGNX | -0.126% | 23.8% | 221 |
| PENN@2004-01-02 | PENN | 0.112% | -21.1% | 397 |
| CLN@2004-01-02 | CLSN | -0.102% | 19.2% | 3 |
| LXU@2004-01-02 | LXU | 0.092% | -17.2% | 573 |
| RPTP@2009-10-27 | RPTP | 0.091% | -17.1% | 105 |
| PLT@2004-01-02 | POLY | -0.089% | 16.8% | 427 |
| OSTK@2004-01-02 | OSTK | -0.084% | 15.8% | 501 |
| FANG@2012-10-12 | FANG | -0.082% | 15.4% | 443 |
| SPWRA@2008-09-30 | SPWR | 0.080% | -15.0% | 587 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00897 | 172.2% | -1.5444% | 29.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.01176 | -81.2% | -0.9545% | 18.0% | yes |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00895 | -62.3% | -0.5578% | 10.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00616 | 87.0% | 0.5355% | -10.1% |  |
| 2020-11-09 | CHEF@2011-07-28 | CHEF | -0.01229 | 42.7% | -0.5248% | 9.9% |  |
| 2021-11-02 | CHGG@2013-11-13 | CHGG | -0.00991 | -48.8% | 0.4837% | -9.1% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.00746 | -63.6% | -0.4750% | 8.9% |  |
| 2019-08-02 | FLDM@2011-02-10 | FLDM | 0.01392 | -33.7% | -0.4698% | 8.8% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00673 | -69.4% | 0.4672% | -8.8% |  |
| 2014-04-07 | VOCS@2005-12-07 | VOCS | -0.00953 | 47.1% | -0.4490% | 8.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.03 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **16,032**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
