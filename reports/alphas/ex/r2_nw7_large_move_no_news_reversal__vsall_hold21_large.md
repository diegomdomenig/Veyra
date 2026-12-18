# r2_nw7_large_move_no_news_reversal__vsall_hold21_large

__vsall_hold21 in the large half (market-cap rank <= 1,000).

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.62 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.87 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -7% / 21% / 13% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.15 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0062 / 3.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 0.91% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.53 |
| best-gross half-life | 10 | 2 |
| Sharpe, gross, unsmoothed | 0.58 | 0.34 |
| residual Sharpe after momentum and reversal | 0.62 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.58 |
| rank IC x 100 | 0.02 | 0.10 |
| IC t-stat | 0.15 | 0.79 |
| P&L t-stat, gross, unsmoothed | 1.78 | 1.10 |
| Sharpe, gross, best-net half-life | 0.75 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.11 |
| best-net half-life | 40 | 40 |
| style R² | 0.14 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.84 | **0.62** | 0.00 | 0.16 | 0.11 |
| unsmoothed (h0) | 0.58 | 0.18 | 0.05 | 0.31 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.13 | -0.06 | -0.05 | 0.05 | 0.09 | -0.11 | -0.22 | 0.08 | -0.13 | 0.05 | 0.10 | 0.17 | 0.10 | 0.06 | 0.14 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.58 | -1.08% | 2.19% | 17.4% |
| 2 | -0.02 | 0.77 | -0.04% | 1.51% | 12.0% |
| 5 | 0.11 | 0.83 | 0.23% | 1.22% | 9.7% |
| 10 | 0.19 | 0.84 | 0.36% | 0.97% | 7.7% |
| 20 | 0.26 | 0.82 | 0.44% | 0.72% | 5.7% |
| 40 | 0.26 | 0.75 | 0.43% | 0.54% | 4.3% |
| 60 | 0.21 | 0.66 | 0.35% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.05 | -0.01 | -0.07 | -0.03 | -0.03 | -0.02 | -0.01 | -0.06 | -0.00 | -0.01 | -0.08 | -0.12 | -0.01 | -0.03 | 0.02 | -0.06 | -0.10 | -0.05 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.47 | -0.37 | 0.55 | -0.76 | -0.07 | -0.66 |
| 2013 | -0.41 | 0.24 | -0.57 | -0.33 | -1.77 | 0.38 | -0.20 |
| 2014 | -0.14 | 0.59 | -0.18 | 0.54 | -0.71 | 0.48 | -0.09 |
| 2015 | -0.00 | 0.64 | -0.04 | -0.14 | -1.30 | 0.74 | 0.28 |
| 2016 | -0.24 | -0.54 | -1.19 | 0.53 | -0.62 | 0.03 | -0.47 |
| 2017 | 0.22 | 1.39 | 0.51 | 0.28 | -1.06 | 1.75 | 1.18 |
| 2018 | 0.23 | 1.92 | 1.08 | 1.46 | -0.01 | 1.60 | 1.02 |
| 2019 | -0.54 | 1.52 | 0.87 | 0.85 | -0.32 | 0.72 | 0.26 |
| 2020 | 0.12 | 0.70 | 0.30 | 0.20 | -0.47 | 0.96 | 0.60 |
| 2021 | 0.95 | 1.90 | 1.30 | 2.06 | 1.16 | 0.92 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.84

- Top 1% of name-days: -7% of the gross P&L (21% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.60% against 1.58%).
- Against the market: long side 0.83% a year (Sharpe 0.50), short side 0.75% (Sharpe 0.42; positive = its names lagged the market); long share 52%. Raw: long 8.69%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.49% | 0.62 | 0.17 |
| mid | 19% | 0.30% | 0.26 | 0.37 |
| high | 50% | 0.80% | 0.63 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALLK@2018-07-19 | ALLK | 0.083% | 5.3% | 610 |
| AMC@2013-12-18 | AMC | -0.082% | -5.2% | 1491 |
| SSW@2005-08-09 | ATCO | 0.065% | 4.1% | 2517 |
| AER@2006-11-21 | AER | -0.059% | -3.7% | 2517 |
| RIG@2004-01-02 | RIG | 0.055% | 3.5% | 1950 |
| GERN@2004-01-02 | GERN | 0.050% | 3.2% | 81 |
| CNQ@2004-01-02 | CNQ | -0.048% | -3.1% | 2517 |
| SA@2004-04-20 | SA | 0.048% | 3.1% | 2392 |
| ESV@2004-01-02 |  | 0.048% | 3.0% | 1658 |
| CSIQ@2006-11-09 | CSIQ | 0.046% | 2.9% | 2142 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00533 | 110.5% | 0.5895% | 3.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00497 | 95.2% | -0.4737% | -3.0% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00641 | 57.2% | -0.3670% | -2.3% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00553 | -62.9% | 0.3482% | 2.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00420 | -81.2% | 0.3413% | 2.2% | yes |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00285 | 109.7% | -0.3124% | -2.0% |  |
| 2016-05-20 | IOC@2004-09-08 | IOC | 0.00737 | 37.7% | 0.2774% | 1.8% |  |
| 2020-07-24 | SAM@2004-01-02 | SAM | -0.00982 | 25.7% | -0.2519% | -1.6% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.00603 | 41.2% | -0.2481% | -1.6% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | -0.00427 | 57.8% | -0.2473% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: -17% of the gross P&L (27% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.47% against 1.36%).
- Against the market: long side 0.95% a year (Sharpe 0.51), short side 0.41% (Sharpe 0.19; positive = its names lagged the market); long share 70%. Raw: long 8.47%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.52% | 0.57 | 0.17 |
| mid | 10% | 0.13% | 0.09 | 0.37 |
| high | 52% | 0.70% | 0.45 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.122% | -9.0% | 1491 |
| MYOK@2015-10-29 |  | -0.114% | -8.4% | 782 |
| TCK@2006-06-29 | TECK | -0.083% | -6.1% | 2419 |
| AER@2006-11-21 | AER | -0.067% | -4.9% | 2502 |
| SSW@2005-08-09 | ATCO | 0.066% | 4.9% | 2502 |
| SA@2004-04-20 | SA | 0.062% | 4.6% | 2377 |
| PANL@2004-01-02 | OLED | 0.061% | 4.5% | 2502 |
| PVG@2012-01-12 | PVG | 0.061% | 4.5% | 1392 |
| BLDP@2004-01-02 | BLDP | -0.059% | -4.4% | 510 |
| MEOH@2004-01-02 | MEOH | -0.059% | -4.4% | 2502 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-11 | MYOK@2015-10-29 | MYOK | -0.01205 | 58.6% | -0.7066% | -5.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00690 | 95.2% | -0.6570% | -4.9% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.01643 | 36.0% | -0.5909% | -4.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00451 | 92.6% | -0.4174% | -3.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00368 | 110.5% | 0.4065% | 3.0% |  |
| 2020-05-29 | CGC@2018-05-24 | CGC | -0.01617 | -20.0% | 0.3238% | 2.4% |  |
| 2016-05-20 | IOC@2004-09-08 | IOC | 0.00838 | 37.7% | 0.3157% | 2.3% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00506 | -62.2% | -0.3146% | -2.3% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00275 | 108.3% | -0.2978% | -2.2% |  |
| 2019-02-28 | HZNP@2011-07-28 | HZNP | 0.00887 | 32.8% | 0.2908% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.07 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **55,064**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
