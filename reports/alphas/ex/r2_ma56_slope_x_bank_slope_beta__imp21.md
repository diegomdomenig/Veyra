# r2_ma56_slope_x_bank_slope_beta__imp21

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): under-reaction form over 21 sessions.

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.14 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.00 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1905% / 11% / -3386% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.55 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.64 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / -0.70% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | 0.10 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.20 | -0.15 |
| residual Sharpe after momentum and reversal | 0.14 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.00 | 0.08 |
| rank IC x 100 | 0.03 | -0.00 |
| IC t-stat | 0.55 | -0.00 |
| P&L t-stat, gross, unsmoothed | -0.64 | -0.50 |
| Sharpe, gross, best-net half-life | 0.01 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.18 |
| best-net half-life | 40 | 40 |
| style R² | 0.05 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.01 | **0.14** | -0.04 | -0.07 | 0.02 |
| unsmoothed (h0) | -0.20 | -0.30 | -0.03 | 0.09 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.00 | -0.02 | 0.03 | -0.05 | -0.05 | -0.07 | 0.18 | -0.04 | 0.01 | 0.04 | -0.01 | 0.02 | 0.01 | -0.07 | 0.05 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.66 | -0.20 | -3.74% | 3.06% | 24.3% |
| 2 | -1.50 | -0.48 | -3.40% | 2.08% | 16.5% |
| 5 | -1.25 | -0.46 | -2.84% | 1.55% | 12.3% |
| 10 | -0.85 | -0.19 | -1.85% | 1.19% | 9.4% |
| 20 | -0.57 | -0.03 | -1.21% | 0.90% | 7.2% |
| 40 | -0.38 | 0.01 | -0.87% | 0.64% | 5.1% |
| 60 | -0.47 | -0.12 | -1.10% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.02 | -0.01 | -0.00 | -0.06 | -0.07 | -0.05 | -0.07 | -0.05 | -0.08 | -0.05 | 0.01 | -0.00 | -0.01 | -0.03 | 0.01 | -0.03 | -0.03 | -0.07 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.15 | -0.27 | 2.01 | 0.09 | 0.15 | -0.27 |
| 2013 | -0.03 | -0.45 | -1.13 | -0.99 | -2.82 | -0.45 | -1.13 |
| 2014 | 0.06 | -0.03 | -0.56 | 0.25 | -1.83 | -0.03 | -0.56 |
| 2015 | -0.10 | -0.95 | -1.43 | -1.27 | -2.46 | -0.95 | -1.43 |
| 2016 | 0.02 | -0.24 | -0.62 | -0.28 | -2.14 | -0.24 | -0.62 |
| 2017 | 0.18 | 0.67 | 0.14 | 0.51 | -1.77 | 0.67 | 0.14 |
| 2018 | 0.24 | -0.18 | -0.78 | 1.66 | -0.30 | -0.18 | -0.78 |
| 2019 | -0.03 | -1.00 | -1.32 | -1.53 | -3.06 | -1.00 | -1.32 |
| 2020 | -0.40 | 0.83 | 0.57 | -1.32 | -2.16 | 0.83 | 0.57 |
| 2021 | 0.19 | 0.47 | 0.12 | 1.05 | -0.32 | 0.47 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.01

- Top 1% of name-days: 1905% of the gross P&L (11% of the absolute contributions); top 10 names: -3386%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.01% against 0.03%).
- Against the market: long side 0.73% a year (Sharpe 0.15), short side -0.70% (Sharpe -0.15; positive = its names lagged the market); long share 2762%. Raw: long 8.60%, short -8.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 719% | 0.19% | 0.13 | 0.40 |
| mid | -2088% | -0.54% | -0.36 | 0.33 |
| high | 1469% | 0.38% | 0.25 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMTD@2004-01-02 |  | -0.137% | -526.3% | 2224 |
| CIT@2009-12-10 | CIT | -0.122% | -469.3% | 2328 |
| ET@2004-01-02 |  | -0.118% | -451.8% | 2140 |
| WTFC@2004-01-02 | WTFC | -0.114% | -437.9% | 2517 |
| AEL@2004-01-02 | AEL | -0.110% | -421.1% | 2517 |
| STC@2004-01-02 | STC | 0.105% | 404.4% | 2517 |
| FCNCA@2004-01-02 | FCNCA | -0.100% | -384.9% | 2517 |
| INSP@2004-01-02 | BCOR | -0.098% | -375.5% | 1048 |
| FII@2004-01-02 | FHI | -0.095% | -366.1% | 2517 |
| PFS@2004-01-02 | PFS | -0.093% | -357.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-29 | LC@2014-12-11 | LC | -0.02066 | 47.8% | -0.9877% | -379.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00703 | 92.6% | 0.6507% | 250.0% |  |
| 2020-03-24 | AXP@2004-01-02 | AXP | -0.02426 | 21.9% | -0.5308% | -204.0% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01107 | 47.9% | 0.5307% | 203.9% |  |
| 2020-03-24 | ECPG@2004-01-02 | ECPG | 0.01183 | 37.5% | 0.4434% | 170.4% |  |
| 2020-03-13 | AMTD@2004-01-02 | AMTD | 0.01797 | 19.2% | 0.3453% | 132.7% |  |
| 2016-10-05 | UEPS@2005-08-03 | UEPS | 0.01558 | 22.1% | 0.3440% | 132.2% |  |
| 2020-03-24 | CNS@2004-08-13 | CNS | -0.01701 | 19.7% | -0.3345% | -128.5% |  |
| 2020-04-02 | BANF@2004-01-05 | BANF | -0.03469 | 9.6% | -0.3315% | -127.4% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.00734 | 44.0% | -0.3233% | -124.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: -2% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.34% against -0.44%).
- Against the market: long side 0.37% a year (Sharpe 0.08), short side -0.81% (Sharpe -0.17; positive = its names lagged the market); long share -82%. Raw: long 8.25%, short -8.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | -0.09% | -0.06 | 0.40 |
| mid | -47% | 0.21% | 0.13 | 0.33 |
| high | 127% | -0.56% | -0.36 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HBHC@2004-01-02 | HWC | -0.112% | 25.6% | 2517 |
| MOH@2004-01-02 | MOH | 0.104% | -23.7% | 2517 |
| LNC@2004-01-02 | LNC | -0.098% | 22.4% | 2517 |
| AVZ@2004-01-02 | IVZ | 0.089% | -20.3% | 2517 |
| SFG@2004-01-02 |  | -0.086% | 19.6% | 1053 |
| RDFN@2017-07-28 | RDFN | -0.083% | 19.1% | 396 |
| VLY@2004-01-02 | VLY | 0.078% | -17.8% | 2517 |
| PRSP@2004-01-02 | PB | 0.077% | -17.7% | 2517 |
| LC@2014-12-11 | LC | 0.077% | -17.6% | 232 |
| UTR@2004-01-02 | KMPR | -0.074% | 16.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00689 | 92.6% | -0.6381% | 14.6% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | -0.01177 | 47.9% | -0.5644% | 12.9% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.01034 | 47.8% | -0.4943% | 11.3% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00673 | -54.7% | -0.3681% | 8.4% |  |
| 2013-10-08 | TWGP@2004-10-21 | TWGP | 0.00766 | -40.8% | -0.3120% | 7.1% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00614 | 50.4% | 0.3096% | -7.1% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | 0.00796 | 37.3% | 0.2970% | -6.8% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.00655 | 44.0% | -0.2884% | 6.6% |  |
| 2015-01-13 | OCN@2004-01-02 | OCN | 0.00782 | -36.2% | -0.2831% | 6.5% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00640 | -42.9% | -0.2743% | 6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.02 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **74,377**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
