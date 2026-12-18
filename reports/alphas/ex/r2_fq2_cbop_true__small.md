# r2_fq2_cbop_true__small

The main score in the less liquid half (63-session dollar volume) only.

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.59 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 12% / 22% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.96 |
| IC t-stat (Newey-West, 10 lags) | 5.84 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0060 / 5.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.92 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 4.2% |
| cost-model cost a year | 2.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.07% / 0.54% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.29 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.29 |
| residual Sharpe after momentum and reversal | 0.59 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.47 |
| rank IC x 100 | 0.40 | 0.46 |
| IC t-stat | 5.84 | 5.65 |
| P&L t-stat, gross, unsmoothed | 1.92 | 0.83 |
| Sharpe, gross, best-net half-life | 0.64 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.07 |
| best-net half-life | 0 | 0 |
| style R² | 0.28 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.59** | 0.02 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.64 | 0.59 | 0.02 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | -0.28 | 0.00 | 0.07 | -0.12 | 0.03 | -0.04 | -0.03 | 0.16 | 0.12 | 0.01 | 0.44 | 0.05 | -0.12 | 0.28 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.33 | 0.64 | 0.85% | 0.53% | 4.2% |
| 2 | 0.27 | 0.53 | 0.70% | 0.41% | 3.2% |
| 5 | 0.21 | 0.46 | 0.54% | 0.37% | 3.0% |
| 10 | 0.17 | 0.40 | 0.42% | 0.35% | 2.8% |
| 20 | 0.13 | 0.37 | 0.33% | 0.33% | 2.6% |
| 40 | 0.16 | 0.39 | 0.38% | 0.31% | 2.5% |
| 60 | 0.18 | 0.41 | 0.44% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.38 | 0.37 | 0.36 | 0.35 | 0.34 | 0.33 | 0.33 | 0.32 | 0.31 | 0.32 | 0.30 | 0.30 | 0.30 | 0.31 | 0.31 | 0.31 | 0.31 | 0.31 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 0.60 | 0.21 | 0.60 | 0.21 | 0.60 | 0.21 |
| 2013 | 0.06 | -0.10 | -0.49 | -0.10 | -0.49 | -0.10 | -0.49 |
| 2014 | 0.63 | 0.81 | 0.44 | 0.81 | 0.44 | 0.81 | 0.44 |
| 2015 | 0.68 | 2.20 | 1.86 | 2.20 | 1.86 | 2.20 | 1.86 |
| 2016 | 0.43 | 1.22 | 0.89 | 1.22 | 0.89 | 1.22 | 0.89 |
| 2017 | 0.27 | -0.83 | -1.18 | -0.83 | -1.18 | -0.83 | -1.18 |
| 2018 | 0.61 | 1.66 | 1.36 | 1.66 | 1.36 | 1.66 | 1.36 |
| 2019 | 0.02 | -1.57 | -1.89 | -1.57 | -1.89 | -1.57 | -1.89 |
| 2020 | 0.06 | -0.47 | -0.70 | -0.47 | -0.70 | -0.47 | -0.70 |
| 2021 | 0.88 | 2.76 | 2.51 | 2.76 | 2.51 | 2.76 | 2.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: -13% of the gross P&L (12% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.02% against 1.62%).
- Against the market: long side 1.07% a year (Sharpe 0.43), short side 0.54% (Sharpe 0.18; positive = its names lagged the market); long share 66%. Raw: long 8.95%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | 1.49% | 0.77 | 0.65 |
| mid | 8% | 0.13% | 0.10 | 0.35 |
| high | -0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MED@2004-01-02 | MED | 0.117% | 7.2% | 2007 |
| SGMS@2004-01-02 | SGMS | 0.099% | 6.1% | 1770 |
| ITCI@2014-01-31 | ITCI | -0.095% | -5.9% | 1395 |
| USNA@2004-01-02 | USNA | 0.087% | 5.3% | 2466 |
| CORE@2005-12-02 |  | 0.082% | 5.0% | 2407 |
| AXSM@2015-11-19 | AXSM | 0.080% | 4.9% | 467 |
| TUP@2004-01-02 | TUP | -0.078% | -4.8% | 747 |
| ALNY@2004-05-28 | ALNY | -0.077% | -4.7% | 388 |
| UBNT@2011-10-14 | UI | 0.073% | 4.5% | 1333 |
| KRA@2009-12-17 | KRA | 0.070% | 4.3% | 2476 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00450 | 130.4% | 0.5872% | 3.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00326 | 168.1% | -0.5487% | -3.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00374 | 146.0% | 0.5459% | 3.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00270 | 171.6% | -0.4627% | -2.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00387 | 114.4% | -0.4425% | -2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00232 | 170.8% | -0.3962% | -2.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00198 | 193.5% | -0.3829% | -2.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00242 | 145.0% | -0.3505% | -2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00231 | 151.2% | -0.3499% | -2.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00288 | 112.4% | -0.3233% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.60 | 0.35 | -2.75 |

## Trials

Trials in this window, every evaluation counted: **54,700**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
