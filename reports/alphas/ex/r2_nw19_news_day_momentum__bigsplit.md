# r2_nw19_news_day_momentum__bigsplit

News label within big moves: z(sum of ar over no-news days with |z| >= 1.5) - z(sum over news days with |z| >= 1.5), main's names.

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.09 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.04 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -136% / 16% / 45% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.14% / 0.17% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.14 | 0.23 |
| residual Sharpe after momentum and reversal | 0.09 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | 0.16 |
| rank IC x 100 | 0.13 | 0.16 |
| IC t-stat | 1.84 | 1.88 |
| P&L t-stat, gross, unsmoothed | 0.44 | 0.73 |
| Sharpe, gross, best-net half-life | 0.05 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.16 |
| best-net half-life | 60 | 40 |
| style R² | 0.12 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **0.09** | 0.09 | -0.02 | 0.04 |
| unsmoothed (h0) | 0.14 | 0.09 | 0.09 | -0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.04 | -0.04 | -0.04 | 0.01 | -0.19 | 0.23 | 0.02 | -0.03 | 0.10 | -0.07 | -0.08 | -0.05 | -0.04 | -0.02 | 0.12 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.14 | -0.97% | 1.02% | 8.1% |
| 2 | -0.36 | 0.07 | -0.74% | 0.64% | 5.1% |
| 5 | -0.35 | 0.03 | -0.71% | 0.51% | 4.1% |
| 10 | -0.34 | 0.00 | -0.69% | 0.44% | 3.5% |
| 20 | -0.30 | 0.02 | -0.60% | 0.39% | 3.1% |
| 40 | -0.28 | 0.03 | -0.55% | 0.36% | 2.8% |
| 60 | -0.26 | 0.05 | -0.50% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.11 | 0.10 | 0.11 | 0.10 | 0.10 | 0.10 | 0.11 | 0.11 | 0.12 | 0.12 | 0.10 | 0.11 | 0.12 | 0.11 | 0.10 | 0.09 | 0.09 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.26 | 0.57 | 1.26 | 0.57 | 0.96 | 0.58 |
| 2013 | 0.24 | -0.61 | -1.41 | -0.61 | -1.41 | -0.45 | -0.84 |
| 2014 | 0.04 | -0.38 | -1.00 | -0.38 | -1.00 | -0.56 | -0.85 |
| 2015 | 0.30 | 1.88 | 1.29 | 1.88 | 1.29 | 1.95 | 1.68 |
| 2016 | 0.29 | 0.94 | 0.39 | 0.94 | 0.39 | 0.16 | -0.13 |
| 2017 | -0.20 | 0.20 | -0.47 | 0.20 | -0.47 | -0.33 | -0.67 |
| 2018 | 0.39 | 0.04 | -0.62 | 0.04 | -0.62 | -0.59 | -0.94 |
| 2019 | 0.10 | 0.50 | -0.11 | 0.50 | -0.11 | 0.11 | -0.18 |
| 2020 | -0.21 | -2.31 | -2.92 | -2.31 | -2.92 | -1.06 | -1.38 |
| 2021 | 0.21 | -0.04 | -0.53 | -0.04 | -0.53 | 0.20 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: -136% of the gross P&L (16% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.09% against 0.29%).
- Against the market: long side -0.01% a year (Sharpe -0.00), short side 0.23% (Sharpe 0.09; positive = its names lagged the market); long share -2%. Raw: long 7.87%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 0.20% | 0.19 | 0.15 |
| mid | 68% | 0.20% | 0.15 | 0.33 |
| high | -35% | -0.10% | -0.07 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.142% | 48.5% | 1821 |
| PTCT@2013-06-20 | PTCT | 0.123% | 42.1% | 1820 |
| ICPT@2012-10-11 | ICPT | 0.113% | 38.6% | 2014 |
| MRNA@2018-12-07 | MRNA | -0.092% | -31.3% | 525 |
| DXCM@2005-04-14 | DXCM | 0.090% | 30.7% | 1876 |
| AVII@2004-01-02 | SRPT | -0.088% | -30.0% | 2328 |
| FSLR@2006-11-17 | FSLR | -0.087% | -29.7% | 2420 |
| ARWR@2004-09-03 | ARWR | 0.077% | 26.3% | 1429 |
| TSLA@2010-06-29 | TSLA | -0.076% | -25.8% | 2517 |
| TGTX@2013-05-30 | TGTX | -0.073% | -24.8% | 1579 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00264 | 295.4% | 0.7791% | 26.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00222 | 281.1% | 0.6234% | 21.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00250 | 172.2% | 0.4305% | 14.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00280 | 145.0% | -0.4062% | -13.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00278 | 140.1% | 0.3896% | 13.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00369 | 101.1% | 0.3735% | 12.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00518 | 68.6% | 0.3557% | 12.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00380 | 88.3% | 0.3356% | 11.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00300 | 109.7% | 0.3289% | 11.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00159 | 199.7% | -0.3185% | -10.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.13 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **71,521**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
