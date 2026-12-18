# r2_fq16_loss_firm_rd_driven__ctrl_oi_nord

Control: operating income / average assets among loss firms that tag no R&D (does loss size sort the failing firms?).

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.53 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.51 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 13% / 26% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.19 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 1.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.99 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 2.29% |
| daily turnover | 4.6% |
| cost-model cost a year | 4.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.93% / 4.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 5% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.58 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.33 | 0.36 |
| residual Sharpe after momentum and reversal | 0.53 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.63 |
| rank IC x 100 | 0.26 | 0.48 |
| IC t-stat | 1.19 | 2.04 |
| P&L t-stat, gross, unsmoothed | 0.99 | 1.13 |
| Sharpe, gross, best-net half-life | 0.50 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.48 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.53** | -0.13 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.33 | 0.41 | -0.17 | -0.10 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.10 | 0.01 | -0.01 | -0.01 | -0.07 | -0.01 | -0.16 | 0.04 | 0.12 | 0.15 | 0.24 | 0.13 | -0.11 | 0.08 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.33 | 1.26% | 0.89% | 7.0% |
| 2 | 0.22 | 0.35 | 1.55% | 0.73% | 5.8% |
| 5 | 0.29 | 0.42 | 2.04% | 0.68% | 5.4% |
| 10 | 0.36 | 0.49 | 2.49% | 0.66% | 5.2% |
| 20 | 0.34 | 0.48 | 2.33% | 0.63% | 5.0% |
| 40 | 0.32 | 0.45 | 2.06% | 0.59% | 4.7% |
| 60 | 0.37 | 0.50 | 2.29% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.29 | 0.31 | 0.30 | 0.29 | 0.29 | 0.28 | 0.29 | 0.29 | 0.32 | 0.43 | 0.38 | 0.39 | 0.37 | 0.38 | 0.41 | 0.48 | 0.44 | 0.50 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.71 | 0.24 | 0.12 | 0.02 | -0.14 | 0.24 | 0.12 |
| 2013 | 1.03 | 2.31 | 2.17 | 1.75 | 1.59 | 2.31 | 2.17 |
| 2014 | 1.89 | 1.29 | 1.17 | 2.21 | 2.06 | 1.29 | 1.17 |
| 2015 | 0.20 | -1.49 | -1.64 | -0.51 | -0.68 | -1.49 | -1.64 |
| 2016 | -0.64 | -0.65 | -0.79 | -0.88 | -1.04 | -0.65 | -0.79 |
| 2017 | 0.09 | 0.69 | 0.55 | 0.28 | 0.12 | 0.69 | 0.55 |
| 2018 | -0.90 | -0.69 | -0.84 | -1.40 | -1.57 | -0.69 | -0.84 |
| 2019 | 0.79 | 2.15 | 2.02 | 1.30 | 1.15 | 2.15 | 2.02 |
| 2020 | -0.11 | 0.20 | 0.07 | -0.78 | -0.91 | 0.20 | 0.07 |
| 2021 | 1.24 | 1.27 | 1.11 | 1.50 | 1.31 | 1.27 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: 21% of the gross P&L (13% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 3.02% against 3.12%).
- Against the market: long side -0.93% a year (Sharpe -0.12), short side 4.04% (Sharpe 0.57; positive = its names lagged the market); long share -30%. Raw: long 6.89%, short -3.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.08% | -0.02 | 0.33 |
| mid | 74% | 2.32% | 0.51 | 0.35 |
| high | 28% | 0.88% | 0.24 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.650% | 20.9% | 639 |
| TSRO@2012-06-28 |  | -0.554% | -17.8% | 1407 |
| ANGI@2011-11-17 | ANGI | 0.458% | 14.7% | 874 |
| W@2014-10-02 | W | -0.450% | -14.4% | 1458 |
| OIS@2004-01-02 | OIS | -0.410% | -13.1% | 783 |
| MPET@2004-01-02 | TELL | 0.388% | 12.4% | 522 |
| EVH@2015-06-05 | EVH | -0.370% | -11.9% | 1199 |
| GME@2004-01-02 | GME | 0.368% | 11.8% | 666 |
| CLR@2007-05-15 | CLR | 0.363% | 11.6% | 709 |
| VRX@2004-01-02 | BHC | 0.360% | 11.5% | 1666 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.02688 | 87.0% | 2.3382% | 7.5% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.04477 | 51.7% | 2.3138% | 7.4% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.02466 | 86.9% | -2.1424% | -6.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.01818 | 108.0% | -1.9641% | -6.3% |  |
| 2020-02-28 | MPET@2004-01-02 | TELL | -0.03314 | -51.0% | 1.6910% | 5.4% |  |
| 2012-01-26 | CRK@2004-01-02 | CRK | 0.16183 | -9.3% | -1.5081% | -4.8% |  |
| 2012-02-24 | OEH@2004-01-02 | OEH | 0.11983 | 12.5% | 1.5029% | 4.8% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.02126 | 70.5% | 1.4986% | 4.8% |  |
| 2020-03-20 | FRGIV@2012-04-26 | FRGI | -0.02777 | 47.0% | -1.3052% | -4.2% |  |
| 2020-03-09 | OIS@2004-01-02 | OIS | 0.02734 | -47.4% | -1.2954% | -4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: 93% of the gross P&L (13% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 2.36% against 2.40%).
- Against the market: long side -1.93% a year (Sharpe -0.23), short side 4.35% (Sharpe 0.54; positive = its names lagged the market); long share -80%. Raw: long 5.88%, short -3.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.57% | 0.13 | 0.32 |
| mid | 61% | 1.47% | 0.27 | 0.36 |
| high | 15% | 0.35% | 0.09 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 | CWEI | 0.619% | 25.8% | 479 |
| ANGI@2011-11-17 | ANGI | 0.585% | 24.4% | 696 |
| TSRO@2012-06-28 |  | -0.515% | -21.5% | 1407 |
| EQT@2004-01-02 | EQT | -0.469% | -19.6% | 864 |
| CLVS@2011-11-16 | CLVS | 0.464% | 19.4% | 1846 |
| MGG@2004-01-02 | MGM | -0.436% | -18.2% | 203 |
| CLR@2007-05-15 | CLR | 0.434% | 18.1% | 589 |
| X@2004-01-02 | X | -0.381% | -15.9% | 1116 |
| TWOU@2014-03-28 | TWOU | -0.379% | -15.8% | 1595 |
| CRK@2004-01-02 | CRK | -0.378% | -15.8% | 797 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.05495 | 51.7% | 2.8398% | 11.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.03226 | 87.0% | 2.8063% | 11.7% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.03111 | 86.9% | -2.7031% | -11.3% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | -0.03174 | 58.5% | -1.8561% | -7.8% |  |
| 2020-03-24 | BKD@2005-11-22 | BKD | 0.04111 | 41.0% | 1.6851% | 7.0% |  |
| 2012-02-15 | DF@2004-01-02 | DF | 0.16065 | 10.3% | 1.6553% | 6.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.01522 | 108.0% | -1.6438% | -6.9% |  |
| 2020-03-16 | BKD@2005-11-22 | BKD | 0.04356 | -36.0% | -1.5670% | -6.5% |  |
| 2012-01-26 | CRK@2004-01-02 | CRK | 0.15022 | -9.3% | -1.4000% | -5.9% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.01878 | 70.5% | 1.3239% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 1.52 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **30,200**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
