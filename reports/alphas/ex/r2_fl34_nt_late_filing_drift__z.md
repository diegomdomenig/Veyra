# r2_fl34_nt_late_filing_drift__z

FL34 late-filing drift: minus the sum over the firm's NT 10-K / NT 10-Q notices (known by 15:30, member on the known day, same form within 5 sessions counted once) of weight x 0.5^((t - t0)/h), weight 1.5 for an NT 10-Q and 1 for an NT 10-K, traded from the close of the known day; others 0, sessions with no live notice NaN; z transform (the decayed weight sizes the short); half-life 42 sessions, kernel cut at 210.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -102% / 43% / -43% |
| rank IC (1 session ahead), mean | -0.0044 |
| IC information ratio, annualised | -0.73 |
| IC t-stat (Newey-West, 10 lags) | -2.32 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.37 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 1.84% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / 2.54% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.64 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | 0.71 | 0.64 |
| residual Sharpe after momentum and reversal | 0.65 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.62 |
| rank IC x 100 | -0.44 | 0.18 |
| IC t-stat | -2.32 | 1.26 |
| P&L t-stat, gross, unsmoothed | 2.37 | 1.99 |
| Sharpe, gross, best-net half-life | 0.71 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.51 |
| best-net half-life | 10 | 10 |
| style R² | 0.06 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.71 | **0.65** | 0.16 | 0.00 | 0.04 |
| unsmoothed (h0) | 0.71 | 0.65 | 0.16 | 0.00 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.03 | -0.03 | 0.03 | -0.01 | -0.08 | 0.18 | 0.00 | 0.04 | 0.09 | -0.09 | -0.10 | -0.08 | -0.10 | 0.02 | 0.06 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.50 | 0.71 | 1.77% | 0.51% | 4.0% |
| 2 | 0.51 | 0.70 | 1.82% | 0.43% | 3.4% |
| 5 | 0.52 | 0.70 | 1.84% | 0.40% | 3.1% |
| 10 | 0.53 | 0.71 | 1.84% | 0.38% | 3.0% |
| 20 | 0.50 | 0.68 | 1.71% | 0.36% | 2.8% |
| 40 | 0.44 | 0.63 | 1.40% | 0.34% | 2.7% |
| 60 | 0.40 | 0.59 | 1.20% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.44 | -0.45 | -0.46 | -0.45 | -0.43 | -0.41 | -0.41 | -0.41 | -0.40 | -0.40 | -0.37 | -0.37 | -0.37 | -0.37 | -0.35 | -0.32 | -0.33 | -0.34 | -0.35 | -0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.02 | -1.01 | -1.25 | -1.01 | -1.25 | -0.96 | -1.15 |
| 2013 | -0.41 | 1.04 | 0.77 | 1.04 | 0.77 | 0.88 | 0.65 |
| 2014 | -1.13 | 2.03 | 1.76 | 2.03 | 1.76 | 2.08 | 1.85 |
| 2015 | -0.47 | 0.41 | 0.20 | 0.41 | 0.20 | 0.48 | 0.30 |
| 2016 | 0.35 | -0.41 | -0.64 | -0.41 | -0.64 | -0.20 | -0.39 |
| 2017 | -0.09 | 1.98 | 1.76 | 1.98 | 1.76 | 1.97 | 1.77 |
| 2018 | 0.39 | 3.26 | 3.05 | 3.26 | 3.05 | 3.13 | 2.94 |
| 2019 | 0.44 | 0.16 | -0.08 | 0.16 | -0.08 | -0.08 | -0.26 |
| 2020 | -0.28 | 0.95 | 0.77 | 0.95 | 0.77 | 1.18 | 1.02 |
| 2021 | -2.19 | -0.36 | -0.52 | -0.36 | -0.52 | -0.48 | -0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.71

- Top 1% of name-days: -102% of the gross P&L (43% of the absolute contributions); top 10 names: -43%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 2.25% against 2.52%).
- Against the market: long side -0.21% a year (Sharpe -0.12), short side 2.70% (Sharpe 0.70; positive = its names lagged the market); long share -8%. Raw: long 7.66%, short -5.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 1.65% | 0.64 | 0.45 |
| mid | 3% | 0.08% | 0.04 | 0.32 |
| high | 31% | 0.79% | 0.45 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.335% | -13.3% | 985 |
| BE@2018-07-25 | BE | -0.326% | -12.9% | 547 |
| CWEI@2004-01-02 |  | -0.222% | -8.8% | 1340 |
| CRS@2004-01-02 | CRS | -0.210% | -8.3% | 2517 |
| AEGR@2010-10-22 | AEGR | 0.209% | 8.3% | 817 |
| FLR@2004-01-02 | FLR | -0.209% | -8.3% | 2517 |
| XON@2013-08-08 |  | 0.208% | 8.3% | 1343 |
| PUMP@2017-03-17 | PUMP | 0.197% | 7.8% | 525 |
| GVA@2004-01-02 | GVA | -0.194% | -7.7% | 2517 |
| WCC@2004-01-02 | WCC | -0.194% | -7.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.02915 | 64.9% | -1.8907% | -7.5% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.02926 | -36.9% | 1.0799% | 4.3% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.02235 | 45.2% | -1.0104% | -4.0% |  |
| 2019-03-01 | XON@2013-08-08 | XON | -0.02433 | -36.5% | 0.8883% | 3.5% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.01775 | -49.9% | 0.8863% | 3.5% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.01080 | 76.2% | -0.8224% | -3.3% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.01945 | -41.2% | 0.8006% | 3.2% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.01489 | 52.4% | -0.7798% | -3.1% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | -0.01335 | -57.2% | 0.7644% | 3.0% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.01191 | -62.3% | 0.7422% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | -0.35 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **40,322**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
