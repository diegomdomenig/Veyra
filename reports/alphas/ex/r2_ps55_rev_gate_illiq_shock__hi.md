# r2_ps55_rev_gate_illiq_shock__hi

-Z_3 only in the top third of I (liquidity just worsened).

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.36** |
| Sharpe, gross, unsmoothed | 1.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.17 / 1.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.38 / 1.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 2.13 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 2.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.33 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.74 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -1.25 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 14.5% |
| cost-model cost a year | 5.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.43% / 0.74% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.36 | 1.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.36 | 1.02 |
| residual Sharpe after momentum and reversal | 1.17 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 1.38 | 1.04 |
| rank IC x 100 | 0.18 | 0.23 |
| IC t-stat | 2.13 | 2.16 |
| P&L t-stat, gross, unsmoothed | 3.33 | 2.90 |
| Sharpe, gross, best-net half-life | 0.83 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.13 |
| best-net half-life | 20 | 40 |
| style R² | 0.54 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.36 | **1.17** | -0.00 | 0.71 | 0.57 |
| unsmoothed (h0) | 1.36 | 1.17 | -0.00 | 0.71 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.34 | 0.04 | -0.12 | 0.08 | 0.23 | -0.39 | -0.52 | -0.16 | -0.24 | 0.21 | 0.30 | 0.22 | 0.22 | -0.09 | 0.54 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.74 | 1.36 | -9.58% | 14.06% | 111.6% |
| 2 | -0.96 | 1.24 | -3.00% | 6.65% | 52.8% |
| 5 | -0.38 | 1.11 | -1.09% | 4.02% | 31.9% |
| 10 | -0.08 | 1.02 | -0.20% | 2.69% | 21.3% |
| 20 | 0.03 | 0.83 | 0.08% | 1.83% | 14.5% |
| 40 | -0.00 | 0.58 | -0.01% | 1.32% | 10.5% |
| 60 | -0.06 | 0.44 | -0.17% | 1.13% | 9.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.06 | -0.02 | -0.10 | -0.02 | 0.02 | -0.10 | -0.12 | -0.15 | 0.01 | 0.03 | 0.05 | -0.10 | -0.05 | -0.05 | 0.04 | 0.02 | 0.03 | -0.08 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | 3.28 | -4.10 | 3.28 | -4.10 | 2.15 | 0.95 |
| 2013 | 0.41 | 2.94 | -5.43 | 2.94 | -5.43 | -0.19 | -1.69 |
| 2014 | 0.00 | -0.06 | -6.56 | -0.06 | -6.56 | 0.10 | -0.89 |
| 2015 | 0.20 | 1.17 | -4.07 | 1.17 | -4.07 | -1.03 | -1.74 |
| 2016 | -0.04 | 0.42 | -4.60 | 0.42 | -4.60 | 2.02 | 0.97 |
| 2017 | 0.26 | 2.03 | -4.53 | 2.03 | -4.53 | 1.29 | 0.06 |
| 2018 | 0.28 | 2.61 | -3.40 | 2.61 | -3.40 | 1.11 | -0.09 |
| 2019 | -0.18 | 0.11 | -5.63 | 0.11 | -5.63 | 2.58 | 1.50 |
| 2020 | 0.35 | 2.43 | 0.59 | 2.43 | 0.59 | 0.85 | 0.46 |
| 2021 | -0.13 | 0.43 | -3.17 | 0.43 | -3.17 | 1.23 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.36

- Top 1% of name-days: 49% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.38 (return a year 4.58% against 4.73%).
- Against the market: long side 3.18% a year (Sharpe 1.08), short side 1.56% (Sharpe 0.74; positive = its names lagged the market); long share 67%. Raw: long 11.06%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 1.36% | 0.80 | 0.34 |
| mid | 46% | 2.17% | 1.30 | 0.33 |
| high | 26% | 1.21% | 0.86 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MAXR@2017-10-10 | MAXR | 0.063% | 1.3% | 257 |
| CONN@2004-01-02 | CONN | -0.061% | -1.3% | 572 |
| SNTA@2007-02-06 | MDGL | 0.057% | 1.2% | 498 |
| WATT@2014-03-28 | WATT | 0.053% | 1.1% | 285 |
| NBR@2004-01-02 | NBR | 0.053% | 1.1% | 895 |
| VRX@2004-01-02 | BHC | 0.051% | 1.1% | 798 |
| BCEI@2011-12-15 | BCEI | 0.047% | 1.0% | 544 |
| LCI@2004-01-02 | LCI | 0.046% | 1.0% | 640 |
| AIMT@2015-08-06 | AIMT | 0.045% | 0.9% | 279 |
| REXX@2007-07-25 | REXX | -0.044% | -0.9% | 307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00308 | 168.1% | 0.5174% | 1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00353 | 145.0% | 0.5115% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00254 | 171.6% | 0.4360% | 0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00273 | 119.6% | 0.3263% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00327 | 95.1% | -0.3111% | -0.7% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00451 | 66.0% | 0.2977% | 0.6% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00333 | 85.2% | 0.2834% | 0.6% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00422 | 65.5% | -0.2767% | -0.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00315 | -86.4% | -0.2721% | -0.6% | yes |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00324 | 80.4% | -0.2601% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.21 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **57,598**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
