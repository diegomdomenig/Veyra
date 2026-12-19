# r2_an34_pt_against_price__nopt_up

No-old-target raise-after-fall leg (pt_dir > 0, own63 <= -0.10) against every other universe name at 0 (ungated z), DECAY 42.

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.53 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 228% / 23% / 13% |
| rank IC (1 session ahead), mean | 0.0062 |
| IC information ratio, annualised | 0.90 |
| IC t-stat (Newey-West, 10 lags) | 2.55 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.60% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.37 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.02 | -0.07 |
| residual Sharpe after momentum and reversal | 0.53 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.31 |
| rank IC x 100 | 0.62 | 0.26 |
| IC t-stat | 2.55 | 1.40 |
| P&L t-stat, gross, unsmoothed | 0.07 | -0.25 |
| Sharpe, gross, best-net half-life | 0.44 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.53** | -0.12 | 0.02 | 0.08 |
| unsmoothed (h0) | 0.02 | 0.06 | -0.11 | 0.03 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.03 | -0.11 | 0.08 | -0.01 | 0.07 | -0.28 | -0.04 | -0.08 | -0.07 | 0.01 | 0.07 | 0.06 | 0.07 | -0.00 | 0.10 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.02 | -1.08% | 0.96% | 7.6% |
| 2 | -0.31 | 0.01 | -0.85% | 0.71% | 5.6% |
| 5 | -0.17 | 0.12 | -0.46% | 0.59% | 4.7% |
| 10 | -0.16 | 0.11 | -0.42% | 0.52% | 4.1% |
| 20 | -0.12 | 0.15 | -0.28% | 0.42% | 3.3% |
| 40 | 0.04 | 0.31 | 0.08% | 0.34% | 2.7% |
| 60 | 0.16 | 0.44 | 0.30% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.62 | 0.66 | 0.61 | 0.63 | 0.67 | 0.69 | 0.64 | 0.61 | 0.62 | 0.61 | 0.62 | 0.58 | 0.62 | 0.71 | 0.65 | 0.67 | 0.66 | 0.64 | 0.70 | 0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.30 | 0.19 | -0.12 | -0.28 | -0.85 | 0.19 | -0.12 |
| 2013 | 1.30 | -0.10 | -0.36 | -0.92 | -1.44 | -0.10 | -0.36 |
| 2014 | 0.45 | 0.14 | -0.13 | 0.72 | 0.18 | 0.14 | -0.13 |
| 2015 | 1.01 | -0.19 | -0.49 | 0.87 | 0.46 | -0.19 | -0.49 |
| 2016 | 0.01 | 0.92 | 0.60 | -0.40 | -0.64 | 0.92 | 0.60 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.15 | 0.84 | 0.57 | 0.66 | 0.19 | 0.84 | 0.57 |
| 2019 | -0.35 | 0.72 | 0.39 | -0.69 | -1.14 | 0.72 | 0.39 |
| 2020 | 0.42 | 0.45 | 0.11 | -0.53 | -1.02 | 0.45 | 0.11 |
| 2021 | 1.11 | 1.17 | 0.92 | 0.90 | 0.50 | 1.17 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: 228% of the gross P&L (23% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.77% against 0.84%).
- Against the market: long side 0.23% a year (Sharpe 0.09), short side 0.60% (Sharpe 0.34; positive = its names lagged the market); long share 28%. Raw: long 7.10%, short -6.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -59% | -0.50% | -0.39 | 0.19 |
| mid | 68% | 0.57% | 0.48 | 0.27 |
| high | 91% | 0.76% | 0.45 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCEI@2011-12-15 |  | -0.157% | -18.7% | 1588 |
| FB@2012-05-18 | FB | 0.143% | 17.0% | 1814 |
| RGNX@2015-09-17 | RGNX | 0.126% | 15.0% | 942 |
| VRX@2004-01-02 | BHC | 0.122% | 14.5% | 2169 |
| ITMN@2004-01-02 |  | 0.092% | 11.0% | 691 |
| AEGR@2010-10-22 | AEGR | -0.073% | -8.7% | 817 |
| CPE@2004-01-02 | CPE | -0.073% | -8.7% | 1052 |
| KERX@2004-01-02 | KERX | -0.072% | -8.5% | 729 |
| DVN@2004-01-02 | DVN | 0.071% | 8.4% | 2169 |
| TROX@2012-06-18 | TROX | -0.070% | -8.4% | 1279 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00499 | 170.8% | 0.8523% | 10.2% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.01879 | 29.6% | 0.5564% | 6.6% |  |
| 2014-07-09 | GIMO@2013-06-12 | GIMO | 0.01614 | -32.4% | -0.5229% | -6.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00436 | 114.4% | 0.4991% | 5.9% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | 0.00820 | 45.4% | 0.3720% | 4.4% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00489 | 74.3% | 0.3637% | 4.3% |  |
| 2014-06-18 | INSM@2004-01-02 | INSM | 0.00831 | 42.6% | 0.3545% | 4.2% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00490 | -72.0% | -0.3526% | -4.2% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00408 | 82.2% | 0.3357% | 4.0% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.00495 | 67.1% | 0.3319% | 4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: 4441% of the gross P&L (38% of the absolute contributions); top 10 names: -474%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.30% against 0.06%).
- Against the market: long side -0.50% a year (Sharpe -0.14), short side 0.54% (Sharpe 0.25; positive = its names lagged the market); long share -1172%. Raw: long 5.31%, short -5.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -953% | -0.53% | -0.33 | 0.15 |
| mid | 16% | 0.01% | 0.01 | 0.22 |
| high | 1037% | 0.58% | 0.29 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCRX@2004-01-02 | BCRX | -0.163% | -293.1% | 664 |
| TSLA@2010-06-29 | TSLA | 0.145% | 260.8% | 1721 |
| AEGR@2010-10-22 | AEGR | -0.139% | -251.1% | 649 |
| ATHN@2007-09-20 |  | 0.133% | 239.9% | 1087 |
| FANG@2012-10-12 | FANG | 0.127% | 229.4% | 1337 |
| TTPH@2013-03-20 | TTPH | -0.127% | -228.7% | 254 |
| AT@2010-07-23 | AT | -0.124% | -224.0% | 275 |
| MPCw@2011-06-23 | MPC | -0.111% | -200.2% | 1631 |
| BBG@2004-12-10 | HPR | -0.103% | -185.3% | 860 |
| RGNX@2015-09-17 | RGNX | 0.099% | 178.6% | 818 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.01469 | -71.0% | -1.0429% | -188.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.01011 | -89.9% | -0.9089% | -163.8% | yes |
| 2018-08-24 | HIBB@2004-01-02 | HIBB | 0.02542 | -30.2% | -0.7673% | -138.3% |  |
| 2013-04-05 | RIGL@2004-01-02 | RIGL | 0.01784 | -40.2% | -0.7177% | -129.4% |  |
| 2015-01-14 | RIMM@2004-01-02 | BBRY | 0.02216 | 29.7% | 0.6584% | 118.7% |  |
| 2016-01-14 | WMB@2004-01-02 | WMB | 0.01851 | 34.4% | 0.6366% | 114.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00984 | -64.1% | -0.6309% | -113.7% |  |
| 2019-04-05 | CYBX@2004-01-02 | LIVN | 0.02182 | -27.9% | -0.6082% | -109.6% |  |
| 2013-04-24 | VOCS@2005-12-07 | VOCS | 0.01587 | -37.1% | -0.5892% | -106.2% |  |
| 2014-06-18 | INSM@2004-01-02 | INSM | 0.01277 | 42.6% | 0.5446% | 98.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.84 | 0.73 | 0.70 |

## Trials

Trials in this window, every evaluation counted: **92,101**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
