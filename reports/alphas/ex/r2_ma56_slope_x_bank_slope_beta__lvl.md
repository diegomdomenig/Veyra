# r2_ma56_slope_x_bank_slope_beta__lvl

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): the level of the slope only (its z-score over 720 sessions).

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.09** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.25 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.04 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 280% / 11% / -127% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.82 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / -0.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | -0.15 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.06 | -0.15 |
| residual Sharpe after momentum and reversal | 0.25 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | -0.19 |
| rank IC x 100 | -0.04 | -0.04 |
| IC t-stat | -0.82 | -0.67 |
| P&L t-stat, gross, unsmoothed | -0.19 | -0.48 |
| Sharpe, gross, best-net half-life | 0.09 | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.43 |
| best-net half-life | 60 | 40 |
| style R² | 0.07 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.09 | **0.25** | 0.00 | -0.11 | 0.04 |
| unsmoothed (h0) | -0.06 | -0.10 | 0.00 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.08 | 0.01 | -0.01 | 0.01 | -0.10 | 0.00 | 0.23 | -0.03 | 0.01 | 0.02 | -0.07 | -0.05 | -0.06 | -0.06 | 0.07 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | -0.06 | -1.21% | 0.82% | 6.5% |
| 2 | -0.60 | -0.22 | -1.32% | 0.58% | 4.6% |
| 5 | -0.60 | -0.25 | -1.32% | 0.51% | 4.0% |
| 10 | -0.47 | -0.19 | -1.03% | 0.36% | 2.9% |
| 20 | -0.38 | -0.12 | -0.81% | 0.31% | 2.5% |
| 40 | -0.18 | 0.08 | -0.37% | 0.29% | 2.3% |
| 60 | -0.16 | 0.09 | -0.34% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.07 | -0.09 | -0.08 | -0.09 | -0.08 | -0.05 | -0.04 | -0.05 | -0.05 | -0.05 | -0.04 | -0.05 | -0.04 | -0.03 | -0.03 | -0.01 | -0.06 | -0.04 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | -0.03 | -0.29 | -0.16 | -0.60 | -0.03 | -0.29 |
| 2013 | -0.08 | -1.06 | -1.40 | -0.97 | -1.41 | -1.06 | -1.40 |
| 2014 | -0.02 | 0.28 | 0.00 | -0.18 | -0.89 | 0.28 | 0.00 |
| 2015 | 0.05 | 1.28 | 0.96 | -0.42 | -1.17 | 1.28 | 0.96 |
| 2016 | -0.18 | -1.20 | -1.43 | -1.22 | -1.61 | -1.20 | -1.43 |
| 2017 | 0.27 | 0.63 | 0.33 | 0.62 | -0.29 | 0.63 | 0.33 |
| 2018 | 0.15 | -0.05 | -0.34 | 0.26 | -0.09 | -0.05 | -0.34 |
| 2019 | 0.02 | 0.24 | -0.02 | 0.97 | 0.60 | 0.24 | -0.02 |
| 2020 | -0.13 | 0.64 | 0.43 | 0.66 | 0.13 | 0.64 | 0.43 |
| 2021 | -0.26 | -0.35 | -0.58 | -0.56 | -0.82 | -0.35 | -0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.09

- Top 1% of name-days: 280% of the gross P&L (11% of the absolute contributions); top 10 names: -127%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.08% against 0.19%).
- Against the market: long side 0.70% a year (Sharpe 0.14), short side -0.51% (Sharpe -0.10; positive = its names lagged the market); long share 360%. Raw: long 8.57%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 151% | 0.29% | 0.20 | 0.39 |
| mid | -146% | -0.27% | -0.15 | 0.33 |
| high | 95% | 0.18% | 0.11 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZION@2004-01-02 | ZION | -0.164% | -87.1% | 2517 |
| GBCI@2004-01-02 | GBCI | 0.126% | 66.6% | 2517 |
| INDB@2004-01-02 | INDB | 0.112% | 59.5% | 2517 |
| CMA@2004-01-02 | CMA | -0.112% | -59.5% | 2517 |
| MOH@2004-01-02 | MOH | 0.109% | 57.8% | 2517 |
| MWD@2004-01-02 | MS | 0.109% | 57.6% | 2517 |
| FITB@2004-01-02 | FITB | -0.108% | -57.4% | 2517 |
| ANAT@2004-01-02 | ANAT | -0.108% | -57.2% | 2307 |
| BOKF@2004-01-02 | BOKF | -0.102% | -53.9% | 2517 |
| BPOP@2004-01-02 | BPOP | -0.101% | -53.4% | 2412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00719 | 92.6% | 0.6660% | 35.3% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01347 | 47.9% | 0.6456% | 34.3% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01090 | 47.8% | 0.5214% | 27.7% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.00790 | 44.0% | -0.3479% | -18.5% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00464 | 65.8% | 0.3051% | 16.2% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00586 | 50.4% | 0.2956% | 15.7% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | -0.00828 | -34.7% | 0.2870% | 15.2% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | -0.00695 | 37.3% | -0.2591% | -13.7% |  |
| 2013-08-23 | DLLR@2005-01-28 | DLLR | -0.00886 | -28.9% | 0.2558% | 13.6% |  |
| 2020-03-16 | STC@2004-01-02 | STC | -0.01187 | -21.4% | 0.2542% | 13.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: -457% of the gross P&L (11% of the absolute contributions); top 10 names: 386%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.25% against -0.14%).
- Against the market: long side 0.54% a year (Sharpe 0.11), short side -0.69% (Sharpe -0.14; positive = its names lagged the market); long share -364%. Raw: long 8.42%, short -8.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 146% | -0.20% | -0.13 | 0.39 |
| mid | 442% | -0.60% | -0.39 | 0.33 |
| high | -488% | 0.66% | 0.42 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WTFC@2004-01-02 | WTFC | -0.188% | 138.8% | 2517 |
| FITB@2004-01-02 | FITB | -0.148% | 109.2% | 2517 |
| GLRE@2007-05-24 | GLRE | 0.139% | -102.4% | 2181 |
| GWB@2014-10-15 | GWB | 0.133% | -97.9% | 1110 |
| BOKF@2004-01-02 | BOKF | -0.122% | 89.8% | 2517 |
| CIT@2009-12-10 | CIT | -0.115% | 85.0% | 2328 |
| FBP@2004-01-02 | FBP | -0.114% | 83.9% | 1218 |
| BPOP@2004-01-02 | BPOP | -0.112% | 82.7% | 2412 |
| AVZ@2004-01-02 | IVZ | 0.107% | -78.9% | 2517 |
| CFR@2004-01-02 | CFR | -0.103% | 75.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00687 | 92.6% | 0.6366% | -47.0% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01175 | 47.9% | 0.5635% | -41.6% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01035 | 47.8% | 0.4950% | -36.6% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00625 | 50.4% | 0.3150% | -23.3% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | 0.00793 | 37.3% | 0.2959% | -21.9% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.00657 | 44.0% | -0.2892% | 21.4% |  |
| 2020-03-18 | ECPG@2004-01-02 | ECPG | -0.00744 | -38.7% | 0.2880% | -21.3% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00526 | -54.7% | -0.2880% | 21.3% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | -0.00643 | -42.9% | 0.2757% | -20.4% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | -0.00732 | -34.7% | 0.2538% | -18.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.14 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **73,313**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
