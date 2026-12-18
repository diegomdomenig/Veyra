# r2_ow1_skill_trade_follow__dv

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); trades over 63 sessions of dollar volume (variant d).

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.05** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.09 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.08 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -562% / 15% / -189% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.97 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.90 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.06% / -0.06% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | -0.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.05 | -0.20 |
| residual Sharpe after momentum and reversal | 0.09 | -0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | -0.17 |
| rank IC x 100 | 0.09 | 0.05 |
| IC t-stat | 1.97 | 1.06 |
| P&L t-stat, gross, unsmoothed | 0.16 | -0.64 |
| Sharpe, gross, best-net half-life | -0.07 | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 | -0.73 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.05 | **0.09** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.05 | 0.09 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.05 | -0.02 | -0.02 | 0.01 | -0.03 | 0.03 | -0.00 | -0.03 | -0.01 | -0.01 | 0.03 | 0.05 | -0.01 | -0.02 | 0.01 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | 0.05 | -1.06% | 0.86% | 6.9% |
| 2 | -0.74 | 0.00 | -0.87% | 0.63% | 5.0% |
| 5 | -0.69 | -0.03 | -0.82% | 0.53% | 4.2% |
| 10 | -0.69 | -0.08 | -0.82% | 0.47% | 3.8% |
| 20 | -0.68 | -0.11 | -0.81% | 0.42% | 3.3% |
| 40 | -0.61 | -0.10 | -0.74% | 0.37% | 2.9% |
| 60 | -0.56 | -0.07 | -0.69% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | 0.09 | 0.10 | 0.09 | 0.10 | 0.10 | 0.11 | 0.10 | 0.10 | 0.09 | 0.08 | 0.09 | 0.08 | 0.06 | 0.06 | 0.05 | 0.04 | 0.06 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -0.27 | -1.44 | -0.27 | -1.44 | -0.45 | -1.01 |
| 2013 | 0.14 | 1.67 | 0.53 | 1.67 | 0.53 | 1.43 | 0.89 |
| 2014 | 0.31 | 1.00 | -0.17 | 1.00 | -0.17 | 0.38 | -0.24 |
| 2015 | 0.10 | -0.94 | -1.92 | -0.94 | -1.92 | -0.14 | -0.64 |
| 2016 | -0.02 | -1.03 | -2.03 | -1.03 | -2.03 | 0.63 | 0.13 |
| 2017 | -0.17 | -1.48 | -2.42 | -1.48 | -2.42 | -1.15 | -1.66 |
| 2018 | 0.15 | 0.89 | -0.07 | 0.89 | -0.07 | -0.04 | -0.53 |
| 2019 | 0.05 | -0.74 | -1.60 | -0.74 | -1.60 | -0.22 | -0.67 |
| 2020 | 0.14 | 0.51 | -0.24 | 0.51 | -0.24 | -0.64 | -1.06 |
| 2021 | 0.41 | 1.05 | 0.20 | 1.05 | 0.20 | -0.12 | -0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.05

- Top 1% of name-days: -562% of the gross P&L (15% of the absolute contributions); top 10 names: -189%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.09% against 0.06%).
- Against the market: long side 0.15% a year (Sharpe 0.16), short side -0.10% (Sharpe -0.11; positive = its names lagged the market); long share 316%. Raw: long 8.01%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -472% | -0.27% | -0.31 | 0.41 |
| mid | 542% | 0.31% | 0.42 | 0.34 |
| high | 30% | 0.02% | 0.03 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALLK@2018-07-19 | ALLK | 0.053% | 92.8% | 610 |
| INSM@2004-01-02 | INSM | 0.052% | 91.9% | 2055 |
| GPAC@2015-10-29 | PRPL | -0.038% | -67.5% | 442 |
| BTE@2006-03-27 | BTE | -0.038% | -67.0% | 984 |
| NNBR@2004-02-06 | NNBR | 0.037% | 65.6% | 1153 |
| PRTA@2012-12-21 | PRTA | -0.035% | -62.2% | 1911 |
| SNHY@2004-01-02 | HLIO | -0.035% | -61.9% | 2517 |
| LJPC@2004-01-02 | LJPC | -0.034% | -60.7% | 652 |
| CNQ@2004-01-02 | CNQ | -0.034% | -60.3% | 2517 |
| HCM@2004-01-02 | WAC | -0.034% | -59.4% | 1110 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00218 | 130.4% | -0.2838% | -50.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00230 | 110.5% | 0.2546% | 45.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00121 | 172.2% | -0.2076% | -36.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00229 | -89.9% | 0.2058% | 36.4% | yes |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00208 | 92.5% | -0.1927% | -34.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00160 | 119.6% | 0.1916% | 33.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00218 | 85.3% | 0.1862% | 32.9% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00217 | 84.2% | -0.1830% | -32.3% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.00239 | -75.5% | -0.1806% | -31.9% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00216 | -82.8% | -0.1788% | -31.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.18 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **15,906**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
