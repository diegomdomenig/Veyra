# r2_xs21_ea_insider_contra_response__buy

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); contra buys (R < 0) x = ln(1 + bps of mcap) (1 + |EAR2| / sigma63 / 3); DEC(x, 40) (catalogue (a), buys only).

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.21 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.16 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1936% / 31% / 260% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.12 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0033 / -1.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.32 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -1.10% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.13% / -0.29% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.10 | 0.24 |
| residual Sharpe after momentum and reversal | 0.21 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.26 |
| rank IC x 100 | 0.20 | 0.03 |
| IC t-stat | 1.12 | 0.21 |
| P&L t-stat, gross, unsmoothed | 0.32 | 0.75 |
| Sharpe, gross, best-net half-life | -0.18 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.25 |
| best-net half-life | 20 | 20 |
| style R² | 0.39 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.10 | **0.21** | -0.21 | 0.06 | 0.18 |
| unsmoothed (h0) | 0.10 | 0.21 | -0.21 | 0.06 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.17 | -0.21 | -0.06 | 0.07 | -0.02 | -0.51 | -0.13 | -0.28 | -0.10 | 0.29 | 0.31 | 0.28 | 0.32 | -0.24 | 0.39 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | 0.10 | -1.51% | 1.52% | 12.1% |
| 2 | -0.63 | -0.08 | -1.45% | 1.03% | 8.2% |
| 5 | -0.58 | -0.16 | -1.35% | 0.73% | 5.8% |
| 10 | -0.51 | -0.17 | -1.18% | 0.55% | 4.3% |
| 20 | -0.49 | -0.18 | -1.10% | 0.45% | 3.5% |
| 40 | -0.53 | -0.24 | -1.13% | 0.37% | 2.9% |
| 60 | -0.57 | -0.28 | -1.17% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.23 | 0.26 | 0.24 | 0.27 | 0.31 | 0.30 | 0.24 | 0.27 | 0.28 | 0.35 | 0.27 | 0.27 | 0.28 | 0.27 | 0.28 | 0.29 | 0.23 | 0.15 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.28 | -1.18 | -0.28 | -1.18 | -0.66 | -1.07 |
| 2013 | 0.39 | 1.41 | 0.46 | 1.41 | 0.46 | 1.18 | 0.79 |
| 2014 | 0.70 | -0.07 | -0.95 | -0.07 | -0.95 | -0.51 | -0.88 |
| 2015 | 0.37 | -1.40 | -2.11 | -1.40 | -2.11 | -1.61 | -1.91 |
| 2016 | -0.84 | 1.48 | 0.73 | 1.48 | 0.73 | 1.62 | 1.30 |
| 2017 | -0.08 | -0.20 | -1.01 | -0.20 | -1.01 | -0.49 | -0.84 |
| 2018 | 0.08 | -0.21 | -1.10 | -0.21 | -1.10 | -0.14 | -0.48 |
| 2019 | 0.96 | 0.56 | -0.23 | 0.56 | -0.23 | 0.11 | -0.19 |
| 2020 | 0.77 | -0.03 | -0.58 | -0.03 | -0.58 | -0.58 | -0.83 |
| 2021 | -0.30 | -0.04 | -0.68 | -0.04 | -0.68 | -0.36 | -0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.10

- Top 1% of name-days: 1936% of the gross P&L (31% of the absolute contributions); top 10 names: 260%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.37% against 0.24%).
- Against the market: long side 0.35% a year (Sharpe 0.11), short side -0.13% (Sharpe -0.08; positive = its names lagged the market); long share 158%. Raw: long 8.05%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 448% | 1.06% | 0.71 | 0.33 |
| mid | -255% | -0.61% | -0.43 | 0.30 |
| high | -93% | -0.22% | -0.18 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.133% | 56.1% | 469 |
| VRX@2004-01-02 | BHC | 0.113% | 47.6% | 2329 |
| FOSL@2004-01-02 | FOSL | 0.107% | 45.1% | 1921 |
| WAIR@2011-07-28 |  | 0.098% | 41.3% | 1216 |
| FCEL@2004-01-02 | FCEL | -0.095% | -39.9% | 232 |
| RGS@2004-01-02 | RGS | 0.094% | 39.7% | 2226 |
| CONN@2004-01-02 | CONN | 0.085% | 35.6% | 1852 |
| PLCE@2004-01-02 | PLCE | 0.081% | 34.0% | 2329 |
| CCL@2004-01-02 | CCL | 0.079% | 33.1% | 2329 |
| OPK@2007-06-13 | OPK | -0.078% | -32.7% | 1240 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00884 | 95.1% | 0.8400% | 35.4% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00837 | 62.1% | 0.5201% | 21.9% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | 0.01510 | -34.4% | -0.5197% | -21.9% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | 0.01263 | 39.7% | 0.5020% | 21.1% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | 0.01274 | 39.3% | 0.5006% | 21.1% |  |
| 2012-04-27 | DECK@2004-01-02 | DECK | 0.01972 | -25.4% | -0.5005% | -21.1% |  |
| 2018-02-09 | WAIR@2011-07-28 | WAIR | 0.01726 | 27.5% | 0.4743% | 20.0% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | 0.00702 | -58.3% | -0.4094% | -17.2% |  |
| 2020-11-09 | MTDR@2012-02-02 | MTDR | 0.01437 | 28.4% | 0.4080% | 17.2% |  |
| 2019-07-19 | DDS@2004-01-02 | DDS | 0.01648 | 24.0% | 0.3953% | 16.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.23 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **43,052**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
