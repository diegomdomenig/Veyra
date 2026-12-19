# r2_ma56_slope_x_bank_slope_beta__2s10

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): the 2s10s slope (DGS10 - DGS2) in place of the 3-month slope, for the exposure (joint with LVL) and the state.

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.02** |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.15 / -0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.01 / -0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1366% / 11% / 29% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.40 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / -0.63% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | -0.39 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.24 | -0.46 |
| residual Sharpe after momentum and reversal | 0.15 | -0.40 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | -0.41 |
| rank IC x 100 | 0.02 | 0.01 |
| IC t-stat | 0.40 | 0.17 |
| P&L t-stat, gross, unsmoothed | -0.76 | -1.50 |
| Sharpe, gross, best-net half-life | 0.02 | -0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.57 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.02 | **0.15** | -0.03 | -0.07 | 0.02 |
| unsmoothed (h0) | -0.24 | -0.24 | -0.03 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.06 | -0.09 | 0.02 | -0.01 | -0.07 | -0.05 | 0.18 | -0.05 | 0.02 | 0.02 | -0.00 | -0.01 | -0.01 | -0.11 | 0.06 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | -0.24 | -1.59% | 0.86% | 6.8% |
| 2 | -0.61 | -0.17 | -1.27% | 0.66% | 5.2% |
| 5 | -0.60 | -0.23 | -1.23% | 0.52% | 4.1% |
| 10 | -0.63 | -0.30 | -1.29% | 0.42% | 3.3% |
| 20 | -0.70 | -0.40 | -1.45% | 0.37% | 3.0% |
| 40 | -0.39 | -0.07 | -0.72% | 0.33% | 2.7% |
| 60 | -0.27 | 0.02 | -0.50% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.00 | 0.03 | 0.02 | 0.00 | 0.03 | -0.00 | -0.01 | -0.01 | -0.01 | -0.01 | 0.00 | -0.00 | -0.01 | -0.02 | -0.02 | -0.02 | 0.00 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | -0.28 | -0.55 | -0.98 | -1.58 | -0.28 | -0.55 |
| 2013 | 0.04 | -0.87 | -1.26 | -0.70 | -1.53 | -0.87 | -1.26 |
| 2014 | -0.06 | 0.65 | 0.30 | 0.39 | -0.12 | 0.65 | 0.30 |
| 2015 | -0.11 | -0.25 | -0.58 | -0.92 | -1.80 | -0.25 | -0.58 |
| 2016 | 0.35 | 0.86 | 0.59 | 1.46 | 1.06 | 0.86 | 0.59 |
| 2017 | 0.10 | 0.65 | 0.22 | 1.16 | 0.22 | 0.65 | 0.22 |
| 2018 | 0.04 | 0.06 | -0.23 | -0.07 | -0.47 | 0.06 | -0.23 |
| 2019 | 0.07 | 0.37 | 0.06 | 1.19 | 0.35 | 0.37 | 0.06 |
| 2020 | -0.25 | 0.01 | -0.20 | -1.45 | -1.75 | 0.01 | -0.20 |
| 2021 | 0.02 | -0.68 | -1.01 | -0.55 | -1.17 | -0.68 | -1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.02

- Top 1% of name-days: 1366% of the gross P&L (11% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.02% against 0.04%).
- Against the market: long side 0.69% a year (Sharpe 0.13), short side -0.63% (Sharpe -0.13; positive = its names lagged the market); long share 1346%. Raw: long 8.55%, short -8.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -895% | -0.39% | -0.26 | 0.39 |
| mid | 511% | 0.22% | 0.17 | 0.34 |
| high | 484% | 0.21% | 0.18 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TCB@2004-01-02 |  | 0.177% | 403.7% | 2390 |
| WBS@2004-01-02 | WBS | -0.161% | -366.1% | 2517 |
| COWN@2006-07-13 | COWN | -0.154% | -350.3% | 442 |
| EWBC@2004-01-02 | EWBC | 0.149% | 338.7% | 2517 |
| CMA@2004-01-02 | CMA | -0.138% | -313.8% | 2517 |
| AIG@2004-01-02 | AIG | 0.136% | 310.0% | 2517 |
| MORN@2005-05-03 | MORN | -0.133% | -303.8% | 2517 |
| UCBI@2004-01-02 | UCBI | 0.133% | 303.8% | 1510 |
| FFBC@2004-01-02 | FFBC | 0.130% | 296.3% | 2517 |
| ZION@2004-01-02 | ZION | -0.127% | -289.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00650 | 92.6% | 0.6019% | 137.3% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.00847 | 47.9% | 0.4059% | 92.6% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00645 | 50.4% | 0.3252% | 74.2% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | -0.00704 | -42.9% | 0.3021% | 68.9% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | -0.00456 | 65.8% | -0.3001% | -68.4% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | -0.00728 | 38.8% | -0.2824% | -64.4% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.00781 | -34.7% | -0.2707% | -61.7% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00466 | 57.0% | 0.2657% | 60.6% |  |
| 2020-04-23 | AVZ@2004-01-02 | IVZ | 0.01257 | -21.1% | -0.2656% | -60.6% |  |
| 2020-03-24 | LNC@2004-01-02 | LNC | -0.00822 | 31.7% | -0.2606% | -59.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.24

- Top 1% of name-days: 53% of the gross P&L (11% of the absolute contributions); top 10 names: 113%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -0.52% against -0.48%).
- Against the market: long side 0.39% a year (Sharpe 0.08), short side -0.85% (Sharpe -0.17; positive = its names lagged the market); long share -84%. Raw: long 8.25%, short -8.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 141% | -0.68% | -0.45 | 0.39 |
| mid | 1% | -0.00% | -0.00 | 0.33 |
| high | -42% | 0.20% | 0.16 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WAL@2005-06-30 | WAL | -0.119% | 24.6% | 2517 |
| INDB@2004-01-02 | INDB | 0.109% | -22.5% | 2517 |
| TCB@2004-01-02 |  | 0.100% | -20.7% | 2390 |
| COWN@2006-07-13 | COWN | -0.098% | 20.3% | 442 |
| PFS@2004-01-02 | PFS | -0.095% | 19.7% | 2517 |
| ARC@2004-02-12 | HTH | -0.092% | 19.1% | 2517 |
| OMAM@2014-10-09 | BSIG | -0.091% | 18.8% | 627 |
| FII@2004-01-02 | FHI | -0.088% | 18.3% | 2517 |
| ALLY@2014-04-10 | ALLY | -0.087% | 18.0% | 1236 |
| FBC@2004-01-02 | FBC | -0.086% | 17.8% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00546 | 92.6% | 0.5052% | -10.5% |  |
| 2020-03-18 | IBOC@2004-01-02 | IBOC | -0.01031 | -32.8% | 0.3384% | -7.0% |  |
| 2016-11-08 | LEAF@2013-10-16 | OMF | -0.00868 | -38.7% | 0.3358% | -7.0% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00528 | 57.0% | 0.3007% | -6.2% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | -0.00452 | 65.8% | -0.2972% | 6.2% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | 0.00776 | 37.3% | 0.2894% | -6.0% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00562 | 50.4% | 0.2833% | -5.9% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.00778 | -34.7% | -0.2697% | 5.6% |  |
| 2020-03-09 | BOKF@2004-01-02 | BOKF | -0.00980 | -25.5% | 0.2502% | -5.2% |  |
| 2020-03-19 | MTG@2004-01-02 | MTG | 0.00985 | 25.2% | 0.2483% | -5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.05 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **73,579**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
