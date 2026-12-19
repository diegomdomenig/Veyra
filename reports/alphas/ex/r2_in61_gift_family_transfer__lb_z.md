# r2_in61_gift_family_transfer__lb_z

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account named as a trust, GRAT, annuity, family member, LLC or partnership dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = LB(val) (ln(1 + bps of the market cap at E - 1), capped at ln 51) per owner, score DEC(x, 120); winsorised z transform.

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.42 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.48 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 526% / 29% / 158% |
| rank IC (1 session ahead), mean | -0.0059 |
| IC information ratio, annualised | -1.25 |
| IC t-stat (Newey-West, 10 lags) | -4.13 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0017 / -0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.33% / -0.43% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.48 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.27 | 0.26 |
| residual Sharpe after momentum and reversal | 0.42 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.52 |
| rank IC x 100 | -0.59 | -0.30 |
| IC t-stat | -4.13 | -2.66 |
| P&L t-stat, gross, unsmoothed | 0.85 | 0.80 |
| Sharpe, gross, best-net half-life | 0.48 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.42** | 0.08 | -0.00 | 0.04 |
| unsmoothed (h0) | 0.27 | 0.18 | 0.09 | 0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | 0.10 | 0.02 | -0.06 | 0.00 | 0.18 | 0.02 | 0.16 | 0.05 | -0.12 | -0.13 | -0.10 | -0.14 | 0.12 | 0.07 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.27 | -0.16% | 0.53% | 4.2% |
| 2 | -0.02 | 0.28 | -0.04% | 0.43% | 3.4% |
| 5 | -0.02 | 0.26 | -0.05% | 0.39% | 3.1% |
| 10 | -0.01 | 0.26 | -0.03% | 0.36% | 2.9% |
| 20 | 0.07 | 0.34 | 0.14% | 0.33% | 2.6% |
| 40 | 0.18 | 0.45 | 0.35% | 0.29% | 2.3% |
| 60 | 0.20 | 0.48 | 0.38% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.59 | -0.59 | -0.59 | -0.61 | -0.61 | -0.62 | -0.62 | -0.63 | -0.64 | -0.62 | -0.60 | -0.60 | -0.58 | -0.60 | -0.60 | -0.61 | -0.62 | -0.63 | -0.64 | -0.68 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.13 | -0.22 | 0.38 | -0.02 | 0.13 | -0.22 |
| 2013 | -0.64 | -0.06 | -0.39 | -0.45 | -0.81 | -0.06 | -0.39 |
| 2014 | -1.25 | -0.28 | -0.60 | 0.37 | -0.05 | -0.28 | -0.60 |
| 2015 | -0.77 | 0.40 | 0.14 | 0.43 | 0.08 | 0.40 | 0.14 |
| 2016 | -0.17 | 1.06 | 0.75 | -0.24 | -0.60 | 1.06 | 0.75 |
| 2017 | -0.73 | 0.69 | 0.37 | 1.04 | 0.66 | 0.69 | 0.37 |
| 2018 | -0.51 | -0.97 | -1.22 | -0.62 | -0.92 | -0.97 | -1.22 |
| 2019 | -0.53 | 0.64 | 0.38 | -0.97 | -1.29 | 0.64 | 0.38 |
| 2020 | -0.87 | 2.54 | 2.30 | 2.66 | 2.35 | 2.54 | 2.30 |
| 2021 | -0.38 | -0.14 | -0.40 | -0.31 | -0.61 | -0.14 | -0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: 526% of the gross P&L (29% of the absolute contributions); top 10 names: 158%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.89% against 0.91%).
- Against the market: long side 1.33% a year (Sharpe 0.63), short side -0.43% (Sharpe -0.43; positive = its names lagged the market); long share 147%. Raw: long 9.20%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.23% | 0.21 | 0.25 |
| mid | -23% | -0.21% | -0.15 | 0.31 |
| high | 98% | 0.89% | 0.63 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.303% | 33.5% | 989 |
| NVDA@2004-01-02 | NVDA | 0.207% | 22.8% | 2517 |
| ACAD@2004-05-27 | ACAD | 0.185% | 20.5% | 2245 |
| FTSV@2018-06-28 |  | 0.155% | 17.1% | 62 |
| MNK@2013-07-01 | MNK | -0.154% | -17.1% | 1302 |
| ORLY@2004-01-02 | ORLY | 0.152% | 16.7% | 2517 |
| FB@2012-05-18 | FB | 0.151% | 16.6% | 2162 |
| TSS@2004-01-02 |  | 0.148% | 16.4% | 1949 |
| TWLO@2016-06-23 | TWLO | 0.144% | 15.9% | 1133 |
| W@2014-10-02 | W | 0.137% | 15.2% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.01550 | 61.9% | 0.9595% | 10.6% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00760 | 79.9% | 0.6078% | 6.7% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.00873 | 53.6% | 0.4681% | 5.2% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.01162 | -38.1% | -0.4426% | -4.9% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00636 | 65.4% | 0.4157% | 4.6% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | 0.00944 | 42.4% | 0.4009% | 4.4% |  |
| 2018-11-08 | DMN@2004-01-02 | PYX | 0.01424 | -27.7% | -0.3950% | -4.4% |  |
| 2021-11-05 | BIGC@2020-08-05 | BIGC | 0.01294 | 28.3% | 0.3659% | 4.0% |  |
| 2016-01-19 | FTK@2005-07-27 | FTK | 0.01479 | -24.7% | -0.3651% | -4.0% |  |
| 2021-11-05 | BLUE@2013-06-19 | BLUE | 0.00752 | -47.8% | -0.3598% | -4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 922% of the gross P&L (37% of the absolute contributions); top 10 names: 168%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.71% against 0.62%).
- Against the market: long side 0.79% a year (Sharpe 0.31), short side -0.17% (Sharpe -0.14; positive = its names lagged the market); long share 127%. Raw: long 8.65%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.10% | 0.07 | 0.25 |
| mid | -35% | -0.22% | -0.14 | 0.30 |
| high | 119% | 0.74% | 0.42 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.212% | 34.4% | 2517 |
| MNK@2013-07-01 | MNK | -0.212% | -34.3% | 1302 |
| ACAD@2004-05-27 | ACAD | 0.212% | 34.3% | 2245 |
| FB@2012-05-18 | FB | 0.197% | 31.9% | 2162 |
| TWLO@2016-06-23 | TWLO | 0.170% | 27.6% | 1133 |
| ANET@2014-06-06 | ANET | 0.164% | 26.6% | 1660 |
| GLUU@2007-03-22 |  | 0.150% | 24.3% | 880 |
| ARIA@2004-01-02 |  | -0.149% | -24.1% | 1257 |
| LTD@2004-01-02 |  | 0.146% | 23.6% | 2433 |
| ENPH@2012-03-30 | ENPH | 0.144% | 23.4% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.01732 | 53.6% | 0.9288% | 15.1% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.01307 | -66.0% | -0.8626% | -14.0% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.02104 | -38.1% | -0.8012% | -13.0% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.01359 | -44.4% | -0.6038% | -9.8% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00953 | 61.9% | 0.5902% | 9.6% |  |
| 2017-10-23 | AIMT@2015-08-06 | AIMT | 0.01975 | 28.4% | 0.5604% | 9.1% |  |
| 2012-10-01 | CRDN@2004-01-02 | CRDN | 0.01285 | 43.1% | 0.5544% | 9.0% |  |
| 2015-07-23 | FTK@2005-07-27 | FTK | 0.01416 | 37.9% | 0.5371% | 8.7% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | 0.01314 | -40.7% | -0.5342% | -8.7% |  |
| 2019-08-07 | COUP@2014-03-07 | QUOT | 0.01830 | -28.4% | -0.5193% | -8.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.49 | -0.56 | -0.53 |

## Trials

Trials in this window, every evaluation counted: **85,220**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
