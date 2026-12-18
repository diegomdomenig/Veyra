# r2_fl78_lockup_predrift__fo90_b7

FL78 follow-on lock-up (adapted to members): -1 on the 10 sessions before X' = the offering's known date + 90 calendar days, for equity offerings (424B7 resale by selling holders only; a 424B5 only with dollar volume on its known session or the next >= 2 x its median of the 58 sessions ending 6 before), first per security in 5 sessions; others 0, sessions with no live name NaN.

Family FL, catalogue idea FL78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.46 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.42 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -63% / 54% / 74% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.56 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.1099 / -1.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / 1.23% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.55.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.45 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.06 | 0.13 |
| residual Sharpe after momentum and reversal | 0.46 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.43 |
| rank IC x 100 | -0.12 | 0.09 |
| IC t-stat | -0.56 | 0.50 |
| P&L t-stat, gross, unsmoothed | 0.17 | 0.40 |
| Sharpe, gross, best-net half-life | 0.37 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.22 |
| best-net half-life | 60 | 5 |
| style R² | 0.07 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.44 | **0.46** | -0.11 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.06 | 0.02 | -0.08 | 0.14 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | -0.10 | -0.00 | 0.03 | -0.13 | -0.14 | 0.11 | -0.10 | 0.01 | 0.11 | 0.02 | 0.07 | 0.01 | -0.11 | 0.07 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.06 | -3.33% | 3.55% | 28.2% |
| 2 | -0.02 | 0.34 | -0.12% | 2.35% | 18.6% |
| 5 | 0.15 | 0.44 | 0.93% | 1.60% | 12.7% |
| 10 | 0.15 | 0.40 | 0.76% | 1.09% | 8.7% |
| 20 | 0.12 | 0.34 | 0.54% | 0.74% | 5.9% |
| 40 | 0.17 | 0.37 | 0.64% | 0.53% | 4.2% |
| 60 | 0.18 | 0.37 | 0.63% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.10 | -0.08 | -0.19 | 0.06 | 0.18 | 0.17 | 0.20 | 0.18 | -0.08 | -0.06 | -0.03 | 0.01 | 0.17 | 0.20 | 0.23 | 0.15 | -0.02 | -0.15 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 1.12 | 0.83 | 0.22 | -0.32 | 2.08 | 1.83 |
| 2013 | -0.15 | -0.40 | -0.68 | -1.54 | -2.03 | 0.14 | -0.15 |
| 2014 | -0.55 | -0.77 | -1.10 | -0.80 | -1.31 | -0.40 | -0.60 |
| 2015 | 0.52 | 0.02 | -0.30 | 1.68 | 1.12 | 0.71 | 0.51 |
| 2016 | 0.25 | 1.64 | 1.31 | 2.21 | 1.64 | 0.43 | 0.23 |
| 2017 | -0.04 | -0.42 | -0.75 | 0.09 | -0.35 | 0.29 | 0.08 |
| 2018 | 0.42 | 1.23 | 0.89 | 2.05 | 1.44 | -0.55 | -0.80 |
| 2019 | 0.04 | -0.68 | -0.95 | -1.61 | -2.02 | -0.37 | -0.57 |
| 2020 | -0.46 | 1.89 | 1.67 | -0.03 | -0.38 | 0.33 | 0.18 |
| 2021 | -1.10 | 0.47 | 0.18 | -0.57 | -1.08 | 1.34 | 1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.44

- Top 1% of name-days: -63% of the gross P&L (54% of the absolute contributions); top 10 names: 74%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 2.60% against 2.77%).
- Against the market: long side -0.55% a year (Sharpe -0.20), short side 3.34% (Sharpe 0.48; positive = its names lagged the market); long share -20%. Raw: long 6.99%, short -4.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 2.24% | 0.65 | 0.25 |
| mid | -9% | -0.25% | -0.05 | 0.38 |
| high | 28% | 0.78% | 0.19 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AER@2006-11-21 | AER | 0.898% | 32.4% | 2497 |
| MYCC@2013-09-20 |  | 0.593% | 21.4% | 568 |
| XON@2013-08-08 |  | -0.461% | -16.6% | 1343 |
| PINC@2013-09-26 | PINC | 0.410% | 14.8% | 1775 |
| OIS@2004-01-02 | OIS | -0.374% | -13.5% | 2064 |
| SNTA@2007-02-06 | MDGL | 0.356% | 12.8% | 1310 |
| DISCA@2005-07-21 | DISCA | 0.324% | 11.7% | 2497 |
| LBRT@2018-01-12 | LBRT | 0.319% | 11.5% | 314 |
| DVN@2004-01-02 | DVN | -0.317% | -11.4% | 2497 |
| ENDP@2004-01-02 | ENDP | 0.314% | 11.3% | 1937 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-15 | OPK@2007-06-13 | OPK | -0.26101 | 12.6% | -3.2776% | -11.8% |  |
| 2020-03-17 | D@2004-01-02 | D | -0.16093 | 17.2% | -2.7731% | -10.0% |  |
| 2020-03-12 | AER@2006-11-21 | AER | -0.08189 | -32.9% | 2.6975% | 9.7% |  |
| 2020-03-23 | D@2004-01-02 | D | -0.22787 | -11.6% | 2.6543% | 9.6% |  |
| 2020-03-24 | D@2004-01-02 | D | -0.22957 | 10.6% | -2.4275% | -8.8% |  |
| 2012-09-20 | IHS@2005-11-11 | IHS | -0.13260 | -17.8% | 2.3563% | 8.5% |  |
| 2012-04-11 | JAZZ@2007-06-01 | JAZZ | -0.44395 | -5.0% | 2.2252% | 8.0% |  |
| 2013-10-08 | CLNE@2007-05-25 | CLNE | -0.17886 | -12.4% | 2.2168% | 8.0% |  |
| 2017-08-02 | LNTH@2015-06-25 | LNTH | -0.12977 | -16.9% | 2.1917% | 7.9% |  |
| 2020-03-19 | D@2004-01-02 | D | -0.20061 | -10.5% | 2.1020% | 7.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: -633% of the gross P&L (56% of the absolute contributions); top 10 names: -108%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.32% against 0.46%).
- Against the market: long side -0.60% a year (Sharpe -0.17), short side 1.07% (Sharpe 0.12; positive = its names lagged the market); long share -126%. Raw: long 5.89%, short -5.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 485% | 2.21% | 0.49 | 0.24 |
| mid | -366% | -1.67% | -0.27 | 0.34 |
| high | -19% | -0.09% | -0.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MYCC@2013-09-20 |  | 1.055% | 231.1% | 523 |
| OPK@2007-06-13 | OPK | -0.845% | -185.1% | 1203 |
| D@2004-01-02 | D | 0.767% | 168.0% | 2289 |
| PETQ@2017-07-21 | PETQ | 0.682% | 149.4% | 767 |
| CFX@2008-05-08 | CFX | -0.633% | -138.5% | 2289 |
| XON@2013-08-08 |  | -0.569% | -124.6% | 1227 |
| ABY@2014-06-13 | AY | 0.536% | 117.4% | 1525 |
| BHVN@2017-05-04 | BHVN | -0.505% | -110.7% | 853 |
| YETI@2018-10-25 | YETI | -0.497% | -108.8% | 506 |
| RARE@2014-01-31 | RARE | -0.486% | -106.5% | 1593 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-17 | D@2004-01-02 | D | -0.30623 | 17.2% | -5.2770% | -115.7% |  |
| 2017-03-15 | NPTN@2011-02-02 | NPTN | -0.28955 | 18.2% | -5.2677% | -115.5% |  |
| 2013-10-15 | OPK@2007-06-13 | OPK | -0.34710 | 12.6% | -4.3586% | -95.6% |  |
| 2019-05-07 | SEDG@2015-03-26 | SEDG | -0.18005 | 22.7% | -4.0868% | -89.6% |  |
| 2020-03-16 | D@2004-01-02 | D | -0.31002 | -12.3% | 3.8173% | 83.7% |  |
| 2016-01-13 | MYCC@2013-09-20 | MYCC | -0.37258 | -10.1% | 3.7591% | 82.4% |  |
| 2016-11-09 | RARE@2014-01-31 | RARE | -0.20077 | 17.2% | -3.4627% | -75.9% |  |
| 2020-03-23 | D@2004-01-02 | D | -0.28582 | -11.6% | 3.3294% | 73.0% |  |
| 2018-12-18 | PETQ@2017-07-21 | PETQ | -0.27399 | -12.1% | 3.3275% | 73.0% |  |
| 2020-03-19 | D@2004-01-02 | D | -0.29907 | -10.5% | 3.1338% | 68.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.07 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **69,064**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
