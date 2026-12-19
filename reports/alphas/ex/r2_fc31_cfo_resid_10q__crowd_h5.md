# r2_fc31_cfo_resid_10q__crowd_h5

__h5 where at least 40 universe names' 10-Qs became usable on the name's own first session (crowded).

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.71** |
| Sharpe, gross, unsmoothed | 1.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.69 / 1.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.74 / 1.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 18% / -0% |
| rank IC (1 session ahead), mean | 0.0064 |
| IC information ratio, annualised | 4.55 |
| IC t-stat (Newey-West, 10 lags) | 6.13 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0199 / 7.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.08 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -1.05 |
| Sharpe, net of the cost model ($100M) | -2.96 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 13.3% |
| cost-model cost a year | 7.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / 0.78% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 27% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.17.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.71 | 1.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.71 | 1.53 |
| residual Sharpe after momentum and reversal | 1.69 | 1.52 |
| Sharpe, gross, returns clipped at ±30% | 1.74 | 1.55 |
| rank IC x 100 | 0.64 | 0.67 |
| IC t-stat | 6.13 | 6.36 |
| P&L t-stat, gross, unsmoothed | 5.08 | 4.51 |
| Sharpe, gross, best-net half-life | 1.41 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.11 |
| best-net half-life | 2 | 60 |
| style R² | 0.02 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.71 | **1.69** | 0.03 | -0.00 | 0.01 |
| unsmoothed (h0) | 1.71 | 1.69 | 0.03 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | 0.01 | 0.03 | -0.01 | -0.01 | 0.10 | -0.02 | 0.03 | 0.06 | -0.03 | -0.05 | -0.01 | -0.04 | 0.07 | 0.02 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 1.71 | -0.05% | 2.63% | 20.9% |
| 2 | 0.18 | 1.41 | 0.26% | 1.68% | 13.3% |
| 5 | -0.15 | 1.01 | -0.20% | 1.49% | 11.8% |
| 10 | -0.17 | 0.92 | -0.24% | 1.44% | 11.5% |
| 20 | -0.35 | 0.61 | -0.52% | 1.23% | 9.8% |
| 40 | 0.03 | 0.47 | 0.04% | 0.42% | 3.3% |
| 60 | 0.09 | 0.51 | 0.15% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.64 | 0.38 | 0.32 | 0.19 | 0.18 | 0.13 | 0.22 | 0.12 | 0.09 | 0.19 | 0.09 | 0.09 | 0.11 | 0.07 | 0.09 | 0.08 | 0.06 | 0.13 | 0.06 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 2.02 | 0.33 | 2.02 | 0.33 | 1.64 | 0.45 |
| 2013 | 0.54 | 2.24 | -0.14 | 2.24 | -0.14 | 1.96 | 0.29 |
| 2014 | 0.76 | 1.85 | -0.18 | 1.85 | -0.18 | 2.25 | 0.68 |
| 2015 | 0.82 | 2.91 | 1.34 | 2.91 | 1.34 | 2.95 | 2.05 |
| 2016 | 0.83 | 1.35 | -0.11 | 1.35 | -0.11 | 1.14 | 0.06 |
| 2017 | 1.87 | 4.13 | 2.15 | 4.13 | 2.15 | 3.22 | 1.68 |
| 2018 | 0.68 | 1.52 | -0.59 | 1.52 | -0.59 | 1.09 | -0.37 |
| 2019 | 0.44 | 1.78 | 0.06 | 1.78 | 0.06 | 1.20 | -0.29 |
| 2020 | 0.05 | -0.13 | -1.57 | -0.13 | -1.57 | -0.75 | -1.79 |
| 2021 | -0.19 | 0.66 | -0.96 | 0.66 | -0.96 | 0.33 | -0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.71

- Top 1% of name-days: 36% of the gross P&L (18% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.74 (return a year 2.67% against 2.65%).
- Against the market: long side 1.64% a year (Sharpe 1.14), short side 1.02% (Sharpe 0.75; positive = its names lagged the market); long share 62%. Raw: long 2.27%, short 0.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 1.44% | 1.47 | 0.08 |
| mid | 14% | 0.37% | 0.41 | 0.09 |
| high | 32% | 0.85% | 0.87 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRSN@2004-01-02 | VRSN | 0.123% | 4.6% | 180 |
| EFX@2004-01-02 | EFX | -0.087% | -3.3% | 170 |
| OVAS@2013-04-30 | OVAS | -0.086% | -3.2% | 40 |
| JBL@2004-01-02 | JBL | 0.080% | 3.0% | 5 |
| ACXM@2004-01-02 | RAMP | -0.075% | -2.8% | 130 |
| ERTS@2004-01-02 | EA | -0.074% | -2.8% | 90 |
| OYOG@2004-01-02 | GEOS | 0.059% | 2.2% | 55 |
| ASPS@2009-08-10 | ASPS | 0.058% | 2.2% | 126 |
| ANR@2005-02-15 | ANR | 0.057% | 2.2% | 44 |
| FNF@2006-10-25 | FNF | -0.056% | -2.1% | 185 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-03-19 | NLNK@2011-11-11 | NLNK | 0.15442 | 6.7% | 1.0340% | 3.9% |  |
| 2015-03-23 | NLNK@2011-11-11 | NLNK | 0.15522 | -6.3% | -0.9785% | -3.7% |  |
| 2019-02-08 | ERTS@2004-01-02 | EA | -0.04822 | 16.1% | -0.7741% | -2.9% |  |
| 2015-10-26 | ATHN@2007-09-20 | ATHN | -0.08186 | -8.3% | 0.6830% | 2.6% |  |
| 2014-02-18 | UBNT@2011-10-14 | UBNT | -0.06606 | 10.3% | -0.6774% | -2.6% |  |
| 2015-03-24 | NLNK@2011-11-11 | NLNK | 0.15855 | 4.1% | 0.6543% | 2.5% |  |
| 2019-10-28 | ASPS@2009-08-10 | ASPS | -0.08735 | -7.5% | 0.6531% | 2.5% |  |
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.02389 | 25.9% | -0.6178% | -2.3% |  |
| 2019-11-19 | ATNX@2017-06-14 | ATNX | 0.01445 | 35.7% | 0.5154% | 1.9% |  |
| 2015-03-24 | OVAS@2013-04-30 | OVAS | -0.04060 | 12.2% | -0.4941% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.91 | 0.46 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **75,084**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
