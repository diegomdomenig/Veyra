# r2_sh1_svr_level_structural__w252

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 252 sessions (variant a).

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.48 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 8% / 11% / 0% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.86 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.98 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.41% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.76 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.68 | 0.75 |
| residual Sharpe after momentum and reversal | 0.48 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.78 |
| rank IC x 100 | 0.06 | 0.13 |
| IC t-stat | 0.86 | 1.71 |
| P&L t-stat, gross, unsmoothed | 1.98 | 2.23 |
| Sharpe, gross, best-net half-life | 0.68 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.45 |
| best-net half-life | 5 | 5 |
| style R² | 0.24 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.69 | **0.48** | 0.07 | 0.08 | 0.07 |
| unsmoothed (h0) | 0.68 | 0.50 | 0.07 | 0.06 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.02 | -0.13 | -0.02 | 0.10 | -0.18 | 0.19 | -0.30 | 0.19 | 0.08 | -0.13 | 0.03 | 0.07 | 0.04 | 0.07 | 0.24 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.68 | 0.36% | 0.44% | 3.5% |
| 2 | 0.32 | 0.69 | 0.51% | 0.32% | 2.5% |
| 5 | 0.34 | 0.68 | 0.54% | 0.29% | 2.3% |
| 10 | 0.34 | 0.67 | 0.53% | 0.27% | 2.1% |
| 20 | 0.32 | 0.64 | 0.49% | 0.25% | 2.0% |
| 40 | 0.27 | 0.59 | 0.42% | 0.25% | 2.0% |
| 60 | 0.25 | 0.56 | 0.38% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.06 | 0.05 | 0.05 | 0.05 | 0.06 | 0.06 | 0.05 | 0.05 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.03 | 0.03 | 0.03 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 2.21 | 1.67 | 2.22 | 1.56 | 2.19 | 1.69 |
| 2013 | -0.03 | 0.33 | -0.27 | 0.34 | -0.39 | 0.35 | -0.21 |
| 2014 | 0.04 | 2.11 | 1.62 | 2.12 | 1.53 | 2.08 | 1.62 |
| 2015 | -0.01 | 1.20 | 0.71 | 1.20 | 0.62 | 1.19 | 0.73 |
| 2016 | 0.32 | 1.03 | 0.66 | 1.11 | 0.67 | 0.94 | 0.59 |
| 2017 | 0.23 | 2.08 | 1.64 | 2.19 | 1.66 | 2.01 | 1.60 |
| 2018 | -0.46 | -0.21 | -0.58 | -0.24 | -0.70 | -0.18 | -0.54 |
| 2019 | 0.21 | 2.32 | 1.84 | 2.36 | 1.79 | 2.22 | 1.78 |
| 2020 | -0.28 | -1.10 | -1.34 | -1.33 | -1.63 | -0.98 | -1.20 |
| 2021 | 0.30 | 0.62 | 0.33 | 0.63 | 0.28 | 0.60 | 0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.69

- Top 1% of name-days: 8% of the gross P&L (11% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.06% against 1.08%).
- Against the market: long side 0.66% a year (Sharpe 0.79), short side 0.42% (Sharpe 0.49; positive = its names lagged the market); long share 61%. Raw: long 8.53%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 117% | 1.26% | 0.81 | 0.34 |
| mid | -29% | -0.32% | -0.24 | 0.34 |
| high | 13% | 0.13% | 0.21 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.037% | -3.4% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.037% | -3.4% | 2517 |
| WAL@2005-06-30 | WAL | 0.036% | 3.3% | 2517 |
| TWP@2004-01-02 | TREX | -0.035% | -3.2% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.035% | 3.2% | 1910 |
| GME@2004-01-02 | GME | 0.034% | 3.1% | 2283 |
| CTRN@2005-05-18 | CTRN | 0.033% | 3.1% | 2502 |
| NXPI@2010-08-06 | NXPI | 0.032% | 2.9% | 2517 |
| SYNA@2004-01-02 | SYNA | -0.030% | -2.8% | 2517 |
| Z@2011-07-20 | Z | -0.029% | -2.7% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00079 | 230.9% | 0.1831% | 1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00060 | 281.1% | 0.1680% | 1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00042 | 295.4% | 0.1251% | 1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00110 | 112.2% | -0.1232% | -1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00095 | 110.5% | -0.1053% | -1.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00099 | 106.0% | 0.1051% | 1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00075 | 134.8% | 0.1015% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00080 | 121.7% | -0.0976% | -0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00075 | 120.1% | -0.0899% | -0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00080 | 112.4% | -0.0896% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 2% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.04% against 1.05%).
- Against the market: long side 0.63% a year (Sharpe 0.76), short side 0.42% (Sharpe 0.49; positive = its names lagged the market); long share 60%. Raw: long 8.51%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 119% | 1.25% | 0.80 | 0.34 |
| mid | -32% | -0.34% | -0.26 | 0.34 |
| high | 13% | 0.14% | 0.22 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.041% | 3.9% | 2283 |
| CD@2004-01-02 | CAR | -0.036% | -3.5% | 2517 |
| WAL@2005-06-30 | WAL | 0.036% | 3.4% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.035% | 3.3% | 1910 |
| EXAS@2004-01-02 | EXAS | -0.035% | -3.3% | 2516 |
| TWP@2004-01-02 | TREX | -0.035% | -3.3% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.033% | 3.1% | 2498 |
| NXPI@2010-08-06 | NXPI | 0.032% | 3.0% | 2517 |
| SYNA@2004-01-02 | SYNA | -0.030% | -2.9% | 2517 |
| Z@2011-07-20 | Z | -0.030% | -2.8% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00079 | 230.9% | 0.1823% | 1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00055 | 281.1% | 0.1553% | 1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00099 | 134.8% | 0.1329% | 1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00110 | 112.2% | -0.1231% | -1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00040 | 295.4% | 0.1175% | 1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00096 | 110.5% | -0.1060% | -1.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00099 | 106.0% | 0.1053% | 1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00085 | 121.7% | -0.1039% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00050 | 193.5% | -0.0975% | -0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00082 | 112.4% | -0.0926% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.08 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **15,248**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
