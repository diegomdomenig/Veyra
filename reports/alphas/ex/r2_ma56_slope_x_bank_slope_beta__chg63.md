# r2_ma56_slope_x_bank_slope_beta__chg63

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): the 63-session change of the slope only.

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.23 / 0.00 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.20 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4% / 11% / -113% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 1.08 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.27 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -1.45 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 6.8% |
| cost-model cost a year | 3.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / -0.47% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.13 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.09 | -0.13 |
| residual Sharpe after momentum and reversal | 0.23 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.11 |
| rank IC x 100 | 0.05 | 0.03 |
| IC t-stat | 1.08 | 0.49 |
| P&L t-stat, gross, unsmoothed | 0.27 | -0.42 |
| Sharpe, gross, best-net half-life | 0.21 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.22 |
| best-net half-life | 10 | 10 |
| style R² | 0.05 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.21 | **0.23** | 0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.09 | 0.00 | 0.02 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.09 | 0.03 | -0.09 | 0.03 | -0.12 | 0.00 | 0.03 | -0.01 | -0.00 | 0.01 | -0.08 | 0.01 | -0.12 | -0.02 | 0.05 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.89 | 0.09 | -1.99% | 1.94% | 15.4% |
| 2 | -0.75 | -0.02 | -1.67% | 1.38% | 10.9% |
| 5 | -0.48 | 0.07 | -1.05% | 0.95% | 7.6% |
| 10 | -0.32 | 0.21 | -0.66% | 0.86% | 6.8% |
| 20 | -0.38 | 0.04 | -0.78% | 0.61% | 4.9% |
| 40 | -0.59 | -0.25 | -1.26% | 0.47% | 3.8% |
| 60 | -0.57 | -0.27 | -1.21% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.02 | 0.02 | -0.00 | -0.04 | -0.02 | -0.05 | -0.02 | -0.03 | -0.02 | -0.02 | -0.00 | -0.00 | 0.01 | 0.02 | 0.01 | 0.02 | 0.02 | -0.00 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 1.25 | 0.02 | 1.13 | -1.16 | 1.25 | 0.02 |
| 2013 | 0.07 | 0.60 | -0.17 | 0.56 | -0.52 | 0.60 | -0.17 |
| 2014 | 0.08 | 0.83 | 0.42 | 0.69 | -0.54 | 0.83 | 0.42 |
| 2015 | 0.25 | -0.51 | -0.95 | 0.92 | 0.10 | -0.51 | -0.95 |
| 2016 | -0.01 | -0.18 | -0.65 | 0.02 | -0.84 | -0.18 | -0.65 |
| 2017 | 0.04 | 0.17 | -0.68 | 0.92 | -0.68 | 0.17 | -0.68 |
| 2018 | 0.14 | -0.04 | -0.59 | 0.23 | -1.16 | -0.04 | -0.59 |
| 2019 | -0.05 | -0.55 | -0.93 | -0.33 | -1.21 | -0.55 | -0.93 |
| 2020 | -0.25 | 0.25 | -0.23 | -1.48 | -2.29 | 0.25 | -0.23 |
| 2021 | 0.08 | 0.82 | 0.47 | 0.33 | -0.06 | 0.82 | 0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.21

- Top 1% of name-days: -4% of the gross P&L (11% of the absolute contributions); top 10 names: -113%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.40% against 0.44%).
- Against the market: long side 0.89% a year (Sharpe 0.19), short side -0.47% (Sharpe -0.10; positive = its names lagged the market); long share 211%. Raw: long 8.77%, short -8.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.14% | 0.09 | 0.40 |
| mid | -83% | -0.37% | -0.25 | 0.33 |
| high | 153% | 0.68% | 0.47 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WTFC@2004-01-02 | WTFC | -0.144% | -32.6% | 2517 |
| AVZ@2004-01-02 | IVZ | 0.142% | 32.1% | 2517 |
| CIT@2009-12-10 | CIT | -0.137% | -30.8% | 2328 |
| FCNCA@2004-01-02 | FCNCA | -0.127% | -28.7% | 2517 |
| COWN@2006-07-13 | COWN | -0.122% | -27.5% | 442 |
| COF@2004-01-02 | COF | -0.122% | -27.4% | 2517 |
| AMG@2004-01-02 | AMG | 0.113% | 25.4% | 2517 |
| SC@2014-01-23 | SC | -0.112% | -25.3% | 1278 |
| PRU@2004-01-02 | PRU | 0.112% | 25.2% | 2517 |
| FBP@2004-01-02 | FBP | -0.105% | -23.6% | 1218 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00706 | 92.6% | 0.6535% | 14.8% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01224 | 47.9% | 0.5869% | 13.3% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.01064 | 47.8% | -0.5085% | -11.5% |  |
| 2020-03-18 | ECPG@2004-01-02 | ECPG | 0.01140 | -38.7% | -0.4416% | -10.0% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00623 | 50.4% | 0.3141% | 7.1% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.00712 | 44.0% | -0.3137% | -7.1% |  |
| 2020-03-13 | AMTD@2004-01-02 | AMTD | 0.01509 | 19.2% | 0.2898% | 6.5% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | 0.00777 | 37.3% | 0.2898% | 6.5% |  |
| 2020-03-24 | ECPG@2004-01-02 | ECPG | 0.00761 | 37.5% | 0.2852% | 6.4% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00516 | -54.7% | -0.2823% | -6.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: -208% of the gross P&L (11% of the absolute contributions); top 10 names: 109%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.15% against 0.19%).
- Against the market: long side 0.79% a year (Sharpe 0.17), short side -0.63% (Sharpe -0.13; positive = its names lagged the market); long share 470%. Raw: long 8.23%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 0.15% | 0.10 | 0.39 |
| mid | -50% | -0.10% | -0.06 | 0.33 |
| high | 74% | 0.14% | 0.09 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVZ@2004-01-02 | IVZ | 0.153% | 79.5% | 2488 |
| BPOP@2004-01-02 | BPOP | -0.129% | -67.0% | 2383 |
| COWN@2006-07-13 | COWN | -0.112% | -58.6% | 434 |
| CNS@2004-08-13 | CNS | 0.106% | 55.3% | 2488 |
| FII@2004-01-02 | FHI | -0.103% | -53.7% | 2488 |
| TCB@2004-01-02 |  | 0.101% | 52.7% | 2363 |
| MOH@2004-01-02 | MOH | 0.100% | 52.2% | 2488 |
| AIG@2004-01-02 | AIG | -0.098% | -51.2% | 2488 |
| BEN@2004-01-02 | BEN | 0.097% | 50.7% | 2488 |
| PRSP@2004-01-02 | PB | 0.094% | 49.0% | 2488 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00687 | 92.6% | 0.6366% | 33.2% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01175 | 47.9% | 0.5635% | 29.4% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.01035 | 47.8% | -0.4950% | -25.8% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00625 | 50.4% | 0.3150% | 16.4% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | 0.00793 | 37.3% | 0.2959% | 15.4% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.00657 | 44.0% | -0.2892% | -15.1% |  |
| 2020-03-18 | ECPG@2004-01-02 | ECPG | 0.00744 | -38.7% | -0.2880% | -15.0% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00526 | -54.7% | -0.2880% | -15.0% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00643 | -42.9% | -0.2757% | -14.4% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | -0.00732 | -34.7% | 0.2538% | 13.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.01 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **73,229**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
