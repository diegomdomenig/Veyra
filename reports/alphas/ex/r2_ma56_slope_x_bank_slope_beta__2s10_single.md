# r2_ma56_slope_x_bank_slope_beta__2s10_single

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): the 2s10s slope with the single-factor exposure B(SLP2) and the 2s10s state.

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.17** |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.30 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.17 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 134% / 11% / -9% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.81 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / -0.56% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | -0.09 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.26 | -0.50 |
| residual Sharpe after momentum and reversal | 0.30 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | -0.10 |
| rank IC x 100 | -0.04 | -0.09 |
| IC t-stat | -0.81 | -1.30 |
| P&L t-stat, gross, unsmoothed | -0.86 | -1.53 |
| Sharpe, gross, best-net half-life | 0.17 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.26 |
| best-net half-life | 60 | 40 |
| style R² | 0.07 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.17 | **0.30** | -0.02 | -0.10 | 0.02 |
| unsmoothed (h0) | -0.26 | -0.28 | -0.04 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | 0.02 | -0.08 | 0.08 | -0.12 | -0.04 | 0.17 | -0.05 | -0.01 | 0.03 | -0.07 | -0.03 | -0.10 | -0.08 | 0.07 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | -0.26 | -1.72% | 0.83% | 6.6% |
| 2 | -0.52 | -0.16 | -1.27% | 0.63% | 5.0% |
| 5 | -0.43 | -0.12 | -1.05% | 0.51% | 4.0% |
| 10 | -0.45 | -0.18 | -1.10% | 0.41% | 3.3% |
| 20 | -0.35 | -0.09 | -0.84% | 0.38% | 3.0% |
| 40 | -0.21 | 0.05 | -0.49% | 0.35% | 2.8% |
| 60 | -0.07 | 0.17 | -0.17% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.03 | -0.01 | -0.00 | -0.01 | -0.01 | -0.01 | 0.02 | 0.01 | -0.02 | -0.02 | -0.02 | -0.01 | -0.00 | -0.00 | -0.01 | -0.02 | 0.02 | 0.00 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | -0.51 | -0.75 | -0.68 | -1.21 | -0.51 | -0.75 |
| 2013 | -0.04 | 0.27 | -0.08 | 0.17 | -0.55 | 0.27 | -0.08 |
| 2014 | -0.00 | 1.20 | 0.90 | -0.28 | -0.64 | 1.20 | 0.90 |
| 2015 | 0.06 | -0.77 | -0.98 | -0.23 | -0.81 | -0.77 | -0.98 |
| 2016 | -0.14 | -0.82 | -1.03 | -0.62 | -0.95 | -0.82 | -1.03 |
| 2017 | -0.04 | -1.37 | -1.76 | -0.41 | -1.13 | -1.37 | -1.76 |
| 2018 | 0.16 | 1.32 | 1.07 | 1.13 | 0.78 | 1.32 | 1.07 |
| 2019 | -0.07 | -0.23 | -0.43 | 0.13 | -0.36 | -0.23 | -0.43 |
| 2020 | -0.31 | 1.20 | 1.02 | -1.12 | -1.42 | 1.20 | 1.02 |
| 2021 | -0.04 | 0.56 | 0.30 | 0.15 | -0.28 | 0.56 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.17

- Top 1% of name-days: 134% of the gross P&L (11% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.40% against 0.39%).
- Against the market: long side 0.94% a year (Sharpe 0.19), short side -0.56% (Sharpe -0.12; positive = its names lagged the market); long share 250%. Raw: long 8.82%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -34% | -0.13% | -0.09 | 0.37 |
| mid | 44% | 0.17% | 0.12 | 0.33 |
| high | 89% | 0.35% | 0.24 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COWN@2006-07-13 | COWN | -0.177% | -45.8% | 442 |
| EWBC@2004-01-02 | EWBC | 0.147% | 38.1% | 2517 |
| SIVB@2004-01-02 | SIVB | 0.131% | 33.8% | 2517 |
| BKU@2011-01-28 | BKU | -0.129% | -33.5% | 1950 |
| FFBC@2004-01-02 | FFBC | 0.126% | 32.7% | 2517 |
| FITB@2004-01-02 | FITB | -0.122% | -31.7% | 2517 |
| MORN@2005-05-03 | MORN | -0.121% | -31.2% | 2517 |
| FII@2004-01-02 | FHI | -0.112% | -29.1% | 2517 |
| HBAN@2004-01-02 | HBAN | 0.111% | 28.8% | 2517 |
| INDB@2004-01-02 | INDB | 0.110% | 28.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-24 | SFG@2004-01-02 | SFG | -0.01297 | 47.9% | -0.6216% | -16.1% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | 0.00746 | -62.8% | -0.4689% | -12.1% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00801 | 57.0% | 0.4563% | 11.8% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00714 | 50.4% | 0.3602% | 9.3% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.00752 | 47.8% | 0.3594% | 9.3% |  |
| 2021-01-29 | EHTH@2006-10-13 | EHTH | -0.00913 | -38.8% | 0.3544% | 9.2% |  |
| 2020-04-09 | CPF@2004-01-02 | CPF | -0.02354 | 14.3% | -0.3372% | -8.7% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00574 | -54.7% | -0.3140% | -8.1% |  |
| 2021-12-07 | TRUP@2014-07-18 | TRUP | 0.00769 | 39.0% | 0.3002% | 7.8% |  |
| 2020-03-24 | LNC@2004-01-02 | LNC | -0.00837 | 31.7% | -0.2655% | -6.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.26

- Top 1% of name-days: 49% of the gross P&L (11% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -0.70% against -0.64%).
- Against the market: long side 0.39% a year (Sharpe 0.08), short side -1.03% (Sharpe -0.22; positive = its names lagged the market); long share -60%. Raw: long 8.26%, short -8.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | -0.25% | -0.18 | 0.37 |
| mid | 3% | -0.02% | -0.01 | 0.33 |
| high | 57% | -0.36% | -0.23 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROW@2004-01-02 | TROW | 0.140% | -22.0% | 2517 |
| CBSH@2004-01-02 | CBSH | 0.133% | -20.9% | 2517 |
| SIVB@2004-01-02 | SIVB | 0.130% | -20.4% | 2517 |
| ARC@2004-02-12 | HTH | -0.124% | 19.4% | 2517 |
| FII@2004-01-02 | FHI | -0.111% | 17.5% | 2517 |
| FITB@2004-01-02 | FITB | -0.107% | 16.8% | 2517 |
| COWN@2006-07-13 | COWN | -0.105% | 16.5% | 442 |
| ITG@2004-01-02 |  | -0.099% | 15.6% | 1822 |
| MTG@2004-01-02 | MTG | -0.097% | 15.2% | 2184 |
| FBC@2004-01-02 | FBC | -0.096% | 15.1% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01097 | 47.9% | 0.5256% | -8.3% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00753 | 57.0% | 0.4291% | -6.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00422 | 92.6% | 0.3911% | -6.2% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | 0.00601 | -62.8% | -0.3775% | 5.9% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.00759 | 47.8% | 0.3629% | -5.7% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00698 | 50.4% | 0.3519% | -5.5% |  |
| 2021-01-29 | EHTH@2006-10-13 | EHTH | -0.00774 | -38.8% | 0.3003% | -4.7% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | 0.00765 | 37.3% | 0.2855% | -4.5% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00509 | -54.7% | -0.2787% | 4.4% |  |
| 2020-07-24 | EHTH@2006-10-13 | EHTH | -0.00877 | -30.6% | 0.2681% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.04 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **74,783**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
