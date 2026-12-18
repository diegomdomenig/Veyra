# r2_nw3_bad_news_drift_asymmetry__1530_neg_grp

[1530] negative leg on m&a, asset-sale, management or guidance articles only (groups picked from the ex event study, where bad moves drifted), against every other name at 0.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.67 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.58 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -152% / 22% / -37% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.06 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / 0.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 69% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.63.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.66 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.43 | 0.50 |
| residual Sharpe after momentum and reversal | 0.67 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.61 |
| rank IC x 100 | -0.01 | -0.10 |
| IC t-stat | -0.06 | -0.62 |
| P&L t-stat, gross, unsmoothed | 1.35 | 1.59 |
| Sharpe, gross, best-net half-life | 0.57 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.25 |
| best-net half-life | 60 | 20 |
| style R² | 0.33 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.62 | **0.67** | 0.15 | -0.08 | 0.18 |
| unsmoothed (h0) | 0.43 | 0.65 | 0.03 | -0.17 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.12 | 0.06 | 0.19 | -0.24 | -0.10 | 0.45 | 0.11 | 0.25 | 0.13 | -0.23 | -0.23 | -0.22 | -0.19 | 0.16 | 0.33 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | 0.43 | -1.92% | 2.77% | 22.0% |
| 2 | -0.50 | 0.37 | -1.10% | 1.74% | 13.8% |
| 5 | -0.25 | 0.47 | -0.52% | 1.27% | 10.1% |
| 10 | -0.05 | 0.54 | -0.10% | 0.91% | 7.2% |
| 20 | 0.14 | 0.62 | 0.25% | 0.61% | 4.8% |
| 40 | 0.18 | 0.59 | 0.32% | 0.45% | 3.6% |
| 60 | 0.20 | 0.57 | 0.34% | 0.38% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.08 | -0.02 | -0.05 | -0.13 | -0.11 | -0.02 | 0.04 | -0.03 | 0.08 | 0.23 | 0.27 | 0.30 | 0.36 | 0.40 | 0.45 | 0.28 | 0.35 | 0.48 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.54 | -0.69 | -1.26 | 0.42 | -1.16 | -1.04 | -1.49 |
| 2013 | -0.61 | -2.01 | -2.74 | 1.30 | -0.38 | -2.41 | -2.98 |
| 2014 | 0.78 | -0.01 | -0.71 | -0.91 | -2.54 | 0.36 | -0.17 |
| 2015 | 0.34 | 2.24 | 1.72 | 0.77 | -0.55 | 2.09 | 1.70 |
| 2016 | -0.21 | -0.54 | -1.11 | -0.99 | -2.40 | 0.41 | -0.06 |
| 2017 | -0.07 | 2.80 | 2.26 | 1.09 | -0.24 | 3.11 | 2.68 |
| 2018 | -0.06 | 0.85 | 0.32 | 1.31 | -0.27 | 1.22 | 0.83 |
| 2019 | -0.10 | 0.60 | 0.20 | -1.30 | -2.80 | 0.69 | 0.32 |
| 2020 | 0.39 | 1.31 | 1.04 | 0.91 | 0.45 | 0.59 | 0.35 |
| 2021 | 0.03 | 0.48 | 0.01 | 1.01 | 0.24 | 0.13 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.62

- Top 1% of name-days: -152% of the gross P&L (22% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.02% against 1.10%).
- Against the market: long side -0.09% a year (Sharpe -0.08), short side 1.16% (Sharpe 0.64; positive = its names lagged the market); long share -8%. Raw: long 7.31%, short -6.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.24% | 0.23 | 0.20 |
| mid | 39% | 0.43% | 0.38 | 0.28 |
| high | 39% | 0.42% | 0.35 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.131% | -11.9% | 2423 |
| GE@2004-01-02 | GE | 0.080% | 7.3% | 2423 |
| F@2004-01-02 | F | -0.072% | -6.6% | 2384 |
| FON@2004-01-02 |  | 0.062% | 5.7% | 1532 |
| AMZN@2004-01-02 | AMZN | -0.062% | -5.6% | 2423 |
| LYFT@2019-03-29 | LYFT | -0.061% | -5.5% | 348 |
| GOOG@2004-08-19 | GOOG | -0.057% | -5.1% | 970 |
| SPWRA@2008-09-30 | SPWR | -0.057% | -5.1% | 2231 |
| YHOO@2004-01-02 | AABA | -0.056% | -5.0% | 1427 |
| TCK@2006-06-29 | TECK | -0.053% | -4.8% | 2340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-23 | ACB@2018-10-23 | ACB | -0.01452 | -29.4% | 0.4265% | 3.9% |  |
| 2020-11-09 | LYFT@2019-03-29 | LYFT | -0.01404 | 26.3% | -0.3694% | -3.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00122 | 295.4% | -0.3618% | -3.3% |  |
| 2020-11-04 | SUPN@2012-05-01 | SUPN | -0.01311 | 23.8% | -0.3121% | -2.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00345 | 87.0% | -0.3004% | -2.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00403 | 74.6% | -0.3003% | -2.7% |  |
| 2016-03-02 | TCK@2006-06-29 | TCK | -0.01343 | 19.5% | -0.2614% | -2.4% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00373 | 69.6% | -0.2595% | -2.4% |  |
| 2021-08-06 | FEYE@2013-09-20 | FEYE | -0.01492 | -17.0% | 0.2533% | 2.3% |  |
| 2021-03-09 | BEAM@2020-02-06 | BEAM | -0.01406 | 17.9% | -0.2513% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: -155% of the gross P&L (40% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.12% against 1.03%).
- Against the market: long side -0.23% a year (Sharpe -0.21), short side 1.25% (Sharpe 0.47; positive = its names lagged the market); long share -23%. Raw: long 4.10%, short -3.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.37% | 0.30 | 0.15 |
| mid | 10% | 0.10% | 0.07 | 0.19 |
| high | 54% | 0.55% | 0.34 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCG@2004-01-02 | PCG | -0.113% | -11.0% | 1727 |
| CD@2004-01-02 | CAR | 0.101% | 9.8% | 1727 |
| RIMM@2004-01-02 | BB | 0.095% | 9.3% | 1667 |
| AMZN@2004-01-02 | AMZN | -0.095% | -9.2% | 1727 |
| CHGO@2004-01-02 | BJRI | 0.090% | 8.7% | 1727 |
| AER@2006-11-21 | AER | 0.083% | 8.1% | 1727 |
| VRX@2004-01-02 | BHC | 0.083% | 8.0% | 1727 |
| OLG@2004-01-02 | BRS | 0.082% | 8.0% | 1433 |
| USFD@2016-05-26 | USFD | 0.081% | 7.9% | 610 |
| FCAU@2014-10-13 | STLA | 0.079% | 7.7% | 937 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.00774 | 124.5% | -0.9632% | -9.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01000 | 87.0% | -0.8704% | -8.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01015 | 74.6% | -0.7574% | -7.4% |  |
| 2016-01-04 | FCAU@2014-10-13 | FCAU | -0.01672 | -35.7% | 0.5963% | 5.8% |  |
| 2016-11-03 | DPLO@2014-10-10 | DPLO | -0.01332 | -42.1% | 0.5614% | 5.5% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | -0.01402 | 37.5% | -0.5263% | -5.1% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.01348 | -35.5% | 0.4785% | 4.7% |  |
| 2014-04-28 | SUSS@2006-10-19 | SUSS | -0.01315 | 36.3% | -0.4772% | -4.7% |  |
| 2015-12-01 | TERP@2014-07-18 | TERP | -0.01460 | 32.6% | -0.4760% | -4.6% |  |
| 2019-10-07 | AKCA@2017-07-14 | AKCA | -0.01408 | 31.3% | -0.4410% | -4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.23 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **35,604**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
