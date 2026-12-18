# r2_ow23_forced_vs_chosen_selling__chosen_cdown

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); chosen leg alone, only names whose quarter sector-relative return < 0.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.16 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.31 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -201% / 16% / -22% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 1.17 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 0.61% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.17 | 0.11 |
| residual Sharpe after momentum and reversal | 0.16 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.33 |
| rank IC x 100 | 0.12 | 0.15 |
| IC t-stat | 1.17 | 1.18 |
| P&L t-stat, gross, unsmoothed | 0.54 | 0.36 |
| Sharpe, gross, best-net half-life | 0.36 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.36 | **0.16** | 0.40 | -0.03 | 0.61 |
| unsmoothed (h0) | 0.17 | -0.09 | 0.37 | -0.03 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.13 | 0.14 | -0.06 | 0.03 | -0.10 | 0.77 | 0.04 | 0.30 | 0.12 | -0.25 | -0.29 | -0.22 | -0.24 | 0.18 | 0.62 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.17 | -0.55% | 0.69% | 5.5% |
| 2 | -0.15 | 0.19 | -0.35% | 0.54% | 4.3% |
| 5 | -0.09 | 0.23 | -0.21% | 0.48% | 3.8% |
| 10 | -0.04 | 0.26 | -0.10% | 0.44% | 3.5% |
| 20 | 0.00 | 0.28 | 0.00% | 0.40% | 3.2% |
| 40 | 0.06 | 0.33 | 0.15% | 0.35% | 2.8% |
| 60 | 0.11 | 0.36 | 0.25% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.12 | 0.09 | 0.08 | 0.10 | 0.12 | 0.12 | 0.09 | 0.12 | 0.10 | 0.10 | 0.07 | 0.05 | 0.05 | 0.03 | 0.03 | 0.02 | 0.00 | -0.00 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | -0.43 | -0.76 | -1.12 | -1.65 | -0.43 | -0.76 |
| 2013 | 0.00 | 0.06 | -0.31 | 0.26 | -0.33 | 0.06 | -0.31 |
| 2014 | -0.16 | 0.37 | 0.01 | 0.99 | 0.42 | 0.37 | 0.01 |
| 2015 | 0.23 | 1.05 | 0.86 | 0.68 | 0.33 | 1.05 | 0.86 |
| 2016 | -0.24 | -1.15 | -1.39 | -0.98 | -1.39 | -1.15 | -1.39 |
| 2017 | 0.26 | 0.41 | 0.12 | 0.02 | -0.46 | 0.41 | 0.12 |
| 2018 | 0.40 | 1.09 | 0.81 | 1.60 | 1.15 | 1.09 | 0.81 |
| 2019 | 0.15 | 0.04 | -0.22 | -0.56 | -1.03 | 0.04 | -0.22 |
| 2020 | 0.77 | 0.23 | 0.03 | 0.01 | -0.27 | 0.23 | 0.03 |
| 2021 | -0.17 | 1.84 | 1.58 | 0.81 | 0.43 | 1.84 | 1.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.36

- Top 1% of name-days: -201% of the gross P&L (16% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.71% against 0.83%).
- Against the market: long side 0.21% a year (Sharpe 0.21), short side 0.61% (Sharpe 0.35; positive = its names lagged the market); long share 26%. Raw: long 8.08%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.56% | 0.47 | 0.34 |
| mid | 36% | 0.30% | 0.28 | 0.34 |
| high | -4% | -0.03% | -0.02 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MYGN@2004-01-02 | MYGN | -0.049% | -5.9% | 2517 |
| COWN@2006-07-13 | COWN | -0.045% | -5.4% | 506 |
| EB@2018-09-20 | EB | -0.044% | -5.4% | 568 |
| FSLR@2006-11-17 | FSLR | -0.043% | -5.2% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.042% | -5.1% | 2517 |
| STRP@2013-08-01 |  | 0.041% | 5.0% | 565 |
| BLUE@2013-06-19 | BLUE | 0.040% | 4.8% | 1868 |
| BLI@2020-07-17 | BLI | 0.039% | 4.7% | 127 |
| GDOT@2010-07-22 | GDOT | -0.039% | -4.7% | 2517 |
| ETSY@2015-04-16 | ETSY | -0.039% | -4.7% | 1449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00166 | 172.2% | -0.2855% | -3.4% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00320 | 76.6% | -0.2451% | -3.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00107 | 199.7% | 0.2141% | 2.6% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | -0.00326 | 59.0% | -0.1923% | -2.3% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | -0.00260 | -71.8% | 0.1869% | 2.3% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | -0.00309 | 57.1% | -0.1763% | -2.1% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00188 | 92.8% | -0.1746% | -2.1% |  |
| 2019-08-16 | SLDB@2018-01-26 | SLDB | -0.00397 | 43.3% | -0.1716% | -2.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00131 | 130.0% | -0.1703% | -2.1% |  |
| 2020-10-29 | TCDA@2018-06-28 | TCDA | -0.00343 | -47.2% | 0.1617% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: -689% of the gross P&L (19% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.28% against 0.39%).
- Against the market: long side 0.16% a year (Sharpe 0.17), short side 0.24% (Sharpe 0.11; positive = its names lagged the market); long share 40%. Raw: long 8.02%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 168% | 0.65% | 0.54 | 0.33 |
| mid | 0% | 0.00% | 0.00 | 0.34 |
| high | -68% | -0.26% | -0.19 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.062% | 16.1% | 2014 |
| EB@2018-09-20 | EB | -0.058% | -15.0% | 568 |
| ACV@2004-01-02 | SBH | -0.057% | -14.7% | 2517 |
| WVE@2015-11-11 | WVE | -0.053% | -13.7% | 632 |
| CCXI@2012-02-08 | CCXI | -0.051% | -13.3% | 483 |
| MAXR@2017-10-10 | MAXR | 0.049% | 12.8% | 756 |
| BLUE@2013-06-19 | BLUE | 0.046% | 11.9% | 1868 |
| PRLB@2012-02-24 | PRLB | 0.045% | 11.6% | 2226 |
| NFLX@2004-01-02 | NFLX | -0.044% | -11.4% | 2517 |
| ESV@2004-01-02 |  | 0.043% | 11.3% | 1658 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00359 | 96.0% | -0.3447% | -9.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00191 | 171.6% | -0.3277% | -8.5% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00364 | 70.5% | -0.2571% | -6.7% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00381 | 65.2% | -0.2485% | -6.5% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00391 | 60.8% | -0.2379% | -6.2% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00384 | -61.8% | 0.2371% | 6.2% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | -0.00360 | 60.6% | -0.2181% | -5.7% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | -0.00360 | -60.4% | 0.2174% | 5.6% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | -0.00303 | -71.8% | 0.2174% | 5.6% |  |
| 2020-10-29 | TCDA@2018-06-28 | TCDA | -0.00432 | -47.2% | 0.2039% | 5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.12 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **25,174**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
