# r2_ps3_rev_open_to_open__v2o_vol

__v2o sized by volatility (scale='vol').

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.24** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.15 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.28 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 2.92 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.86 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -1.33% |
| daily turnover | 13.4% |
| cost-model cost a year | 3.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 0.31% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.24 | 0.79 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.00 | 0.36 |
| residual Sharpe after momentum and reversal | 1.15 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 1.28 | 0.82 |
| rank IC x 100 | 0.32 | 0.35 |
| IC t-stat | 2.92 | 2.17 |
| P&L t-stat, gross, unsmoothed | 2.88 | 1.30 |
| Sharpe, gross, best-net half-life | 0.20 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.24 | **1.15** | -0.07 | 0.50 | 0.61 |
| unsmoothed (h0) | 1.00 | 0.76 | -0.01 | 0.22 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.24 | -0.07 | -0.09 | 0.06 | 0.10 | -0.73 | -0.29 | -0.38 | -0.24 | 0.29 | 0.37 | 0.31 | 0.16 | -0.29 | 0.73 | -1.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.30 | 1.00 | -15.10% | 16.91% | 134.2% |
| 2 | -2.86 | 1.24 | -7.03% | 9.83% | 78.0% |
| 5 | -1.60 | 1.06 | -4.02% | 6.44% | 51.1% |
| 10 | -0.98 | 0.84 | -2.54% | 4.48% | 35.5% |
| 20 | -0.64 | 0.57 | -1.75% | 3.05% | 24.2% |
| 40 | -0.48 | 0.31 | -1.41% | 2.08% | 16.5% |
| 60 | -0.44 | 0.20 | -1.33% | 1.68% | 13.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.10 | 0.11 | -0.05 | -0.13 | 0.02 | -0.19 | 0.00 | -0.14 | -0.05 | -0.02 | -0.02 | 0.14 | 0.04 | -0.16 | -0.10 | -0.13 | 0.04 | -0.04 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.47 | -6.43 | 0.94 | -13.98 | 2.17 | 0.90 |
| 2013 | 0.25 | 1.25 | -8.12 | 1.00 | -16.34 | 0.34 | -0.96 |
| 2014 | 0.30 | 0.41 | -6.04 | -0.05 | -13.29 | 0.20 | -0.94 |
| 2015 | 0.77 | 1.54 | -4.00 | 1.65 | -9.19 | -1.15 | -1.70 |
| 2016 | 0.34 | 1.80 | -4.12 | 1.58 | -8.66 | 2.20 | 1.28 |
| 2017 | 0.81 | 0.78 | -5.84 | 1.95 | -11.56 | -0.25 | -1.10 |
| 2018 | 0.37 | 1.23 | -5.09 | 1.73 | -10.27 | 0.43 | -0.43 |
| 2019 | -0.54 | -0.23 | -6.37 | -1.04 | -12.36 | 1.26 | 0.46 |
| 2020 | 0.82 | 2.96 | 1.16 | 2.01 | -1.84 | -0.12 | -0.46 |
| 2021 | -0.14 | 0.41 | -3.18 | 0.39 | -6.13 | -0.56 | -1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.24

- Top 1% of name-days: 46% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 3.08% against 3.06%).
- Against the market: long side 1.54% a year (Sharpe 1.06), short side 1.52% (Sharpe 0.81; positive = its names lagged the market); long share 50%. Raw: long 9.38%, short -6.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.74% | 0.75 | 0.32 |
| mid | 40% | 1.22% | 1.12 | 0.33 |
| high | 36% | 1.10% | 0.94 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.028% | 0.9% | 2517 |
| AIMT@2015-08-06 |  | 0.027% | 0.9% | 936 |
| WEN@2004-01-02 | WEN | 0.025% | 0.8% | 2307 |
| CMI@2004-01-02 | CMI | 0.020% | 0.7% | 2517 |
| DAR@2004-01-02 | DAR | -0.020% | -0.7% | 2517 |
| ACXM@2004-01-02 | RAMP | 0.019% | 0.6% | 2517 |
| CVI@2007-10-23 | CVI | -0.019% | -0.6% | 2517 |
| NUE@2004-01-02 | NUE | 0.019% | 0.6% | 2517 |
| TMK@2004-01-02 | GL | 0.019% | 0.6% | 2517 |
| TNET@2014-03-27 | TNET | 0.019% | 0.6% | 1701 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00192 | 171.6% | 0.3296% | 1.1% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | -0.00237 | -42.7% | 0.1011% | 0.3% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.00259 | 38.3% | -0.0993% | -0.3% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.00183 | -48.7% | -0.0890% | -0.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00100 | -84.5% | 0.0847% | 0.3% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00088 | 95.2% | -0.0842% | -0.3% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00170 | 47.2% | -0.0804% | -0.3% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00114 | 69.6% | 0.0794% | 0.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00069 | 110.5% | 0.0767% | 0.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00058 | 130.0% | -0.0757% | -0.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.00

- Top 1% of name-days: 20% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 2.04% against 2.06%).
- Against the market: long side 0.83% a year (Sharpe 0.58), short side 1.24% (Sharpe 0.76; positive = its names lagged the market); long share 40%. Raw: long 8.68%, short -6.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.41% | 0.45 | 0.32 |
| mid | 50% | 1.03% | 1.03 | 0.33 |
| high | 30% | 0.63% | 0.59 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.027% | 1.3% | 2517 |
| PNFP@2004-01-02 | PNFP | -0.023% | -1.1% | 2517 |
| WERN@2004-01-02 | WERN | 0.023% | 1.1% | 2517 |
| TTEK@2004-01-02 | TTEK | 0.020% | 1.0% | 2517 |
| WEN@2004-01-02 | WEN | 0.020% | 1.0% | 2307 |
| ALV@2004-01-02 | ALV | -0.019% | -0.9% | 2517 |
| UN@2004-01-02 |  | 0.018% | 0.9% | 2244 |
| SKX@2004-01-02 | SKX | -0.018% | -0.9% | 2517 |
| AVY@2004-01-02 | AVY | 0.018% | 0.9% | 2517 |
| WPO@2004-01-02 | GHC | 0.018% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00086 | 171.6% | 0.1473% | 0.7% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00050 | 281.1% | -0.1406% | -0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00088 | 124.5% | 0.1094% | 0.5% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00048 | 188.8% | 0.0901% | 0.4% |  |
| 2013-09-09 | MOLAE@2004-11-17 | MOLXA | 0.00152 | 55.1% | 0.0840% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00061 | 130.4% | -0.0793% | -0.4% |  |
| 2020-01-28 | DLPH@2011-11-17 | DLPH | -0.00130 | 59.8% | -0.0776% | -0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00074 | 99.8% | 0.0738% | 0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00077 | 95.2% | -0.0735% | -0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00042 | 168.1% | 0.0714% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.33 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **1,374**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
