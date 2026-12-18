# r2_ps3_rev_open_to_open__v2o_vol

__v2o sized by volatility (scale='vol').

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.22** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.08 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.26 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.80 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 2.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.90 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.16 |
| annual return, net of 5 bps | -1.39% |
| daily turnover | 13.5% |
| cost-model cost a year | 3.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / 0.17% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 0.80 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.98 | 0.37 |
| residual Sharpe after momentum and reversal | 1.08 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 0.83 |
| rank IC x 100 | 0.30 | 0.34 |
| IC t-stat | 2.80 | 2.11 |
| P&L t-stat, gross, unsmoothed | 2.84 | 1.32 |
| Sharpe, gross, best-net half-life | 0.18 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.22 | **1.08** | -0.07 | 0.50 | 0.61 |
| unsmoothed (h0) | 0.98 | 0.73 | -0.01 | 0.23 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.24 | -0.08 | -0.09 | 0.07 | 0.13 | -0.72 | -0.29 | -0.36 | -0.26 | 0.35 | 0.38 | 0.30 | 0.28 | -0.27 | 0.73 | -1.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.41 | 0.98 | -15.16% | 16.92% | 134.3% |
| 2 | -2.90 | 1.22 | -7.11% | 9.85% | 78.2% |
| 5 | -1.63 | 1.04 | -4.09% | 6.46% | 51.3% |
| 10 | -1.01 | 0.84 | -2.60% | 4.50% | 35.7% |
| 20 | -0.65 | 0.56 | -1.79% | 3.07% | 24.4% |
| 40 | -0.49 | 0.30 | -1.45% | 2.10% | 16.7% |
| 60 | -0.46 | 0.18 | -1.39% | 1.70% | 13.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.09 | 0.10 | -0.02 | -0.13 | 0.02 | -0.19 | -0.01 | -0.13 | -0.07 | -0.01 | -0.01 | 0.13 | 0.03 | -0.14 | -0.10 | -0.12 | 0.05 | -0.05 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 1.06 | -6.75 | 0.41 | -14.59 | 2.24 | 0.97 |
| 2013 | 0.24 | 1.31 | -8.23 | 0.96 | -16.79 | 0.30 | -1.02 |
| 2014 | 0.26 | 0.22 | -6.28 | -0.10 | -13.54 | -0.11 | -1.29 |
| 2015 | 0.83 | 1.55 | -4.06 | 1.82 | -9.03 | -1.35 | -1.91 |
| 2016 | 0.32 | 1.74 | -4.27 | 1.59 | -8.74 | 2.30 | 1.37 |
| 2017 | 0.79 | 0.82 | -5.77 | 1.98 | -11.53 | -0.26 | -1.13 |
| 2018 | 0.35 | 1.37 | -5.03 | 1.81 | -10.27 | 0.51 | -0.37 |
| 2019 | -0.60 | -0.29 | -6.38 | -1.21 | -12.47 | 1.48 | 0.67 |
| 2020 | 0.85 | 3.01 | 1.19 | 2.07 | -1.85 | -0.11 | -0.45 |
| 2021 | -0.14 | 0.38 | -3.23 | 0.38 | -6.21 | -0.65 | -1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.22

- Top 1% of name-days: 46% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 3.01% against 2.99%).
- Against the market: long side 1.53% a year (Sharpe 1.07), short side 1.46% (Sharpe 0.78; positive = its names lagged the market); long share 51%. Raw: long 9.40%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.66% | 0.68 | 0.32 |
| mid | 41% | 1.22% | 1.12 | 0.33 |
| high | 37% | 1.10% | 0.94 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.028% | 0.9% | 2517 |
| AIMT@2015-08-06 |  | 0.028% | 0.9% | 936 |
| COKE@2004-01-02 | COKE | -0.028% | -0.9% | 2517 |
| WEN@2004-01-02 | WEN | 0.025% | 0.8% | 2307 |
| CMI@2004-01-02 | CMI | 0.021% | 0.7% | 2517 |
| DAR@2004-01-02 | DAR | -0.021% | -0.7% | 2517 |
| CPK@2004-01-02 | CPK | 0.020% | 0.7% | 2517 |
| ACXM@2004-01-02 | RAMP | 0.020% | 0.7% | 2517 |
| CVI@2007-10-23 | CVI | -0.019% | -0.6% | 2517 |
| NUE@2004-01-02 | NUE | 0.019% | 0.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00196 | 171.6% | 0.3359% | 1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00064 | 172.2% | 0.1099% | 0.4% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | -0.00237 | -42.7% | 0.1015% | 0.3% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.00263 | 38.3% | -0.1008% | -0.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00106 | -84.5% | 0.0892% | 0.3% | yes |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.00182 | -48.7% | -0.0888% | -0.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00089 | 95.2% | -0.0845% | -0.3% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00170 | 47.2% | -0.0802% | -0.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00061 | 130.0% | -0.0788% | -0.3% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00116 | 66.0% | 0.0768% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.98

- Top 1% of name-days: 16% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 2.00% against 2.01%).
- Against the market: long side 0.82% a year (Sharpe 0.59), short side 1.19% (Sharpe 0.74; positive = its names lagged the market); long share 41%. Raw: long 8.71%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.33% | 0.37 | 0.32 |
| mid | 53% | 1.07% | 1.06 | 0.33 |
| high | 30% | 0.61% | 0.57 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.027% | 1.3% | 2517 |
| PNFP@2004-01-02 | PNFP | -0.023% | -1.1% | 2517 |
| WERN@2004-01-02 | WERN | 0.023% | 1.1% | 2517 |
| CPK@2004-01-02 | CPK | 0.022% | 1.1% | 2517 |
| TTEK@2004-01-02 | TTEK | 0.020% | 1.0% | 2517 |
| WEN@2004-01-02 | WEN | 0.020% | 1.0% | 2307 |
| ALV@2004-01-02 | ALV | -0.019% | -0.9% | 2517 |
| SKX@2004-01-02 | SKX | -0.019% | -0.9% | 2517 |
| AERI@2013-10-25 | AERI | -0.018% | -0.9% | 1723 |
| AVY@2004-01-02 | AVY | 0.018% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00086 | 171.6% | 0.1484% | 0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00049 | 281.1% | -0.1389% | -0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00087 | 124.5% | 0.1089% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00061 | 130.4% | -0.0802% | -0.4% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.00130 | 59.8% | -0.0779% | -0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00078 | 95.2% | -0.0739% | -0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00044 | 168.1% | 0.0734% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00073 | 99.8% | 0.0731% | 0.4% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | -0.00167 | -42.7% | 0.0715% | 0.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00063 | 106.0% | -0.0662% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.34 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **7,968**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
