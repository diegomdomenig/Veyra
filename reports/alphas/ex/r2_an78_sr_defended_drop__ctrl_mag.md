# r2_an78_sr_defended_drop__ctrl_mag

Control: the main's events scored by the size of the fall (-z[d]) instead of the verdict, gated z (is the verdict a proxy for the fall?).

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.07** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.07 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.03 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -276% / 24% / -361% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -1.32 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0027 / -1.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.93% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / -0.43% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.07 | -0.05 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.22 | -0.05 |
| residual Sharpe after momentum and reversal | -0.07 | -0.16 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | -0.12 |
| rank IC x 100 | -0.06 | -0.08 |
| IC t-stat | -1.32 | -1.55 |
| P&L t-stat, gross, unsmoothed | -0.73 | -0.15 |
| Sharpe, gross, best-net half-life | -0.07 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 | -0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.07 | **-0.07** | -0.09 | 0.05 | 0.04 |
| unsmoothed (h0) | -0.22 | -0.30 | -0.06 | 0.20 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.02 | -0.18 | 0.06 | -0.02 | -0.09 | -0.18 | -0.08 | -0.04 | 0.07 | 0.09 | 0.14 | 0.14 | 0.10 | -0.07 | 0.08 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | -0.22 | -6.77% | 5.01% | 39.8% |
| 2 | -1.04 | -0.44 | -5.68% | 3.05% | 24.2% |
| 5 | -1.10 | -0.59 | -5.01% | 2.10% | 16.7% |
| 10 | -1.01 | -0.54 | -3.67% | 1.44% | 11.5% |
| 20 | -0.75 | -0.33 | -2.15% | 0.95% | 7.5% |
| 40 | -0.52 | -0.14 | -1.24% | 0.65% | 5.2% |
| 60 | -0.42 | -0.07 | -0.93% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.10 | -0.06 | -0.09 | -0.06 | -0.02 | -0.05 | -0.05 | -0.04 | -0.06 | 0.01 | 0.01 | 0.01 | 0.03 | 0.03 | 0.02 | 0.06 | 0.01 | -0.06 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.24 | -0.14 | -0.39 | -1.22 | 0.24 | -0.14 |
| 2013 | 0.01 | 0.43 | -0.02 | 1.88 | 0.82 | 0.43 | -0.02 |
| 2014 | -0.09 | -0.02 | -0.36 | -0.33 | -1.14 | -0.02 | -0.36 |
| 2015 | 0.02 | -1.05 | -1.38 | -0.19 | -0.75 | -1.05 | -1.38 |
| 2016 | -0.04 | -0.55 | -0.89 | -0.52 | -1.43 | -0.55 | -0.89 |
| 2017 | -0.17 | -0.92 | -1.32 | -0.27 | -1.20 | -0.92 | -1.32 |
| 2018 | 0.03 | -1.16 | -1.61 | -0.00 | -0.94 | -1.16 | -1.61 |
| 2019 | -0.17 | 1.00 | 0.67 | -0.16 | -1.17 | 1.00 | 0.67 |
| 2020 | -0.14 | -0.60 | -0.92 | -0.31 | -0.96 | -0.60 | -0.92 |
| 2021 | -0.12 | 1.73 | 1.40 | -1.20 | -1.85 | 1.73 | 1.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.07

- Top 1% of name-days: -276% of the gross P&L (24% of the absolute contributions); top 10 names: -361%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.06% against -0.14%).
- Against the market: long side 0.29% a year (Sharpe 0.15), short side -0.43% (Sharpe -0.23; positive = its names lagged the market); long share -205%. Raw: long 8.16%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -99% | 0.14% | 0.11 | 0.23 |
| mid | -300% | 0.44% | 0.30 | 0.33 |
| high | 499% | -0.72% | -0.51 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.101% | -69.6% | 1619 |
| VRX@2004-01-02 | BHC | -0.101% | 69.5% | 2517 |
| VVUS@2004-01-02 | VVUS | 0.091% | -63.0% | 628 |
| MAXR@2017-10-10 | MAXR | 0.090% | -62.4% | 731 |
| CZN@2004-01-02 | FTR | 0.090% | -62.1% | 333 |
| CCXI@2012-02-08 | CCXI | 0.090% | -62.1% | 165 |
| DKS@2004-01-02 | DKS | 0.088% | -60.5% | 2511 |
| CMG@2006-01-26 | CMG | -0.087% | 60.3% | 2433 |
| GSKY@2018-05-24 | GSKY | 0.081% | -55.9% | 187 |
| IMMU@2004-01-02 |  | 0.081% | -55.5% | 467 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00300 | 295.4% | 0.8863% | -61.2% |  |
| 2019-08-06 | GSKY@2018-05-24 | GSKY | -0.01992 | -34.4% | 0.6851% | -47.3% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | 0.01018 | -60.6% | -0.6165% | 42.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00698 | -87.3% | 0.6094% | -42.1% | yes |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00809 | 67.6% | -0.5471% | 37.8% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00688 | 78.6% | 0.5407% | -37.3% |  |
| 2014-08-08 | TKMR@2010-11-15 | TKMR | -0.01106 | 45.1% | -0.4985% | 34.4% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.00926 | 50.0% | -0.4631% | 32.0% |  |
| 2014-11-05 | ENPH@2012-03-30 | ENPH | -0.02023 | -22.8% | 0.4603% | -31.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00534 | 74.6% | 0.3980% | -27.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: -18% of the gross P&L (16% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -1.84% against -1.51%).
- Against the market: long side 1.20% a year (Sharpe 0.20), short side -2.71% (Sharpe -0.54; positive = its names lagged the market); long share -80%. Raw: long 8.68%, short -10.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -128% | 1.93% | 0.48 | 0.21 |
| mid | 120% | -1.81% | -0.42 | 0.32 |
| high | 108% | -1.63% | -0.40 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MSTR@2004-01-02 | MSTR | -0.585% | 38.8% | 103 |
| FXCM@2010-12-02 | FXCM | 0.549% | -36.4% | 30 |
| INSM@2004-01-02 | INSM | -0.345% | 22.9% | 82 |
| WVE@2015-11-11 | WVE | 0.343% | -22.8% | 72 |
| VRTX@2004-01-02 | VRTX | 0.307% | -20.3% | 147 |
| TCDA@2018-06-28 | TCDA | 0.298% | -19.7% | 44 |
| ZFGN@2014-06-19 | ZFGN | -0.275% | 18.2% | 51 |
| MMR@2004-01-02 | MMR | 0.268% | -17.8% | 37 |
| AAVL@2014-07-31 | ADVM | -0.262% | 17.4% | 42 |
| RVNC@2014-02-06 | RVNC | -0.261% | 17.3% | 46 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-21 | FXCM@2010-12-02 | FXCM | 0.10552 | 45.6% | 4.8145% | -31.9% |  |
| 2015-01-22 | FXCM@2010-12-02 | FXCM | 0.11570 | 33.0% | 3.8236% | -25.4% |  |
| 2015-01-23 | FXCM@2010-12-02 | FXCM | 0.13597 | -23.5% | -3.2019% | 21.2% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.06187 | -50.7% | -3.1375% | 20.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.03490 | 87.0% | 3.0361% | -20.1% |  |
| 2021-10-18 | RVNC@2014-02-06 | RVNC | 0.06811 | -39.2% | -2.6693% | 17.7% |  |
| 2014-06-24 | VRTX@2004-01-02 | VRTX | 0.06549 | 40.4% | 2.6468% | -17.6% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | 0.06415 | 35.7% | 2.2907% | -15.2% |  |
| 2018-07-24 | NVRO@2014-11-06 | NVRO | 0.07511 | -26.3% | -1.9754% | 13.1% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.03690 | -51.9% | 1.9133% | -12.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.09 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **94,159**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
