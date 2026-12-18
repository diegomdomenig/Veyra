# r2_al48_pat_grant_window_return__diff

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; grant weeks against the company's own non-grant Tuesdays over 26 weeks, (mean_g - mean_p) / sqrt(1/n_g + 1/n_p); 0 without both.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.22 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.10 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -30% / 11% / 34% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.69 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 17% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.61 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.67% / -1.63% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.19 | 0.24 |
| residual Sharpe after momentum and reversal | 0.22 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.15 |
| rank IC x 100 | 0.05 | 0.08 |
| IC t-stat | 0.69 | 1.05 |
| P&L t-stat, gross, unsmoothed | 0.61 | 0.77 |
| Sharpe, gross, best-net half-life | 0.02 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.20 |
| best-net half-life | 40 | 40 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.19 | **0.22** | -0.03 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.19 | 0.22 | -0.03 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.00 | -0.06 | 0.02 | 0.01 | -0.04 | -0.14 | 0.04 | -0.09 | 0.01 | 0.06 | 0.07 | 0.05 | 0.07 | -0.06 | 0.03 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.19 | -0.78% | 0.83% | 6.6% |
| 2 | -0.38 | 0.15 | -0.61% | 0.60% | 4.8% |
| 5 | -0.36 | 0.10 | -0.58% | 0.49% | 3.9% |
| 10 | -0.35 | 0.06 | -0.57% | 0.42% | 3.4% |
| 20 | -0.36 | 0.01 | -0.61% | 0.38% | 3.0% |
| 40 | -0.33 | 0.02 | -0.56% | 0.34% | 2.7% |
| 60 | -0.34 | -0.01 | -0.60% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.04 | 0.01 | 0.02 | 0.00 | 0.01 | 0.00 | 0.01 | -0.01 | -0.01 | -0.03 | -0.01 | -0.01 | -0.01 | 0.01 | 0.01 | 0.02 | 0.01 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.35 | -0.37 | 0.35 | -0.37 | 0.26 | -0.10 |
| 2013 | 0.59 | 1.52 | 0.73 | 1.52 | 0.73 | 0.69 | 0.31 |
| 2014 | 0.20 | 1.95 | 1.18 | 1.95 | 1.18 | 0.43 | 0.03 |
| 2015 | -0.25 | -0.81 | -1.51 | -0.81 | -1.51 | -1.56 | -1.95 |
| 2016 | 0.18 | 0.53 | -0.17 | 0.53 | -0.17 | 1.69 | 1.31 |
| 2017 | -0.06 | -1.26 | -1.93 | -1.26 | -1.93 | -0.85 | -1.17 |
| 2018 | 0.31 | 0.37 | -0.23 | 0.37 | -0.23 | 0.34 | 0.00 |
| 2019 | 0.22 | 0.67 | 0.03 | 0.67 | 0.03 | 0.58 | 0.24 |
| 2020 | -0.55 | -0.53 | -1.14 | -0.53 | -1.14 | -0.65 | -0.96 |
| 2021 | -0.25 | -0.36 | -0.99 | -0.36 | -0.99 | -0.40 | -0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.19

- Top 1% of name-days: -30% of the gross P&L (11% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.15% against 0.31%).
- Against the market: long side 1.68% a year (Sharpe 0.69), short side -1.37% (Sharpe -0.55; positive = its names lagged the market); long share 546%. Raw: long 9.54%, short -9.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 0.18% | 0.18 | 0.26 |
| mid | 2% | 0.01% | 0.01 | 0.32 |
| high | 38% | 0.12% | 0.13 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.105% | -34.4% | 1302 |
| AVII@2004-01-02 | SRPT | 0.088% | 28.8% | 2328 |
| ARRY@2004-01-02 |  | -0.084% | -27.7% | 1023 |
| EXAS@2004-01-02 | EXAS | 0.082% | 27.0% | 2511 |
| SGMS@2004-01-02 | SGMS | -0.080% | -26.3% | 2517 |
| CPS@2013-10-17 | CPS | 0.076% | 24.9% | 1428 |
| PANL@2004-01-02 | OLED | 0.064% | 20.9% | 2517 |
| LPSN@2004-01-02 | LPSN | 0.063% | 20.5% | 1861 |
| AAOI@2013-09-26 | AAOI | -0.062% | -20.3% | 1553 |
| MMSI@2004-01-02 | MMSI | 0.062% | 20.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00204 | 230.9% | -0.4710% | -15.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00131 | 295.4% | 0.3877% | 12.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00200 | 168.1% | -0.3367% | -11.0% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00376 | 84.2% | 0.3168% | 10.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00236 | 130.4% | 0.3076% | 10.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00214 | 130.0% | 0.2779% | 9.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00231 | 119.6% | -0.2763% | -9.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00159 | 170.8% | 0.2717% | 8.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00216 | 120.1% | 0.2593% | 8.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00126 | 199.7% | 0.2517% | 8.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.14 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **42,520**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
