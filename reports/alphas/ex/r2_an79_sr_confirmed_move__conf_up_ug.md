# r2_an79_sr_confirmed_move__conf_up_ug

Confirmed up moves only (conf >= 2, x = min(conf, 5) / 2), DECAY 42, against every other universe name at 0 (ungated z).

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.68 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.78 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 153% / 22% / 39% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.54 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0024 / -0.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.06 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 1.04% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.48% / 0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.61 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.32 | 0.21 |
| residual Sharpe after momentum and reversal | 0.68 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.63 |
| rank IC x 100 | -0.10 | -0.11 |
| IC t-stat | -0.54 | -0.68 |
| P&L t-stat, gross, unsmoothed | 1.06 | 0.70 |
| Sharpe, gross, best-net half-life | 0.75 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.43 |
| best-net half-life | 40 | 40 |
| style R² | 0.37 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.75 | **0.68** | 0.28 | -0.01 | 0.35 |
| unsmoothed (h0) | 0.32 | 0.25 | 0.20 | -0.05 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | -0.01 | 0.08 | -0.01 | -0.05 | 0.53 | -0.00 | 0.30 | 0.13 | -0.32 | -0.27 | -0.23 | -0.21 | 0.21 | 0.37 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.32 | -0.35% | 0.87% | 6.9% |
| 2 | -0.02 | 0.37 | -0.04% | 0.67% | 5.3% |
| 5 | 0.08 | 0.43 | 0.18% | 0.57% | 4.5% |
| 10 | 0.23 | 0.55 | 0.49% | 0.50% | 4.0% |
| 20 | 0.43 | 0.72 | 0.94% | 0.42% | 3.4% |
| 40 | 0.48 | 0.75 | 1.04% | 0.35% | 2.8% |
| 60 | 0.48 | 0.73 | 1.02% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.14 | -0.13 | -0.16 | -0.13 | -0.10 | -0.09 | -0.05 | -0.06 | -0.10 | -0.08 | -0.04 | -0.01 | -0.05 | -0.08 | -0.08 | -0.04 | -0.08 | -0.11 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 1.22 | 0.90 | 0.92 | 0.29 | 1.22 | 0.90 |
| 2013 | 0.54 | 0.54 | 0.16 | 0.95 | 0.25 | 0.54 | 0.16 |
| 2014 | -0.04 | 1.09 | 0.73 | 0.71 | 0.20 | 1.09 | 0.73 |
| 2015 | 0.70 | 2.50 | 2.23 | 2.15 | 1.75 | 2.50 | 2.23 |
| 2016 | 1.01 | -0.26 | -0.57 | -1.12 | -1.57 | -0.26 | -0.57 |
| 2017 | -1.58 | -0.39 | -0.55 | -0.13 | -0.23 | -0.39 | -0.55 |
| 2018 | -0.52 | 2.04 | 1.77 | 1.68 | 1.09 | 2.04 | 1.77 |
| 2019 | -1.01 | -0.13 | -0.38 | -1.01 | -1.61 | -0.13 | -0.38 |
| 2020 | -0.74 | 0.28 | 0.02 | -0.34 | -0.75 | 0.28 | 0.02 |
| 2021 | 0.15 | 0.99 | 0.76 | 0.22 | -0.27 | 0.99 | 0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.75

- Top 1% of name-days: 153% of the gross P&L (22% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.64% against 1.63%).
- Against the market: long side 1.48% a year (Sharpe 0.57), short side 0.13% (Sharpe 0.10; positive = its names lagged the market); long share 92%. Raw: long 8.86%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.05% | 0.07 | 0.15 |
| mid | 19% | 0.31% | 0.27 | 0.26 |
| high | 78% | 1.27% | 0.69 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SAGE@2014-07-18 | SAGE | 0.118% | 7.2% | 1468 |
| ONCE@2015-01-30 |  | 0.095% | 5.9% | 839 |
| NVDA@2004-01-02 | NVDA | 0.086% | 5.3% | 2366 |
| AVII@2004-01-02 | SRPT | -0.076% | -4.7% | 2177 |
| HA@2004-01-02 | HA | 0.074% | 4.6% | 2219 |
| TWTR@2013-11-07 | TWTR | 0.070% | 4.3% | 1652 |
| TSLA@2010-06-29 | TSLA | 0.069% | 4.2% | 2366 |
| TTD@2016-09-21 | TTD | 0.068% | 4.2% | 1039 |
| AMAT@2004-01-02 | AMAT | 0.064% | 3.9% | 2366 |
| SQ@2015-11-19 | SQ | 0.064% | 3.9% | 1133 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.01346 | 70.0% | 0.9425% | 5.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00649 | 120.1% | 0.7790% | 4.8% |  |
| 2016-02-08 | W@2014-10-02 | W | 0.01992 | -15.7% | -0.3128% | -1.9% |  |
| 2017-12-11 | OSTK@2004-01-02 | OSTK | 0.01330 | 22.0% | 0.2929% | 1.8% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00365 | -74.4% | -0.2712% | -1.7% |  |
| 2017-11-27 | SQ@2015-11-19 | SQ | 0.01611 | -16.0% | -0.2585% | -1.6% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.00381 | 67.1% | 0.2560% | 1.6% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00390 | -64.0% | -0.2499% | -1.5% |  |
| 2016-02-24 | FSLR@2006-11-17 | FSLR | 0.01906 | 12.4% | 0.2363% | 1.5% |  |
| 2015-05-01 | LNKD@2011-05-19 | LNKD | 0.01257 | -18.6% | -0.2338% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: 690% of the gross P&L (30% of the absolute contributions); top 10 names: 75%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.76% against 0.71%).
- Against the market: long side 0.73% a year (Sharpe 0.26), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 105%. Raw: long 8.46%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.05% | -0.06 | 0.13 |
| mid | -10% | -0.07% | -0.06 | 0.21 |
| high | 117% | 0.83% | 0.49 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.231% | -32.5% | 1752 |
| SAGE@2014-07-18 | SAGE | 0.116% | 16.3% | 1198 |
| CONN@2004-01-02 | CONN | 0.105% | 14.7% | 1394 |
| TSLA@2010-06-29 | TSLA | 0.092% | 13.0% | 1941 |
| X@2004-01-02 | X | 0.089% | 12.5% | 1941 |
| HA@2004-01-02 | HA | 0.081% | 11.4% | 1794 |
| OSTK@2004-01-02 | OSTK | 0.081% | 11.4% | 1822 |
| ET@2004-01-02 |  | 0.071% | 10.0% | 1648 |
| FTCH@2018-09-21 | FTCH | 0.067% | 9.4% | 568 |
| NVAX@2004-01-02 | NVAX | 0.065% | 9.1% | 748 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.01208 | 70.0% | 0.8462% | 11.9% |  |
| 2018-10-18 | ECYT@2011-02-04 | ECYT | 0.01142 | 50.4% | 0.5752% | 8.1% |  |
| 2013-12-02 | CNI@2004-01-02 | CNI | 0.01016 | -48.6% | -0.4945% | -7.0% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00847 | 48.1% | 0.4077% | 5.7% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.01071 | -38.1% | -0.4076% | -5.7% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.00888 | 45.5% | 0.4042% | 5.7% |  |
| 2013-10-09 | LRN@2007-12-13 | LRN | 0.00860 | -38.4% | -0.3306% | -4.7% |  |
| 2012-04-18 | HLEX@2004-01-02 | CHSI | 0.00933 | 34.1% | 0.3184% | 4.5% |  |
| 2013-01-02 | ZIP@2011-04-14 | ZIP | 0.00658 | 47.8% | 0.3145% | 4.4% |  |
| 2015-02-23 | VRX@2004-01-02 | VRX | 0.02103 | 14.7% | 0.3093% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.24 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **94,691**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
