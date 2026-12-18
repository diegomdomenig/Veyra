# r2_nw8_soft_news_reversal__dn_f10_vsall

As __dn_vsall (decayed over 5) live from 10 event names (the 30-name floor leaves the one-leg book live on a fifth of sessions).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.14 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 518% / 45% / 57% |
| rank IC (1 session ahead), mean | -0.0042 |
| IC information ratio, annualised | -0.67 |
| IC t-stat (Newey-West, 10 lags) | -2.21 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.10 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.64% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / 0.03% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.54.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.31 | 0.32 |
| residual Sharpe after momentum and reversal | 0.14 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.23 |
| rank IC x 100 | -0.42 | 0.06 |
| IC t-stat | -2.21 | 0.38 |
| P&L t-stat, gross, unsmoothed | 1.04 | 1.10 |
| Sharpe, gross, best-net half-life | 0.05 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.31 | **0.14** | 0.00 | 0.24 | 0.05 |
| unsmoothed (h0) | 0.31 | 0.14 | 0.00 | 0.24 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.14 | 0.22 | -0.23 | 0.19 | 0.25 | -0.14 | -0.11 | -0.02 | -0.22 | 0.05 | 0.06 | -0.10 | -0.05 | 0.05 | 0.20 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | 0.31 | -4.47% | 5.48% | 43.5% |
| 2 | -0.88 | 0.19 | -2.77% | 3.12% | 24.7% |
| 5 | -0.82 | 0.02 | -2.05% | 1.86% | 14.8% |
| 10 | -0.73 | -0.05 | -1.56% | 1.19% | 9.5% |
| 20 | -0.55 | -0.02 | -1.06% | 0.78% | 6.2% |
| 40 | -0.39 | 0.04 | -0.73% | 0.56% | 4.4% |
| 60 | -0.34 | 0.05 | -0.64% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.42 | -0.49 | -0.36 | -0.34 | -0.32 | -0.31 | -0.17 | -0.12 | -0.22 | -0.18 | -0.25 | -0.52 | -0.42 | -0.44 | -0.39 | -0.51 | -0.50 | -0.44 | -0.27 | -0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.40 | -2.25 | -3.81 | -2.25 | -3.81 | -1.38 | -1.70 |
| 2013 | 0.05 | 1.70 | -0.28 | 1.70 | -0.28 | 2.92 | 2.37 |
| 2014 | -1.16 | -0.50 | -2.40 | -0.50 | -2.40 | 1.67 | 1.01 |
| 2015 | -0.43 | 0.13 | -1.47 | 0.13 | -1.47 | -1.89 | -2.42 |
| 2016 | 0.62 | -0.44 | -2.00 | -0.44 | -2.00 | -1.31 | -1.73 |
| 2017 | -0.89 | 1.33 | -0.70 | 1.33 | -0.70 | 0.67 | 0.30 |
| 2018 | -0.12 | -0.32 | -1.76 | -0.32 | -1.76 | -0.37 | -0.78 |
| 2019 | -1.00 | 0.70 | -0.52 | 0.70 | -0.52 | -0.30 | -0.70 |
| 2020 | -0.81 | 2.09 | 1.25 | 2.09 | 1.25 | 1.41 | 1.09 |
| 2021 | 0.03 | -0.23 | -1.55 | -0.23 | -1.55 | -0.30 | -0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.31

- Top 1% of name-days: 518% of the gross P&L (45% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.69% against 1.25%).
- Against the market: long side 1.22% a year (Sharpe 0.27), short side 0.04% (Sharpe 0.02; positive = its names lagged the market); long share 96%. Raw: long 8.16%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.51% | 0.24 | 0.20 |
| mid | 17% | 0.22% | 0.08 | 0.24 |
| high | 42% | 0.52% | 0.18 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 |  | 0.436% | 34.9% | 868 |
| PCG@2004-01-02 | PCG | 0.209% | 16.7% | 2360 |
| FB@2012-05-18 | FB | 0.182% | 14.5% | 2037 |
| AMC@2013-12-18 | AMC | 0.181% | 14.5% | 1389 |
| RCL@2004-01-02 | RCL | -0.168% | -13.4% | 2360 |
| ADXS@2013-10-17 | ADXS | 0.157% | 12.6% | 611 |
| WYNN@2004-01-02 | WYNN | -0.149% | -12.0% | 2360 |
| X@2004-01-02 | X | 0.149% | 11.9% | 2360 |
| BODY@2010-10-15 | BODY | -0.143% | -11.4% | 376 |
| ESPR@2013-06-26 | ESPR | -0.142% | -11.3% | 1642 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.02532 | 171.6% | 4.3439% | 34.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.03480 | 74.6% | 2.5956% | 20.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.01733 | 92.6% | 1.6049% | 12.9% |  |
| 2018-09-25 | TGTX@2013-05-30 | TGTX | 0.03480 | -44.3% | -1.5427% | -12.4% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | 0.02338 | 65.4% | 1.5292% | 12.3% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.02918 | -48.6% | -1.4167% | -11.4% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.02281 | -48.7% | -1.1107% | -8.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.01054 | 96.0% | 1.0112% | 8.1% |  |
| 2018-11-15 | PCG@2004-01-02 | PCG | 0.03204 | -30.7% | -0.9829% | -7.9% |  |
| 2015-06-01 | SINA@2004-01-02 | SINA | 0.04175 | 23.3% | 0.9718% | 7.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.34 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **65,228**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
