# r2_ma56_slope_x_bank_slope_beta__w504

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): exposure window 504 sessions (the standard one) in place of 700.

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.29** |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.36 / -0.41 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.33 / -0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 77% / 11% / 83% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.54 |
| IC t-stat (Newey-West, 10 lags) | -1.63 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.09 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -1.27% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / -0.91% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.29 | -0.75 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.35 | -0.80 |
| residual Sharpe after momentum and reversal | -0.36 | -0.90 |
| Sharpe, gross, returns clipped at ±30% | -0.33 | -0.77 |
| rank IC x 100 | -0.08 | -0.16 |
| IC t-stat | -1.63 | -2.70 |
| P&L t-stat, gross, unsmoothed | -1.09 | -2.47 |
| Sharpe, gross, best-net half-life | -0.32 | -0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 | -0.98 |
| best-net half-life | 40 | 20 |
| style R² | 0.06 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.29 | **-0.36** | 0.02 | 0.04 | 0.01 |
| unsmoothed (h0) | -0.35 | -0.41 | 0.02 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.02 | 0.04 | -0.13 | 0.09 | -0.07 | 0.00 | -0.13 | -0.04 | -0.01 | 0.02 | -0.04 | 0.01 | -0.02 | 0.01 | 0.06 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.92 | -0.35 | -2.03% | 1.01% | 8.0% |
| 2 | -0.75 | -0.29 | -1.64% | 0.75% | 5.9% |
| 5 | -0.85 | -0.45 | -1.85% | 0.62% | 4.9% |
| 10 | -0.77 | -0.41 | -1.68% | 0.53% | 4.2% |
| 20 | -0.67 | -0.36 | -1.45% | 0.42% | 3.3% |
| 40 | -0.61 | -0.32 | -1.27% | 0.35% | 2.7% |
| 60 | -0.62 | -0.34 | -1.25% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.05 | -0.07 | -0.07 | -0.09 | -0.11 | -0.08 | -0.08 | -0.09 | -0.10 | -0.09 | -0.08 | -0.05 | -0.07 | -0.04 | -0.05 | -0.05 | -0.03 | -0.01 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 1.07 | 0.70 | 0.93 | 0.52 | 0.72 | 0.41 |
| 2013 | 0.25 | 1.20 | 0.48 | 1.48 | 0.69 | 0.14 | -0.27 |
| 2014 | -0.09 | 0.63 | -0.24 | 0.70 | -0.44 | 1.41 | 1.02 |
| 2015 | -0.35 | -0.60 | -1.26 | -1.37 | -2.35 | -0.58 | -0.92 |
| 2016 | -0.29 | -1.76 | -2.12 | -1.81 | -2.16 | -1.80 | -2.07 |
| 2017 | 0.08 | 1.13 | 0.68 | 1.21 | 0.59 | 0.03 | -0.37 |
| 2018 | 0.02 | -0.14 | -0.51 | -0.01 | -0.64 | -0.61 | -0.91 |
| 2019 | -0.04 | 0.13 | -0.27 | 0.08 | -0.34 | 0.60 | 0.33 |
| 2020 | -0.14 | -1.63 | -1.99 | -1.52 | -1.92 | -1.31 | -1.50 |
| 2021 | -0.24 | -0.48 | -0.83 | -0.62 | -0.96 | -0.49 | -0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.29

- Top 1% of name-days: 77% of the gross P&L (11% of the absolute contributions); top 10 names: 83%.
- Returns clipped at ±30%: gross Sharpe -0.33 (return a year -0.71% against -0.64%).
- Against the market: long side 0.26% a year (Sharpe 0.06), short side -0.90% (Sharpe -0.19; positive = its names lagged the market); long share -41%. Raw: long 8.13%, short -8.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -37% | 0.24% | 0.15 | 0.40 |
| mid | 74% | -0.47% | -0.32 | 0.33 |
| high | 64% | -0.41% | -0.27 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZION@2004-01-02 | ZION | -0.150% | 23.5% | 2517 |
| AVZ@2004-01-02 | IVZ | 0.147% | -23.0% | 2517 |
| FII@2004-01-02 | FHI | -0.140% | 21.8% | 2517 |
| EWBC@2004-01-02 | EWBC | 0.138% | -21.5% | 2517 |
| FITB@2004-01-02 | FITB | -0.136% | 21.3% | 2517 |
| HBAN@2004-01-02 | HBAN | -0.134% | 21.0% | 2517 |
| BMO@2004-01-02 | BMO | -0.131% | 20.5% | 1467 |
| COWN@2006-07-13 | COWN | -0.123% | 19.3% | 442 |
| SIVB@2004-01-02 | SIVB | 0.116% | -18.2% | 2517 |
| CMA@2004-01-02 | CMA | -0.115% | 18.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01259 | 47.9% | 0.6033% | -9.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00552 | 92.6% | 0.5112% | -8.0% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.00998 | 47.8% | 0.4774% | -7.5% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.00713 | 44.0% | -0.3138% | 4.9% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00609 | 50.4% | 0.3071% | -4.8% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | -0.00884 | -34.7% | 0.3064% | -4.8% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00528 | -54.7% | -0.2887% | 4.5% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | 0.00719 | 37.3% | 0.2681% | -4.2% |  |
| 2020-03-09 | FTN@2004-01-02 | FHN | 0.01333 | -20.0% | -0.2670% | 4.2% |  |
| 2014-09-26 | JNS@2004-01-02 | JNS | -0.00569 | 43.0% | -0.2447% | 3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.35

- Top 1% of name-days: 38% of the gross P&L (11% of the absolute contributions); top 10 names: 96%.
- Returns clipped at ±30%: gross Sharpe -0.39 (return a year -0.85% against -0.78%).
- Against the market: long side 0.16% a year (Sharpe 0.03), short side -0.94% (Sharpe -0.20; positive = its names lagged the market); long share -21%. Raw: long 8.02%, short -8.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -41% | 0.32% | 0.20 | 0.40 |
| mid | 94% | -0.73% | -0.49 | 0.33 |
| high | 47% | -0.37% | -0.24 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EWBC@2004-01-02 | EWBC | 0.182% | -23.5% | 2517 |
| ZION@2004-01-02 | ZION | -0.167% | 21.6% | 2517 |
| AVZ@2004-01-02 | IVZ | 0.155% | -20.0% | 2517 |
| FII@2004-01-02 | FHI | -0.155% | 20.0% | 2517 |
| COWN@2006-07-13 | COWN | -0.133% | 17.1% | 442 |
| CMA@2004-01-02 | CMA | -0.128% | 16.5% | 2517 |
| BMO@2004-01-02 | BMO | -0.124% | 16.1% | 1467 |
| HBAN@2004-01-02 | HBAN | -0.124% | 16.0% | 2517 |
| FITB@2004-01-02 | FITB | -0.124% | 16.0% | 2517 |
| FBC@2004-01-02 | FBC | -0.123% | 15.9% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01257 | 47.9% | 0.6027% | -7.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00554 | 92.6% | 0.5127% | -6.6% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01001 | 47.8% | 0.4788% | -6.2% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | -0.00938 | -34.7% | 0.3255% | -4.2% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.00706 | 44.0% | -0.3109% | 4.0% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00606 | 50.4% | 0.3057% | -3.9% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00518 | -54.7% | -0.2836% | 3.7% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | 0.00715 | 37.3% | 0.2668% | -3.4% |  |
| 2020-03-09 | FTN@2004-01-02 | FHN | 0.01327 | -20.0% | -0.2658% | 3.4% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00595 | -42.9% | -0.2551% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.14 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **73,621**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
