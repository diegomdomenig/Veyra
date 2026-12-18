# r2_fq4_sbc_burden__chg

-(burden - the same firm's burden 4 quarters earlier): rising stock pay.

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.55** |
| Sharpe, gross, unsmoothed | -0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.58 / -0.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.64 / -0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 12% / -24% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.77 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.60 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.99 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.02 |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -1.39 |
| annual return, net of 5 bps | -1.41% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / -1.15% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.55 | -0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.55 | -0.60 |
| residual Sharpe after momentum and reversal | -0.58 | -0.60 |
| Sharpe, gross, returns clipped at ±30% | -0.64 | -0.67 |
| rank IC x 100 | -0.05 | -0.02 |
| IC t-stat | -0.77 | -0.32 |
| P&L t-stat, gross, unsmoothed | -1.60 | -1.76 |
| Sharpe, gross, best-net half-life | -0.60 | -0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.99 | -0.96 |
| best-net half-life | 40 | 60 |
| style R² | 0.15 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.55 | **-0.58** | -0.02 | 0.02 | 0.01 |
| unsmoothed (h0) | -0.55 | -0.58 | -0.02 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | -0.08 | -0.07 | 0.04 | 0.01 | -0.14 | -0.10 | -0.16 | 0.04 | 0.13 | 0.13 | 0.21 | 0.15 | 0.15 | 0.15 | -1.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | -0.55 | -1.39% | 0.39% | 3.1% |
| 2 | -1.05 | -0.61 | -1.44% | 0.35% | 2.8% |
| 5 | -1.05 | -0.63 | -1.45% | 0.33% | 2.6% |
| 10 | -1.03 | -0.61 | -1.42% | 0.32% | 2.5% |
| 20 | -1.01 | -0.61 | -1.41% | 0.31% | 2.4% |
| 40 | -0.99 | -0.60 | -1.41% | 0.30% | 2.4% |
| 60 | -1.00 | -0.62 | -1.44% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.06 | -0.07 | -0.07 | -0.07 | -0.07 | -0.09 | -0.08 | -0.08 | -0.08 | -0.08 | -0.08 | -0.07 | -0.07 | -0.06 | -0.06 | -0.06 | -0.06 | -0.07 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 0.34 | -0.29 | 0.34 | -0.29 | -0.79 | -1.31 |
| 2013 | 0.07 | -0.80 | -1.40 | -0.80 | -1.40 | -0.53 | -0.99 |
| 2014 | 0.12 | 1.71 | 1.23 | 1.71 | 1.23 | 1.67 | 1.29 |
| 2015 | -0.13 | -0.49 | -0.98 | -0.49 | -0.98 | -1.04 | -1.46 |
| 2016 | 0.14 | 0.02 | -0.49 | 0.02 | -0.49 | 0.64 | 0.21 |
| 2017 | 0.27 | 0.51 | 0.03 | 0.51 | 0.03 | 0.28 | -0.12 |
| 2018 | -0.31 | -2.48 | -3.03 | -2.48 | -3.03 | -2.21 | -2.64 |
| 2019 | -0.53 | -1.48 | -1.88 | -1.48 | -1.88 | -1.65 | -1.99 |
| 2020 | -0.49 | -2.10 | -2.50 | -2.10 | -2.50 | -1.41 | -1.73 |
| 2021 | 0.05 | -0.12 | -0.52 | -0.12 | -0.52 | -0.50 | -0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.55

- Top 1% of name-days: 45% of the gross P&L (12% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe -0.64 (return a year -0.82% against -0.75%).
- Against the market: long side 0.24% a year (Sharpe 0.15), short side -1.00% (Sharpe -0.57; positive = its names lagged the market); long share -32%. Raw: long 8.12%, short -8.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | -0.21% | -0.24 | 0.33 |
| mid | 44% | -0.33% | -0.36 | 0.34 |
| high | 29% | -0.21% | -0.30 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.052% | -6.9% | 565 |
| FLGT@2016-09-29 | FLGT | 0.049% | -6.6% | 442 |
| WTW@2004-01-02 | WW | 0.044% | -5.9% | 2411 |
| ARIA@2004-01-02 |  | 0.043% | -5.7% | 1216 |
| TTD@2016-09-21 | TTD | -0.043% | 5.7% | 1070 |
| AMHC@2004-01-02 | TVTY | -0.041% | 5.5% | 2257 |
| PTCT@2013-06-20 | PTCT | 0.040% | -5.4% | 1799 |
| DXCM@2005-04-14 | DXCM | 0.040% | -5.4% | 2480 |
| SEDG@2015-03-26 | SEDG | -0.040% | 5.4% | 1449 |
| ITMN@2004-01-02 |  | 0.038% | -5.1% | 630 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00128 | 230.9% | -0.2953% | 3.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00144 | 170.8% | 0.2462% | -3.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00135 | 172.2% | 0.2320% | -3.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00140 | 151.2% | 0.2115% | -2.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00139 | 130.4% | 0.1815% | -2.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00136 | 130.0% | 0.1769% | -2.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00169 | 88.3% | 0.1492% | -2.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00120 | 120.1% | 0.1444% | -1.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00147 | 97.6% | -0.1440% | 1.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00149 | 96.0% | -0.1426% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.18 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **55,176**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
