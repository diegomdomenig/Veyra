# r2_ow1_skill_trade_follow__tb9

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); skilled minus unskilled, deciles: sk >= 0.9 vs <= 0.1.

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -17% / 21% / 42% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.05 |
| IC t-stat (Newey-West, 10 lags) | 3.37 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0018 / 3.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.05% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.43 | 0.25 |
| residual Sharpe after momentum and reversal | 0.50 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.19 |
| rank IC x 100 | 0.19 | 0.11 |
| IC t-stat | 3.37 | 2.04 |
| P&L t-stat, gross, unsmoothed | 1.33 | 0.77 |
| Sharpe, gross, best-net half-life | 0.33 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.28 |
| best-net half-life | 5 | 5 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.43 | **0.50** | -0.00 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.43 | 0.50 | -0.00 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | -0.02 | 0.01 | 0.01 | -0.02 | 0.01 | 0.09 | 0.01 | -0.04 | 0.01 | -0.02 | -0.03 | 0.00 | -0.07 | 0.02 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.43 | -0.33% | 0.84% | 6.7% |
| 2 | -0.16 | 0.36 | -0.28% | 0.67% | 5.3% |
| 5 | -0.15 | 0.33 | -0.26% | 0.58% | 4.6% |
| 10 | -0.19 | 0.25 | -0.33% | 0.52% | 4.2% |
| 20 | -0.28 | 0.13 | -0.49% | 0.47% | 3.7% |
| 40 | -0.35 | 0.04 | -0.59% | 0.42% | 3.3% |
| 60 | -0.34 | 0.03 | -0.59% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.20 | 0.17 | 0.18 | 0.18 | 0.16 | 0.19 | 0.21 | 0.18 | 0.19 | 0.19 | 0.16 | 0.16 | 0.18 | 0.17 | 0.16 | 0.17 | 0.18 | 0.18 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | -0.20 | -0.96 | -0.20 | -0.96 | 0.20 | -0.36 |
| 2013 | -0.14 | 0.26 | -0.46 | 0.26 | -0.46 | 0.04 | -0.49 |
| 2014 | 0.30 | 2.50 | 1.82 | 2.50 | 1.82 | 2.44 | 1.92 |
| 2015 | 0.54 | -0.16 | -0.82 | -0.16 | -0.82 | -0.15 | -0.65 |
| 2016 | 0.44 | -0.40 | -1.06 | -0.40 | -1.06 | -0.54 | -1.05 |
| 2017 | -0.03 | -1.86 | -2.45 | -1.86 | -2.45 | -1.72 | -2.18 |
| 2018 | 0.10 | 1.60 | 0.93 | 1.60 | 0.93 | 1.31 | 0.79 |
| 2019 | 0.31 | -0.05 | -0.63 | -0.05 | -0.63 | -0.13 | -0.57 |
| 2020 | 0.10 | 1.25 | 0.71 | 1.25 | 0.71 | 0.95 | 0.53 |
| 2021 | 0.46 | 1.16 | 0.66 | 1.16 | 0.66 | 0.84 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.43

- Top 1% of name-days: -17% of the gross P&L (21% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.64% against 0.76%).
- Against the market: long side 0.62% a year (Sharpe 0.31), short side 0.09% (Sharpe 0.04; positive = its names lagged the market); long share 87%. Raw: long 8.49%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.03% | 0.03 | 0.34 |
| mid | 72% | 0.54% | 0.45 | 0.38 |
| high | 24% | 0.18% | 0.20 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.099% | 13.1% | 985 |
| SM@2004-01-02 | SM | 0.088% | 11.6% | 2307 |
| GME@2004-01-02 | GME | 0.085% | 11.2% | 2285 |
| PRTA@2012-12-21 | PRTA | -0.082% | -10.8% | 1911 |
| INSM@2004-01-02 | INSM | 0.070% | 9.3% | 2055 |
| YELL@2004-01-02 | YRCW | -0.069% | -9.1% | 1386 |
| AXSM@2015-11-19 | AXSM | 0.065% | 8.5% | 695 |
| BYD@2004-01-02 | BYD | 0.064% | 8.5% | 2517 |
| GPAC@2015-10-29 | PRPL | -0.062% | -8.2% | 442 |
| CD@2004-01-02 | CAR | 0.061% | 8.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00305 | 172.2% | -0.5251% | -6.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00290 | 130.4% | -0.3787% | -5.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00329 | 110.5% | 0.3635% | 4.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00180 | 199.7% | -0.3594% | -4.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00154 | 230.9% | 0.3548% | 4.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00272 | 114.4% | 0.3114% | 4.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00326 | 92.5% | -0.3013% | -4.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00206 | 146.0% | -0.3007% | -4.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00279 | 103.9% | 0.2901% | 3.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00336 | 85.3% | 0.2864% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.23 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **17,250**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
