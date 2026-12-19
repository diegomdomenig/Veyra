# r2_ma56_slope_x_bank_slope_beta__single_ctrl

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): control: the single-factor B(SLP3) alone within SIC2 60-67, always long.

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.15 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.11 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 11% / -44% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.78 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.35 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / -0.57% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.01 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.11 | -0.14 |
| residual Sharpe after momentum and reversal | 0.15 | -0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.00 |
| rank IC x 100 | -0.04 | -0.03 |
| IC t-stat | -0.78 | -0.31 |
| P&L t-stat, gross, unsmoothed | 0.35 | -0.40 |
| Sharpe, gross, best-net half-life | 0.14 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.09 |
| best-net half-life | 20 | 60 |
| style R² | 0.16 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.14 | **0.15** | -0.14 | 0.08 | 0.07 |
| unsmoothed (h0) | 0.11 | 0.14 | -0.15 | 0.07 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.25 | -0.11 | 0.04 | -0.05 | 0.12 | -0.21 | -0.11 | -0.14 | -0.02 | 0.11 | 0.22 | 0.16 | 0.16 | -0.13 | 0.16 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.11 | -0.36% | 0.39% | 3.1% |
| 2 | -0.11 | 0.12 | -0.27% | 0.31% | 2.5% |
| 5 | -0.09 | 0.12 | -0.22% | 0.28% | 2.3% |
| 10 | -0.07 | 0.14 | -0.17% | 0.26% | 2.1% |
| 20 | -0.05 | 0.14 | -0.14% | 0.25% | 2.0% |
| 40 | -0.06 | 0.14 | -0.15% | 0.24% | 1.9% |
| 60 | -0.07 | 0.13 | -0.17% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.04 | -0.04 | -0.03 | -0.04 | -0.04 | -0.06 | -0.05 | -0.05 | -0.05 | -0.04 | -0.03 | -0.05 | -0.04 | -0.04 | -0.03 | -0.03 | -0.04 | -0.04 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.58 | 0.31 | 0.73 | 0.35 | 0.58 | 0.31 |
| 2013 | 0.28 | 1.61 | 1.36 | 1.35 | 1.04 | 1.61 | 1.36 |
| 2014 | -0.03 | 0.43 | 0.20 | 0.48 | 0.19 | 0.43 | 0.20 |
| 2015 | -0.18 | 0.29 | 0.12 | 0.23 | 0.01 | 0.29 | 0.12 |
| 2016 | 0.16 | 1.04 | 0.85 | 0.97 | 0.72 | 1.04 | 0.85 |
| 2017 | -0.07 | 0.94 | 0.69 | 1.04 | 0.70 | 0.94 | 0.69 |
| 2018 | -0.24 | -1.22 | -1.46 | -1.03 | -1.35 | -1.22 | -1.46 |
| 2019 | 0.03 | 0.18 | -0.01 | -0.02 | -0.26 | 0.18 | -0.01 |
| 2020 | -0.12 | -1.02 | -1.18 | -1.18 | -1.37 | -1.02 | -1.18 |
| 2021 | -0.31 | -0.06 | -0.28 | -0.02 | -0.25 | -0.06 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.14

- Top 1% of name-days: 21% of the gross P&L (11% of the absolute contributions); top 10 names: -44%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.27% against 0.36%).
- Against the market: long side 0.93% a year (Sharpe 0.18), short side -0.57% (Sharpe -0.13; positive = its names lagged the market); long share 253%. Raw: long 8.80%, short -8.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -61% | -0.22% | -0.14 | 0.37 |
| mid | 199% | 0.72% | 0.50 | 0.33 |
| high | -38% | -0.14% | -0.07 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SFG@2004-01-02 |  | 0.164% | 45.3% | 1068 |
| FNF@2006-10-25 | FNF | -0.160% | -44.0% | 2517 |
| LNC@2004-01-02 | LNC | 0.157% | 43.4% | 2517 |
| SIVB@2004-01-02 | SIVB | 0.144% | 39.6% | 2517 |
| GDOT@2010-07-22 | GDOT | 0.139% | 38.5% | 2160 |
| FAF@2010-06-02 | FAF | -0.137% | -37.7% | 2202 |
| CNS@2004-08-13 | CNS | -0.123% | -33.9% | 2517 |
| BLK@2004-01-02 | BLK | -0.119% | -32.7% | 2517 |
| COWN@2006-07-13 | COWN | -0.116% | -31.9% | 442 |
| MORN@2005-05-03 | MORN | -0.110% | -30.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01478 | 47.9% | 0.7087% | 19.6% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00707 | -62.8% | 0.4442% | 12.3% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.00867 | 47.8% | 0.4146% | 11.5% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.00705 | 57.0% | -0.4019% | -11.1% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | -0.00646 | -54.7% | 0.3533% | 9.8% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00683 | 50.4% | 0.3443% | 9.5% |  |
| 2016-11-08 | LEAF@2013-10-16 | OMF | -0.00646 | -38.7% | 0.2498% | 6.9% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.00705 | -34.7% | -0.2445% | -6.8% |  |
| 2020-01-24 | EHTH@2006-10-13 | EHTH | -0.00884 | 26.9% | -0.2379% | -6.6% |  |
| 2012-08-01 | NITE@2004-01-02 | KCG | -0.00720 | -32.8% | 0.2362% | 6.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: 22% of the gross P&L (11% of the absolute contributions); top 10 names: 121%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.19% against 0.28%).
- Against the market: long side 0.81% a year (Sharpe 0.16), short side -0.52% (Sharpe -0.12; positive = its names lagged the market); long share 280%. Raw: long 8.68%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -85% | -0.24% | -0.16 | 0.37 |
| mid | 253% | 0.71% | 0.50 | 0.33 |
| high | -67% | -0.19% | -0.11 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LNC@2004-01-02 | LNC | 0.183% | 65.3% | 2517 |
| SFG@2004-01-02 |  | 0.160% | 57.1% | 1068 |
| SIVB@2004-01-02 | SIVB | 0.156% | 55.8% | 2517 |
| FNF@2006-10-25 | FNF | -0.153% | -54.8% | 2517 |
| GDOT@2010-07-22 | GDOT | 0.133% | 47.5% | 2160 |
| FAF@2010-06-02 | FAF | -0.130% | -46.5% | 2202 |
| MORN@2005-05-03 | MORN | -0.123% | -44.0% | 2517 |
| UNM@2004-01-02 | UNM | 0.120% | 42.8% | 2517 |
| STC@2004-01-02 | STC | -0.118% | -42.3% | 2517 |
| EWBC@2004-01-02 | EWBC | 0.112% | 40.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01471 | 47.9% | 0.7053% | 25.3% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.00880 | 47.8% | 0.4207% | 15.1% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00606 | -62.8% | 0.3808% | 13.6% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.00622 | 57.0% | -0.3544% | -12.7% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00674 | 50.4% | 0.3400% | 12.2% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | -0.00606 | -54.7% | 0.3318% | 11.9% |  |
| 2016-11-08 | LEAF@2013-10-16 | OMF | -0.00805 | -38.7% | 0.3116% | 11.2% |  |
| 2017-04-20 | OCN@2004-01-02 | OCN | -0.00543 | -53.9% | 0.2928% | 10.5% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.00756 | -34.7% | -0.2620% | -9.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00280 | 92.6% | -0.2589% | -9.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.05 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **74,181**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
