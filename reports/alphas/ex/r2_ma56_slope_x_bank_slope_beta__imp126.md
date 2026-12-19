# r2_ma56_slope_x_bank_slope_beta__imp126

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): under-reaction form: B(SLP3) x the purged slope move of the last 126 sessions, orthogonal to the stock's own residual move over them.

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.35** |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.45 / -0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.38 / -0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 11% / 36% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.18 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -1.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.74 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.00 |
| Sharpe, net, traded one session later | -0.76 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -1.58% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -1.42% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.49.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.35 | -0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.35 | -0.56 |
| residual Sharpe after momentum and reversal | -0.45 | -0.70 |
| Sharpe, gross, returns clipped at ±30% | -0.38 | -0.60 |
| rank IC x 100 | -0.05 | -0.09 |
| IC t-stat | -1.18 | -1.60 |
| P&L t-stat, gross, unsmoothed | -1.15 | -1.81 |
| Sharpe, gross, best-net half-life | -0.47 | -0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.74 | -0.98 |
| best-net half-life | 60 | 5 |
| style R² | 0.10 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.35 | **-0.45** | -0.02 | 0.09 | 0.02 |
| unsmoothed (h0) | -0.35 | -0.45 | -0.02 | 0.09 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.04 | 0.01 | -0.16 | 0.14 | -0.08 | -0.13 | -0.14 | -0.10 | -0.07 | 0.11 | 0.04 | 0.07 | 0.00 | -0.10 | 0.10 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | -0.35 | -2.21% | 1.20% | 9.5% |
| 2 | -0.99 | -0.52 | -2.20% | 0.80% | 6.3% |
| 5 | -0.82 | -0.45 | -1.82% | 0.57% | 4.5% |
| 10 | -0.92 | -0.59 | -2.04% | 0.47% | 3.8% |
| 20 | -0.88 | -0.58 | -1.93% | 0.41% | 3.3% |
| 40 | -0.91 | -0.64 | -2.00% | 0.36% | 2.8% |
| 60 | -0.74 | -0.47 | -1.58% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.06 | -0.08 | -0.07 | -0.09 | -0.11 | -0.10 | -0.08 | -0.07 | -0.08 | -0.07 | -0.08 | -0.07 | -0.08 | -0.07 | -0.08 | -0.04 | -0.05 | -0.06 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 0.33 | -0.37 | 0.33 | -0.37 | 0.27 | 0.00 |
| 2013 | 0.03 | -0.44 | -1.33 | -0.44 | -1.33 | -0.90 | -1.27 |
| 2014 | -0.06 | 0.19 | -0.87 | 0.19 | -0.87 | 0.02 | -0.32 |
| 2015 | -0.09 | -0.49 | -1.38 | -0.49 | -1.38 | -1.41 | -1.67 |
| 2016 | -0.26 | -1.32 | -1.93 | -1.32 | -1.93 | -3.00 | -3.30 |
| 2017 | 0.04 | 0.62 | -0.06 | 0.62 | -0.06 | -0.09 | -0.51 |
| 2018 | 0.16 | 0.68 | 0.24 | 0.68 | 0.24 | 0.15 | -0.15 |
| 2019 | -0.01 | -0.07 | -0.64 | -0.07 | -0.64 | -0.01 | -0.26 |
| 2020 | -0.19 | -1.38 | -1.85 | -1.38 | -1.85 | -0.25 | -0.45 |
| 2021 | -0.03 | 0.02 | -0.82 | 0.02 | -0.82 | 0.25 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.35

- Top 1% of name-days: 66% of the gross P&L (11% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe -0.38 (return a year -0.82% against -0.76%).
- Against the market: long side 0.30% a year (Sharpe 0.06), short side -1.07% (Sharpe -0.23; positive = its names lagged the market); long share -39%. Raw: long 8.18%, short -8.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | -0.12% | -0.08 | 0.39 |
| mid | 2% | -0.02% | -0.01 | 0.33 |
| high | 82% | -0.63% | -0.41 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZION@2004-01-02 | ZION | -0.144% | 18.9% | 2517 |
| HBAN@2004-01-02 | HBAN | -0.114% | 15.0% | 2517 |
| FII@2004-01-02 | FHI | -0.112% | 14.7% | 2517 |
| FITB@2004-01-02 | FITB | -0.104% | 13.7% | 2517 |
| AVZ@2004-01-02 | IVZ | 0.103% | -13.5% | 2517 |
| FTN@2004-01-02 | FHN | -0.102% | 13.4% | 2517 |
| MWD@2004-01-02 | MS | 0.100% | -13.1% | 2517 |
| EWBC@2004-01-02 | EWBC | 0.099% | -13.1% | 2517 |
| ISBC@2005-10-12 | ISBC | 0.096% | -12.5% | 2391 |
| BMO@2004-01-02 | BMO | -0.095% | 12.5% | 1341 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00681 | 92.6% | 0.6310% | -8.3% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01188 | 47.9% | 0.5696% | -7.5% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01122 | 47.8% | 0.5365% | -7.1% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00603 | -54.7% | -0.3301% | 4.3% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00614 | 50.4% | 0.3099% | -4.1% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | 0.00793 | 37.3% | 0.2959% | -3.9% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00652 | -42.9% | -0.2795% | 3.7% |  |
| 2021-10-28 | LC@2014-12-11 | LC | -0.00842 | 33.0% | -0.2783% | 3.7% |  |
| 2020-03-18 | ECPG@2004-01-02 | ECPG | 0.00714 | -38.7% | -0.2766% | 3.6% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | -0.00395 | 65.8% | -0.2597% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.08 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **74,251**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
