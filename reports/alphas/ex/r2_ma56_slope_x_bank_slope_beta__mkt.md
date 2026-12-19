# r2_ma56_slope_x_bank_slope_beta__mkt

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): the main neutralised to the market (and styles) only, so the SIC2 groups of the set (banks, brokers, insurers) rotate with the state too.

Family MA, catalogue idea MA56; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.25** |
| Sharpe, gross, unsmoothed | -0.39 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.23 / -0.39 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.27 / -0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 11% / -1% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -1.39 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0029 / -1.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.31 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -1.23% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / -0.72% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.70.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.25 | -0.63 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.39 | -0.77 |
| residual Sharpe after momentum and reversal | -0.23 | -0.70 |
| Sharpe, gross, returns clipped at ±30% | -0.27 | -0.65 |
| rank IC x 100 | -0.08 | -0.16 |
| IC t-stat | -1.39 | -2.28 |
| P&L t-stat, gross, unsmoothed | -1.31 | -2.59 |
| Sharpe, gross, best-net half-life | -0.25 | -0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.80 |
| best-net half-life | 40 | 60 |
| style R² | 0.04 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.25 | **-0.23** | -0.03 | 0.01 | 0.01 |
| unsmoothed (h0) | -0.39 | -0.39 | -0.04 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.01 | -0.02 | -0.07 | 0.06 | -0.07 | -0.09 | -0.04 | -0.09 | -0.00 | 0.08 | -0.01 | 0.04 | -0.04 | -0.07 | 0.04 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | -0.39 | -2.32% | 1.02% | 8.1% |
| 2 | -0.73 | -0.35 | -1.96% | 0.76% | 6.1% |
| 5 | -0.73 | -0.40 | -1.94% | 0.64% | 5.1% |
| 10 | -0.74 | -0.44 | -1.95% | 0.54% | 4.3% |
| 20 | -0.72 | -0.46 | -1.86% | 0.42% | 3.4% |
| 40 | -0.49 | -0.25 | -1.23% | 0.36% | 2.8% |
| 60 | -0.52 | -0.29 | -1.30% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.03 | -0.06 | -0.10 | -0.13 | -0.11 | -0.10 | -0.12 | -0.12 | -0.15 | -0.14 | -0.14 | -0.08 | -0.11 | -0.08 | -0.07 | -0.05 | -0.05 | -0.04 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -0.67 | -0.83 | -0.58 | -0.78 | -0.67 | -0.83 |
| 2013 | 0.22 | -1.97 | -2.31 | 1.20 | 0.48 | -1.97 | -2.31 |
| 2014 | -0.22 | 1.96 | 1.60 | 0.04 | -0.87 | 1.96 | 1.60 |
| 2015 | -0.16 | -0.38 | -0.65 | -0.93 | -1.77 | -0.38 | -0.65 |
| 2016 | -0.23 | -0.96 | -1.22 | -1.59 | -1.96 | -0.96 | -1.22 |
| 2017 | 0.17 | -0.94 | -1.29 | 0.45 | -0.06 | -0.94 | -1.29 |
| 2018 | 0.13 | -0.13 | -0.37 | 0.08 | -0.41 | -0.13 | -0.37 |
| 2019 | -0.21 | 0.14 | -0.10 | -0.97 | -1.28 | 0.14 | -0.10 |
| 2020 | -0.03 | 0.41 | 0.21 | -0.57 | -0.94 | 0.41 | 0.21 |
| 2021 | -0.24 | -0.30 | -0.49 | -0.29 | -0.57 | -0.30 | -0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.25

- Top 1% of name-days: 34% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe -0.27 (return a year -0.68% against -0.62%).
- Against the market: long side 0.09% a year (Sharpe 0.02), short side -0.72% (Sharpe -0.16; positive = its names lagged the market); long share -13%. Raw: long 7.97%, short -8.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | -0.03% | -0.02 | 0.40 |
| mid | 83% | -0.52% | -0.32 | 0.34 |
| high | 12% | -0.08% | -0.06 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FII@2004-01-02 | FHI | -0.160% | 25.7% | 2517 |
| EWBC@2004-01-02 | EWBC | 0.154% | -24.8% | 2517 |
| ZION@2004-01-02 | ZION | -0.139% | 22.3% | 2517 |
| SIVB@2004-01-02 | SIVB | 0.136% | -21.8% | 2517 |
| SC@2014-01-23 | SC | -0.129% | 20.6% | 1278 |
| CBG@2004-06-10 | CBRE | 0.128% | -20.6% | 2517 |
| MOH@2004-01-02 | MOH | 0.126% | -20.3% | 2517 |
| JLL@2004-01-02 | JLL | 0.125% | -20.0% | 2517 |
| COWN@2006-07-13 | COWN | -0.122% | 19.5% | 442 |
| FITB@2004-01-02 | FITB | -0.113% | 18.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.01026 | -54.7% | -0.5616% | 9.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00586 | 92.6% | 0.5426% | -8.7% |  |
| 2014-07-31 | EHTH@2006-10-13 | EHTH | -0.01289 | -34.6% | 0.4460% | -7.2% |  |
| 2012-02-16 | AEA@2004-12-16 | AEA | -0.01297 | 32.0% | -0.4148% | 6.7% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.00807 | 47.8% | 0.3858% | -6.2% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00646 | 50.4% | 0.3261% | -5.2% |  |
| 2020-02-05 | GHL@2004-05-06 | GHL | 0.01092 | 29.1% | 0.3183% | -5.1% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.00655 | 44.0% | -0.2884% | 4.6% |  |
| 2012-04-09 | MOH@2004-01-02 | MOH | 0.01026 | -26.7% | -0.2742% | 4.4% |  |
| 2015-06-23 | GDOT@2010-07-22 | GDOT | -0.00665 | 40.6% | -0.2696% | 4.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.39

- Top 1% of name-days: 9% of the gross P&L (11% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe -0.42 (return a year -1.13% against -1.04%).
- Against the market: long side -0.15% a year (Sharpe -0.03), short side -0.90% (Sharpe -0.20; positive = its names lagged the market); long share 15%. Raw: long 7.72%, short -8.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | 0.02% | 0.01 | 0.39 |
| mid | 99% | -1.03% | -0.63 | 0.34 |
| high | 3% | -0.03% | -0.02 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EHTH@2006-10-13 | EHTH | -0.200% | 19.2% | 1824 |
| EWBC@2004-01-02 | EWBC | 0.190% | -18.2% | 2517 |
| FII@2004-01-02 | FHI | -0.171% | 16.4% | 2517 |
| SIVB@2004-01-02 | SIVB | 0.143% | -13.7% | 2517 |
| COWN@2006-07-13 | COWN | -0.131% | 12.6% | 442 |
| JLL@2004-01-02 | JLL | 0.131% | -12.6% | 2517 |
| SC@2014-01-23 | SC | -0.128% | 12.3% | 1278 |
| ZION@2004-01-02 | ZION | -0.127% | 12.2% | 2517 |
| FITB@2004-01-02 | FITB | -0.119% | 11.4% | 2517 |
| MOH@2004-01-02 | MOH | 0.116% | -11.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.01262 | -54.7% | -0.6902% | 6.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00580 | 92.6% | 0.5372% | -5.2% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.00930 | 57.0% | -0.5301% | 5.1% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00817 | -62.8% | 0.5133% | -4.9% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.00804 | 47.9% | 0.3855% | -3.7% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.00780 | 47.8% | 0.3730% | -3.6% |  |
| 2015-06-23 | GDOT@2010-07-22 | GDOT | 0.00912 | 40.6% | 0.3698% | -3.5% |  |
| 2019-06-27 | HHCw@2010-11-05 | HHC | 0.00796 | 41.8% | 0.3322% | -3.2% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00615 | 50.4% | 0.3104% | -3.0% |  |
| 2020-03-18 | ECPG@2004-01-02 | ECPG | 0.00786 | -38.7% | -0.3043% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.22 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **73,845**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
