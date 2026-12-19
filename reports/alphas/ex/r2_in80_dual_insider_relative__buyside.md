# r2_in80_dual_insider_relative__buyside

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 63; a from purchases only: a = clip(dpV / max(STAKEV, $50,000)), 0 without one; score = sum of rel over owners (0 for names without one).

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.45** |
| Sharpe, gross, unsmoothed | -0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.46 / -0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.32 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -9% / 24% / 69% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 2.44 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | -0.0019 / -1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.33 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.94 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.13 |
| Sharpe, net, traded one session later | -0.92 |
| Sharpe, net of the cost model ($100M) | -1.26 |
| annual return, net of 5 bps | -1.37% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.32% / -0.45% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.45 | -0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.45 | -0.08 |
| residual Sharpe after momentum and reversal | -0.46 | -0.24 |
| Sharpe, gross, returns clipped at ±30% | -0.32 | -0.01 |
| rank IC x 100 | 0.33 | 0.05 |
| IC t-stat | 2.44 | 0.53 |
| P&L t-stat, gross, unsmoothed | -1.33 | -0.25 |
| Sharpe, gross, best-net half-life | -0.53 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.94 | -0.41 |
| best-net half-life | 40 | 60 |
| style R² | 0.12 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.45 | **-0.46** | -0.07 | 0.04 | 0.05 |
| unsmoothed (h0) | -0.45 | -0.46 | -0.07 | 0.04 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.17 | -0.05 | -0.02 | 0.02 | -0.04 | -0.27 | -0.08 | -0.04 | -0.12 | 0.14 | 0.15 | 0.08 | 0.10 | -0.09 | 0.12 | -1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | -0.45 | -1.82% | 0.84% | 6.7% |
| 2 | -1.10 | -0.55 | -1.76% | 0.63% | 5.0% |
| 5 | -1.09 | -0.59 | -1.74% | 0.55% | 4.4% |
| 10 | -1.05 | -0.58 | -1.65% | 0.49% | 3.9% |
| 20 | -0.99 | -0.54 | -1.50% | 0.42% | 3.3% |
| 40 | -0.94 | -0.53 | -1.37% | 0.35% | 2.8% |
| 60 | -0.94 | -0.54 | -1.34% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.32 | 0.32 | 0.32 | 0.33 | 0.32 | 0.31 | 0.36 | 0.34 | 0.33 | 0.33 | 0.35 | 0.37 | 0.36 | 0.35 | 0.36 | 0.36 | 0.35 | 0.35 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | -0.40 | -1.30 | -0.40 | -1.30 | 0.51 | -0.09 |
| 2013 | 0.50 | -0.25 | -1.08 | -0.25 | -1.08 | -1.35 | -1.86 |
| 2014 | 0.57 | -0.09 | -0.90 | -0.09 | -0.90 | 0.11 | -0.40 |
| 2015 | 0.70 | -0.92 | -1.64 | -0.92 | -1.64 | -0.98 | -1.43 |
| 2016 | -0.37 | 0.97 | 0.24 | 0.97 | 0.24 | -0.23 | -0.66 |
| 2017 | 0.49 | -0.45 | -1.26 | -0.45 | -1.26 | -0.16 | -0.65 |
| 2018 | 0.07 | -1.31 | -1.96 | -1.31 | -1.96 | -1.34 | -1.79 |
| 2019 | 0.57 | 0.07 | -0.68 | 0.07 | -0.68 | 0.85 | 0.42 |
| 2020 | 0.10 | -0.64 | -1.17 | -0.64 | -1.17 | -0.40 | -0.75 |
| 2021 | 0.46 | -1.04 | -1.54 | -1.04 | -1.54 | -1.59 | -1.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.45

- Top 1% of name-days: -9% of the gross P&L (24% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -0.50% against -0.72%).
- Against the market: long side -0.49% a year (Sharpe -0.34), short side -0.23% (Sharpe -0.16; positive = its names lagged the market); long share 68%. Raw: long 7.39%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | -0.46% | -0.48 | 0.24 |
| mid | -12% | 0.09% | 0.08 | 0.31 |
| high | 48% | -0.35% | -0.32 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.301% | 41.7% | 2285 |
| STMP@2004-01-02 |  | -0.082% | 11.3% | 2475 |
| RCII@2004-01-02 | RCII | 0.072% | -9.9% | 2517 |
| OMI@2004-01-02 | OMI | 0.070% | -9.7% | 2367 |
| NVAX@2004-01-02 | NVAX | -0.069% | 9.6% | 985 |
| MED@2004-01-02 | MED | -0.068% | 9.4% | 2517 |
| GEVA@2011-11-04 |  | -0.064% | 8.9% | 669 |
| AXK@2004-01-02 | AXDX | 0.063% | -8.7% | 1302 |
| MWK@2019-06-12 | ATER | -0.059% | 8.2% | 169 |
| MNK@2013-07-01 | MNK | -0.058% | 8.1% | 1302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00609 | 134.8% | -0.8209% | 11.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00610 | 92.7% | -0.5657% | 7.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00486 | 103.9% | -0.5052% | 7.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00598 | 67.9% | -0.4056% | 5.6% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00591 | 64.9% | -0.3831% | 5.3% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00615 | -60.0% | 0.3688% | -5.1% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00604 | 57.4% | -0.3464% | 4.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00228 | 146.0% | -0.3327% | 4.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00373 | -85.4% | 0.3186% | -4.4% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00281 | 112.2% | -0.3150% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.40 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **89,581**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
