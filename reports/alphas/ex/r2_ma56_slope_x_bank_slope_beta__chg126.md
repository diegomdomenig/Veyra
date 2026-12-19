# r2_ma56_slope_x_bank_slope_beta__chg126

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): the 126-session change of the slope only.

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.40** |
| Sharpe, gross, unsmoothed | -0.46 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.50 / -0.57 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.42 / -0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 11% / 63% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.51 |
| IC t-stat (Newey-West, 10 lags) | -1.61 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -1.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.68 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | -1.40% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / -1.13% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.40 | -0.68 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.46 | -0.68 |
| residual Sharpe after momentum and reversal | -0.50 | -0.84 |
| Sharpe, gross, returns clipped at ±30% | -0.42 | -0.72 |
| rank IC x 100 | -0.07 | -0.13 |
| IC t-stat | -1.61 | -2.20 |
| P&L t-stat, gross, unsmoothed | -1.51 | -2.20 |
| Sharpe, gross, best-net half-life | -0.40 | -0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 | -0.97 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.40 | **-0.50** | 0.02 | 0.05 | 0.01 |
| unsmoothed (h0) | -0.46 | -0.57 | 0.02 | 0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.04 | 0.02 | -0.17 | 0.16 | -0.10 | 0.02 | -0.12 | -0.06 | -0.00 | 0.03 | -0.05 | 0.03 | -0.05 | -0.01 | 0.08 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | -0.46 | -2.22% | 0.95% | 7.5% |
| 2 | -1.05 | -0.57 | -2.35% | 0.82% | 6.5% |
| 5 | -1.03 | -0.63 | -2.28% | 0.65% | 5.2% |
| 10 | -0.98 | -0.64 | -2.16% | 0.51% | 4.1% |
| 20 | -0.87 | -0.56 | -1.87% | 0.41% | 3.3% |
| 40 | -0.80 | -0.52 | -1.69% | 0.35% | 2.7% |
| 60 | -0.68 | -0.40 | -1.40% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.09 | -0.09 | -0.10 | -0.09 | -0.08 | -0.08 | -0.08 | -0.09 | -0.09 | -0.08 | -0.06 | -0.06 | -0.07 | -0.06 | -0.08 | -0.07 | -0.06 | -0.05 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | -0.19 | -0.46 | 0.51 | -0.24 | -0.19 | -0.46 |
| 2013 | 0.12 | 0.32 | -0.03 | 0.80 | 0.24 | 0.32 | -0.03 |
| 2014 | -0.25 | 1.57 | 1.25 | -0.93 | -1.98 | 1.57 | 1.25 |
| 2015 | -0.08 | -1.36 | -1.67 | -0.43 | -1.22 | -1.36 | -1.67 |
| 2016 | -0.27 | -1.77 | -2.03 | -1.45 | -1.79 | -1.77 | -2.03 |
| 2017 | 0.01 | -0.81 | -1.21 | -0.12 | -0.82 | -0.81 | -1.21 |
| 2018 | 0.01 | -0.16 | -0.48 | 0.24 | -0.35 | -0.16 | -0.48 |
| 2019 | -0.09 | 0.01 | -0.27 | -0.18 | -0.60 | 0.01 | -0.27 |
| 2020 | -0.12 | -0.99 | -1.19 | -1.47 | -1.75 | -0.99 | -1.19 |
| 2021 | -0.01 | 0.22 | -0.06 | -0.08 | -0.70 | 0.22 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.40

- Top 1% of name-days: 51% of the gross P&L (11% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe -0.42 (return a year -0.85% against -0.83%).
- Against the market: long side 0.27% a year (Sharpe 0.06), short side -1.13% (Sharpe -0.23; positive = its names lagged the market); long share -32%. Raw: long 8.16%, short -8.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | -0.14% | -0.10 | 0.40 |
| mid | 70% | -0.58% | -0.40 | 0.33 |
| high | 13% | -0.11% | -0.08 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LC@2014-12-11 | LC | 0.150% | -18.0% | 232 |
| FITB@2004-01-02 | FITB | -0.146% | 17.6% | 2517 |
| COWN@2006-07-13 | COWN | -0.145% | 17.4% | 442 |
| EWBC@2004-01-02 | EWBC | 0.144% | -17.3% | 2517 |
| ZION@2004-01-02 | ZION | -0.140% | 16.9% | 2517 |
| TCBI@2004-01-02 | TCBI | -0.139% | 16.7% | 2517 |
| HBHC@2004-01-02 | HWC | -0.127% | 15.2% | 2517 |
| BPOP@2004-01-02 | BPOP | -0.121% | 14.6% | 2412 |
| FII@2004-01-02 | FHI | -0.121% | 14.5% | 2517 |
| SIVB@2004-01-02 | SIVB | 0.120% | -14.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00722 | 92.6% | 0.6688% | -8.0% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01037 | 47.8% | 0.4957% | -6.0% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.00803 | 44.0% | -0.3537% | 4.3% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | -0.00721 | 47.9% | -0.3458% | 4.2% |  |
| 2020-03-13 | AMTD@2004-01-02 | AMTD | -0.01781 | 19.2% | -0.3422% | 4.1% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00675 | 50.4% | 0.3407% | -4.1% |  |
| 2014-06-05 | ABP@2004-01-02 | AXAS | 0.02546 | 12.5% | 0.3176% | -3.8% |  |
| 2020-03-19 | FNB@2004-01-02 | FNB | 0.01166 | 26.4% | 0.3083% | -3.7% |  |
| 2021-11-03 | MNDL@2013-06-12 | APPS | -0.01589 | -19.0% | 0.3020% | -3.6% |  |
| 2020-03-19 | WTFC@2004-01-02 | WTFC | -0.01239 | 24.4% | -0.3017% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.46

- Top 1% of name-days: 65% of the gross P&L (11% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe -0.50 (return a year -1.09% against -1.02%).
- Against the market: long side 0.18% a year (Sharpe 0.04), short side -1.21% (Sharpe -0.25; positive = its names lagged the market); long share -18%. Raw: long 8.06%, short -9.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | -0.21% | -0.14 | 0.39 |
| mid | 24% | -0.24% | -0.16 | 0.33 |
| high | 55% | -0.56% | -0.35 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZION@2004-01-02 | ZION | -0.152% | 14.9% | 2511 |
| EWBC@2004-01-02 | EWBC | 0.131% | -12.9% | 2511 |
| FITB@2004-01-02 | FITB | -0.126% | 12.4% | 2511 |
| FBC@2004-01-02 | FBC | -0.126% | 12.3% | 2260 |
| MOH@2004-01-02 | MOH | 0.124% | -12.2% | 2511 |
| AVZ@2004-01-02 | IVZ | 0.120% | -11.8% | 2511 |
| HBAN@2004-01-02 | HBAN | -0.118% | 11.6% | 2511 |
| FII@2004-01-02 | FHI | -0.118% | 11.6% | 2511 |
| SIVB@2004-01-02 | SIVB | 0.115% | -11.4% | 2511 |
| COWN@2006-07-13 | COWN | -0.115% | 11.3% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00687 | 92.6% | 0.6366% | -6.3% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01175 | 47.9% | 0.5635% | -5.5% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01035 | 47.8% | 0.4950% | -4.9% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00625 | 50.4% | 0.3150% | -3.1% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | 0.00793 | 37.3% | 0.2959% | -2.9% |  |
| 2018-01-22 | VR@2007-07-25 | VR | 0.00657 | 44.0% | 0.2892% | -2.8% |  |
| 2020-03-18 | ECPG@2004-01-02 | ECPG | 0.00744 | -38.7% | -0.2880% | 2.8% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00526 | -54.7% | -0.2880% | 2.8% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00643 | -42.9% | -0.2757% | 2.7% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | -0.00732 | -34.7% | 0.2538% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.15 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **73,215**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
