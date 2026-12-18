# r2_lc11_passenger_rev__both_hold5

As both, held 5 sessions with weights 1, .6, .4, .3, .2.

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.19** |
| Sharpe, gross, unsmoothed | -0.61 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.37 / -0.78 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.13 / -0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 220% / 41% / 146% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.34 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.91 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.10 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | -1.65% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.44% / -0.24% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.19 | -0.03 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.61 | -0.44 |
| residual Sharpe after momentum and reversal | -0.37 | -0.24 |
| Sharpe, gross, returns clipped at ±30% | -0.13 | 0.03 |
| rank IC x 100 | 0.06 | 0.01 |
| IC t-stat | 0.34 | 0.05 |
| P&L t-stat, gross, unsmoothed | -1.91 | -1.42 |
| Sharpe, gross, best-net half-life | -0.32 | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 | -0.56 |
| best-net half-life | 40 | 40 |
| style R² | 0.08 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.19 | **-0.37** | 0.01 | 0.18 | 0.04 |
| unsmoothed (h0) | -0.61 | -0.78 | 0.05 | 0.22 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.11 | -0.05 | 0.04 | -0.02 | 0.01 | -0.20 | -0.11 | -0.01 | -0.09 | 0.06 | 0.10 | 0.11 | 0.12 | -0.04 | 0.08 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.14 | -0.61 | -10.32% | 7.13% | 56.6% |
| 2 | -1.38 | -0.26 | -5.28% | 4.05% | 32.2% |
| 5 | -1.10 | -0.19 | -3.39% | 2.56% | 20.3% |
| 10 | -0.91 | -0.19 | -2.42% | 1.66% | 13.2% |
| 20 | -0.78 | -0.21 | -1.80% | 1.06% | 8.4% |
| 40 | -0.77 | -0.32 | -1.65% | 0.71% | 5.7% |
| 60 | -0.81 | -0.42 | -1.74% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.13 | 0.11 | -0.02 | 0.13 | 0.11 | 0.17 | 0.11 | -0.14 | -0.24 | -0.21 | -0.03 | 0.01 | 0.07 | 0.07 | -0.04 | -0.04 | 0.01 | 0.06 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.46 | 2.11 | 0.98 | -0.11 | -2.04 | 1.53 | 0.90 |
| 2013 | -0.30 | -0.65 | -1.81 | -0.26 | -2.12 | -0.22 | -0.75 |
| 2014 | 0.07 | -0.29 | -1.61 | -0.51 | -2.89 | -0.15 | -0.86 |
| 2015 | -0.39 | 0.39 | -0.69 | -1.31 | -3.17 | -0.74 | -1.31 |
| 2016 | 1.20 | 0.41 | -0.77 | -1.01 | -3.15 | 0.55 | 0.01 |
| 2017 | 0.81 | 2.10 | 0.92 | 2.34 | 0.39 | 1.91 | 1.36 |
| 2018 | 0.51 | 0.64 | -0.47 | -0.06 | -1.86 | 0.18 | -0.40 |
| 2019 | 0.54 | -1.28 | -2.31 | -1.93 | -3.69 | -0.55 | -1.07 |
| 2020 | -0.84 | -1.59 | -2.19 | -1.49 | -2.64 | -0.67 | -1.04 |
| 2021 | -0.54 | -1.28 | -1.84 | -1.02 | -1.88 | -2.24 | -2.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.19

- Top 1% of name-days: 220% of the gross P&L (41% of the absolute contributions); top 10 names: 146%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.37% against -0.58%).
- Against the market: long side -0.78% a year (Sharpe -0.32), short side 0.22% (Sharpe 0.08; positive = its names lagged the market); long share 139%. Raw: long 7.05%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | -0.23% | -0.16 | 0.20 |
| mid | 42% | -0.24% | -0.13 | 0.25 |
| high | 18% | -0.10% | -0.04 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.217% | -37.4% | 695 |
| APPY@2007-08-28 | RIOT | -0.190% | 32.8% | 439 |
| APHA@2018-11-02 |  | -0.189% | 32.7% | 143 |
| TLRY@2018-07-19 | TLRY | -0.167% | 28.9% | 588 |
| MRNA@2018-12-07 | MRNA | -0.132% | 22.7% | 525 |
| IPOA@2017-09-29 | SPCE | -0.130% | 22.4% | 545 |
| XRX@2004-01-02 | XRX | -0.128% | 22.1% | 2517 |
| EBS@2006-11-15 | EBS | -0.126% | 21.8% | 2517 |
| CCL@2004-01-02 | CCL | -0.120% | 20.7% | 2517 |
| CGC@2018-05-24 | CGC | 0.120% | -20.7% | 652 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.02684 | 68.6% | -1.8416% | 31.8% |  |
| 2021-08-09 | AXSM@2015-11-19 | AXSM | -0.03249 | -46.5% | 1.5108% | -26.1% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.01348 | 108.3% | -1.4595% | 25.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.01226 | 96.0% | -1.1763% | 20.3% |  |
| 2020-05-29 | CGC@2018-05-24 | CGC | -0.04294 | -20.0% | 0.8600% | -14.9% |  |
| 2021-01-07 | APPY@2007-08-28 | RIOT | -0.04437 | 17.8% | -0.7916% | 13.7% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | -0.01353 | 57.2% | -0.7740% | 13.4% |  |
| 2021-06-03 | KOSS@2004-01-02 | KOSS | -0.03168 | -24.3% | 0.7694% | -13.3% |  |
| 2018-05-01 | PNR@2004-01-02 | PNR | 0.02164 | -33.4% | -0.7223% | 12.5% |  |
| 2021-01-14 | APHA@2018-11-02 | APHA | -0.03087 | 21.1% | -0.6513% | 11.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.61

- Top 1% of name-days: 106% of the gross P&L (52% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe -0.52 (return a year -2.30% against -2.94%).
- Against the market: long side -2.88% a year (Sharpe -0.83), short side 0.05% (Sharpe 0.01; positive = its names lagged the market); long share 102%. Raw: long 4.86%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | -0.33% | -0.14 | 0.22 |
| mid | 59% | -1.73% | -0.59 | 0.26 |
| high | 30% | -0.88% | -0.24 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.405% | -13.8% | 695 |
| KOSS@2004-01-02 | KOSS | -0.353% | 12.0% | 169 |
| CGC@2018-05-24 | CGC | 0.240% | -8.2% | 652 |
| NVDA@2004-01-02 | NVDA | -0.223% | 7.6% | 2517 |
| SAVE@2011-05-26 | SAVE | 0.211% | -7.2% | 2412 |
| CCXI@2012-02-08 | CCXI | -0.193% | 6.6% | 483 |
| WDC@2004-01-02 | WDC | -0.193% | 6.6% | 2517 |
| RAD@2004-01-02 | RAD | 0.192% | -6.5% | 1488 |
| CD@2004-01-02 | CAR | -0.176% | 6.0% | 2517 |
| QCOM@2004-01-02 | QCOM | -0.174% | 5.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.05820 | 68.6% | -3.9935% | 13.6% |  |
| 2021-08-09 | AXSM@2015-11-19 | AXSM | -0.07294 | -46.5% | 3.3918% | -11.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.03077 | 96.0% | -2.9532% | 10.1% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.02348 | 108.3% | -2.5428% | 8.7% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.02904 | 52.1% | -1.5135% | 5.2% |  |
| 2020-06-24 | UBER@2019-05-10 | UBER | -0.19309 | -7.8% | 1.5132% | -5.2% |  |
| 2021-06-03 | KOSS@2004-01-02 | KOSS | -0.05763 | -24.3% | 1.3998% | -4.8% |  |
| 2020-05-07 | PYPL@2015-07-20 | PYPL | -0.08899 | 14.0% | -1.2470% | 4.2% |  |
| 2018-05-01 | PNR@2004-01-02 | PNR | 0.03701 | -33.4% | -1.2356% | 4.2% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | -0.02048 | 57.2% | -1.1713% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.05 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **14,548**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
