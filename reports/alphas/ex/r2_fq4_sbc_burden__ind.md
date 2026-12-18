# r2_fq4_sbc_burden__ind

The main score minus its 2-digit-SIC median that session (variant e).

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.37** |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.21 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.36 / -0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 12% / -4% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.23 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0022 / -1.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.13 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.54 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -1.98% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.35% / -1.11% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.37 | -0.24 |
| best-gross half-life | 0 | 40 |
| Sharpe, gross, unsmoothed | -0.37 | -0.26 |
| residual Sharpe after momentum and reversal | -0.21 | -0.10 |
| Sharpe, gross, returns clipped at ±30% | -0.36 | -0.19 |
| rank IC x 100 | -0.22 | 0.12 |
| IC t-stat | -1.23 | 0.55 |
| P&L t-stat, gross, unsmoothed | -1.13 | -0.79 |
| Sharpe, gross, best-net half-life | -0.38 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 | -0.35 |
| best-net half-life | 5 | 40 |
| style R² | 0.73 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.37 | **-0.21** | -0.43 | -0.00 | 0.27 |
| unsmoothed (h0) | -0.37 | -0.21 | -0.43 | -0.00 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.06 | -0.44 | -0.02 | 0.03 | -0.21 | -0.47 | 0.02 | -0.45 | 0.10 | 0.45 | 0.46 | 0.58 | 0.52 | -0.42 | 0.73 | -1.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | -0.37 | -2.03% | 0.38% | 3.0% |
| 2 | -0.53 | -0.38 | -2.01% | 0.31% | 2.5% |
| 5 | -0.53 | -0.38 | -1.98% | 0.29% | 2.3% |
| 10 | -0.53 | -0.39 | -1.97% | 0.29% | 2.3% |
| 20 | -0.54 | -0.40 | -1.99% | 0.28% | 2.2% |
| 40 | -0.55 | -0.40 | -1.99% | 0.28% | 2.2% |
| 60 | -0.56 | -0.41 | -2.02% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.23 | -0.23 | -0.22 | -0.22 | -0.22 | -0.22 | -0.21 | -0.22 | -0.22 | -0.22 | -0.22 | -0.22 | -0.22 | -0.21 | -0.22 | -0.23 | -0.23 | -0.23 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 0.82 | 0.44 | 0.82 | 0.44 | 0.75 | 0.44 |
| 2013 | 0.52 | 0.42 | 0.05 | 0.42 | 0.05 | 0.34 | 0.03 |
| 2014 | -0.48 | -1.34 | -1.60 | -1.34 | -1.60 | -1.38 | -1.61 |
| 2015 | -0.64 | -1.39 | -1.57 | -1.39 | -1.57 | -1.41 | -1.58 |
| 2016 | 0.71 | 1.68 | 1.51 | 1.68 | 1.51 | 1.63 | 1.49 |
| 2017 | -0.52 | -0.96 | -1.15 | -0.96 | -1.15 | -0.96 | -1.13 |
| 2018 | -0.96 | -1.78 | -1.97 | -1.78 | -1.97 | -1.73 | -1.90 |
| 2019 | -0.41 | -0.46 | -0.63 | -0.46 | -0.63 | -0.50 | -0.65 |
| 2020 | -1.40 | -1.56 | -1.67 | -1.56 | -1.67 | -1.57 | -1.67 |
| 2021 | 0.71 | 1.25 | 1.11 | 1.25 | 1.11 | 1.27 | 1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.37

- Top 1% of name-days: 23% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe -0.36 (return a year -1.33% against -1.39%).
- Against the market: long side -0.34% a year (Sharpe -0.23), short side -1.08% (Sharpe -0.37; positive = its names lagged the market); long share 24%. Raw: long 7.54%, short -8.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -36% | 0.50% | 0.33 | 0.33 |
| mid | 54% | -0.75% | -0.48 | 0.33 |
| high | 82% | -1.14% | -0.80 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.088% | -6.3% | 2285 |
| STRP@2013-08-01 |  | 0.086% | -6.2% | 565 |
| TSLA@2010-06-29 | TSLA | -0.070% | 5.0% | 2478 |
| UBNT@2011-10-14 | UI | 0.059% | -4.2% | 2307 |
| IMMU@2004-01-02 |  | -0.054% | 3.9% | 926 |
| MPWR@2004-11-19 | MPWR | -0.054% | 3.9% | 2468 |
| SGMS@2004-01-02 | SGMS | 0.054% | -3.9% | 2358 |
| HEES@2006-01-31 | HEES | 0.053% | -3.8% | 2412 |
| NVDA@2004-01-02 | NVDA | -0.052% | 3.7% | 2517 |
| DXCM@2005-04-14 | DXCM | -0.051% | 3.7% | 2480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00216 | 151.2% | 0.3261% | -2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00113 | 230.9% | -0.2614% | 1.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00168 | 134.8% | 0.2272% | -1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00187 | 103.9% | 0.1947% | -1.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00188 | 98.0% | -0.1838% | 1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00105 | 168.1% | -0.1767% | 1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00119 | 146.0% | 0.1741% | -1.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00140 | 112.4% | 0.1570% | -1.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00168 | 92.7% | 0.1554% | -1.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00154 | 101.1% | -0.1553% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.14 | -0.62 |

## Trials

Trials in this window, every evaluation counted: **19,210**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
