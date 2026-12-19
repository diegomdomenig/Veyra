# r2_an1_rc_quiet_signed__muted_px

As muted on rating changes without MOVE (news ignored), DECAY 10.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.58 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.77 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 25% / 14% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 2.16 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 1.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.58 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / 1.12% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.76 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.19 | 0.34 |
| residual Sharpe after momentum and reversal | 0.58 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.80 |
| rank IC x 100 | 0.09 | 0.16 |
| IC t-stat | 2.16 | 3.52 |
| P&L t-stat, gross, unsmoothed | 0.58 | 1.11 |
| Sharpe, gross, best-net half-life | 0.74 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.44 |
| best-net half-life | 40 | 60 |
| style R² | 0.11 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.74 | **0.58** | 0.02 | 0.11 | 0.04 |
| unsmoothed (h0) | 0.19 | 0.06 | -0.00 | 0.27 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.20 | 0.07 | 0.01 | 0.01 | 0.06 | 0.06 | -0.21 | -0.01 | -0.12 | -0.05 | 0.03 | -0.00 | 0.07 | 0.01 | 0.11 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.93 | 0.19 | -5.83% | 6.76% | 53.6% |
| 2 | -0.60 | 0.14 | -3.06% | 3.51% | 27.8% |
| 5 | -0.28 | 0.33 | -1.12% | 2.20% | 17.5% |
| 10 | -0.00 | 0.53 | -0.01% | 1.43% | 11.4% |
| 20 | 0.23 | 0.69 | 0.59% | 0.92% | 7.3% |
| 40 | 0.33 | 0.74 | 0.72% | 0.63% | 5.0% |
| 60 | 0.31 | 0.69 | 0.64% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.03 | 0.03 | 0.02 | 0.03 | 0.06 | 0.06 | 0.00 | 0.04 | 0.03 | 0.05 | 0.09 | 0.07 | 0.04 | 0.02 | -0.01 | 0.03 | 0.03 | -0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 1.21 | 0.81 | 0.71 | -0.58 | 1.21 | 0.81 |
| 2013 | 0.11 | 1.24 | 0.65 | 1.27 | -0.24 | 1.24 | 0.65 |
| 2014 | -0.02 | 1.69 | 1.32 | -0.88 | -1.99 | 1.69 | 1.32 |
| 2015 | 0.12 | -0.28 | -0.68 | 1.57 | 0.32 | -0.28 | -0.68 |
| 2016 | 0.16 | -1.13 | -1.60 | 0.34 | -0.90 | -1.13 | -1.60 |
| 2017 | 0.05 | 0.84 | 0.40 | 0.46 | -0.87 | 0.84 | 0.40 |
| 2018 | 0.10 | 0.20 | -0.24 | 0.60 | -0.71 | 0.20 | -0.24 |
| 2019 | -0.03 | 1.18 | 0.76 | -1.17 | -2.14 | 1.18 | 0.76 |
| 2020 | 0.16 | -0.30 | -0.63 | 0.06 | -0.74 | -0.30 | -0.63 |
| 2021 | 0.14 | 2.89 | 2.54 | -0.10 | -1.07 | 2.89 | 2.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.74

- Top 1% of name-days: 31% of the gross P&L (25% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.63% against 1.60%).
- Against the market: long side 0.43% a year (Sharpe 0.18), short side 1.12% (Sharpe 0.50; positive = its names lagged the market); long share 28%. Raw: long 8.30%, short -6.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.39% | 0.46 | 0.11 |
| mid | 41% | 0.66% | 0.53 | 0.28 |
| high | 35% | 0.55% | 0.33 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.144% | 9.0% | 1750 |
| ACHN@2006-10-26 | ACHN | 0.123% | 7.7% | 936 |
| APA@2004-01-02 | APA | -0.117% | -7.3% | 2496 |
| HP@2004-01-02 | HP | -0.116% | -7.2% | 2517 |
| SWN@2004-01-02 | SWN | -0.109% | -6.8% | 1482 |
| TWTR@2013-11-07 | TWTR | 0.107% | 6.7% | 1772 |
| ZYME@2017-04-28 | ZYME | 0.097% | 6.1% | 569 |
| ATHL@2013-08-02 |  | 0.095% | 5.9% | 75 |
| GPRO@2014-06-26 | GPRO | -0.084% | -5.3% | 1020 |
| SRAQ@2016-04-15 | CDEV | 0.082% | 5.1% | 285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-29 | ATHL@2013-08-02 | ATHL | 0.02747 | 24.8% | 0.6812% | 4.3% |  |
| 2018-11-14 | SWCH@2017-10-06 | SWCH | 0.02770 | -23.7% | -0.6551% | -4.1% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00854 | -53.9% | -0.4600% | -2.9% |  |
| 2021-12-03 | DASH@2020-12-09 | DASH | 0.07578 | -5.1% | -0.3837% | -2.4% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.00760 | 48.9% | -0.3719% | -2.3% |  |
| 2020-03-09 | MRO@2004-01-02 | MRO | -0.00758 | -46.9% | 0.3551% | 2.2% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00465 | 74.1% | 0.3445% | 2.2% |  |
| 2017-07-19 | VRTX@2004-01-02 | VRTX | 0.01600 | 20.8% | 0.3333% | 2.1% |  |
| 2012-07-27 | AWAY@2011-06-29 | AWAY | 0.04149 | 7.8% | 0.3239% | 2.0% |  |
| 2015-11-06 | ZSPH@2014-06-18 | ZSPH | -0.00784 | 40.6% | -0.3186% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: -172% of the gross P&L (14% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 1.77% against 1.18%).
- Against the market: long side 1.52% a year (Sharpe 0.30), short side -0.35% (Sharpe -0.07; positive = its names lagged the market); long share 130%. Raw: long 9.50%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.31% | 0.12 | 0.09 |
| mid | 10% | 0.12% | 0.03 | 0.26 |
| high | 63% | 0.74% | 0.15 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPR@2006-11-21 | SPR | 0.491% | 41.7% | 183 |
| RIMM@2004-01-02 | BB | 0.457% | 38.8% | 257 |
| MGNX@2013-10-10 | MGNX | -0.438% | -37.2% | 60 |
| HP@2004-01-02 | HP | -0.414% | -35.2% | 361 |
| APA@2004-01-02 | APA | -0.390% | -33.1% | 305 |
| EOG@2004-01-02 | EOG | 0.372% | 31.5% | 394 |
| ITMN@2004-01-02 | ITMN | -0.352% | -29.9% | 41 |
| ECA@2004-01-02 | ECA | 0.344% | 29.2% | 224 |
| PTEN@2004-01-02 | PTEN | 0.317% | 26.9% | 296 |
| FON@2004-01-02 | S | -0.266% | -22.5% | 145 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.03235 | 130.4% | -4.2189% | -35.8% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.08681 | 35.4% | -3.0740% | -26.1% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.04600 | 54.5% | -2.5050% | -21.3% |  |
| 2017-09-13 | LOXO@2014-08-01 | LOXO | -0.15091 | 15.3% | -2.3065% | -19.6% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.03841 | 48.1% | 1.8493% | 15.7% |  |
| 2014-11-07 | GDP@2004-01-02 | GDP | -0.08993 | 20.2% | -1.8178% | -15.4% |  |
| 2020-11-09 | SPR@2006-11-21 | SPR | 0.07443 | 23.3% | 1.7313% | 14.7% |  |
| 2014-11-04 | FON@2004-01-02 | S | 0.09404 | -16.5% | -1.5472% | -13.1% |  |
| 2020-11-10 | SPR@2006-11-21 | SPR | 0.12119 | 12.7% | 1.5353% | 13.0% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | -0.05083 | 28.7% | -1.4587% | -12.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.18 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **88,181**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
