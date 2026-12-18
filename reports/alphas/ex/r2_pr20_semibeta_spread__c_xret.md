# r2_pr20_semibeta_spread__c_xret

As __c, ⟂ [β, 252- and 21-session returns] (cross-sectional OLS).

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.18 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.36 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -30% / 13% / 41% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.36 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.56 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / 0.31% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.30 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.20 | 0.19 |
| residual Sharpe after momentum and reversal | 0.18 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.32 |
| rank IC x 100 | 0.16 | 0.18 |
| IC t-stat | 1.36 | 1.28 |
| P&L t-stat, gross, unsmoothed | 0.56 | 0.55 |
| Sharpe, gross, best-net half-life | 0.33 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.09 |
| best-net half-life | 40 | 40 |
| style R² | 0.49 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.33 | **0.18** | 0.09 | 0.07 | 0.05 |
| unsmoothed (h0) | 0.20 | -0.12 | 0.12 | 0.18 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | 0.20 | 0.13 | -0.10 | 0.16 | 0.19 | -0.13 | 0.60 | -0.18 | -0.26 | -0.23 | -0.21 | -0.22 | 0.36 | 0.49 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.20 | -0.92% | 1.14% | 9.0% |
| 2 | -0.18 | 0.19 | -0.41% | 0.59% | 4.7% |
| 5 | -0.11 | 0.20 | -0.24% | 0.45% | 3.6% |
| 10 | -0.05 | 0.23 | -0.11% | 0.38% | 3.0% |
| 20 | 0.02 | 0.29 | 0.04% | 0.34% | 2.7% |
| 40 | 0.07 | 0.33 | 0.15% | 0.31% | 2.5% |
| 60 | 0.06 | 0.32 | 0.14% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.17 | 0.18 | 0.17 | 0.15 | 0.17 | 0.16 | 0.15 | 0.15 | 0.15 | 0.15 | 0.16 | 0.17 | 0.18 | 0.16 | 0.15 | 0.15 | 0.15 | 0.16 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | -0.10 | -0.47 | 0.41 | -0.38 | -0.10 | -0.47 |
| 2013 | 0.35 | 1.23 | 0.84 | 1.14 | 0.23 | 1.23 | 0.84 |
| 2014 | -0.21 | -0.03 | -0.40 | -0.11 | -0.96 | -0.03 | -0.40 |
| 2015 | -0.02 | 0.77 | 0.39 | 0.78 | -0.04 | 0.77 | 0.39 |
| 2016 | -0.16 | -1.28 | -1.46 | -1.18 | -1.65 | -1.28 | -1.46 |
| 2017 | 0.94 | 2.21 | 1.90 | 1.43 | 0.61 | 2.21 | 1.90 |
| 2018 | -0.44 | -0.65 | -0.99 | -1.29 | -2.15 | -0.65 | -0.99 |
| 2019 | 0.31 | 1.16 | 0.81 | 0.41 | -0.33 | 1.16 | 0.81 |
| 2020 | 0.59 | 1.93 | 1.67 | 1.79 | 1.39 | 1.93 | 1.67 |
| 2021 | 0.06 | -0.33 | -0.49 | -0.61 | -1.11 | -0.33 | -0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.33

- Top 1% of name-days: -30% of the gross P&L (13% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.77% against 0.72%).
- Against the market: long side 0.41% a year (Sharpe 0.29), short side 0.31% (Sharpe 0.23; positive = its names lagged the market); long share 57%. Raw: long 8.27%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -32% | -0.23% | -0.20 | 0.36 |
| mid | 69% | 0.50% | 0.43 | 0.33 |
| high | 63% | 0.45% | 0.48 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | 0.043% | 6.0% | 1450 |
| SM@2004-01-02 | SM | 0.039% | 5.5% | 2307 |
| MOXC@2016-11-15 | MOXC | 0.039% | 5.4% | 85 |
| AMC@2013-12-18 | AMC | -0.038% | -5.3% | 1458 |
| SDRL@2010-04-15 | SDRL | 0.037% | 5.1% | 1151 |
| ENPH@2012-03-30 | ENPH | 0.037% | 5.1% | 989 |
| AMD@2004-01-02 | AMD | 0.036% | 5.0% | 1532 |
| SAGE@2014-07-18 | SAGE | 0.034% | 4.8% | 1523 |
| SHOP@2015-05-21 | SHOP | 0.034% | 4.7% | 1311 |
| WTW@2004-01-02 | WW | 0.033% | 4.6% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00184 | 199.7% | -0.3680% | -5.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00135 | 230.9% | 0.3111% | 4.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00390 | 68.6% | -0.2678% | -3.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00086 | 295.4% | 0.2545% | 3.5% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00285 | 61.9% | -0.1762% | -2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00083 | 193.5% | -0.1613% | -2.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00130 | 120.1% | -0.1564% | -2.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00161 | 95.2% | -0.1537% | -2.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00086 | 172.2% | -0.1478% | -2.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00141 | 98.0% | -0.1385% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: -23% of the gross P&L (13% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.49% against 0.46%).
- Against the market: long side 0.18% a year (Sharpe 0.12), short side 0.28% (Sharpe 0.21; positive = its names lagged the market); long share 39%. Raw: long 8.05%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -35% | -0.16% | -0.14 | 0.36 |
| mid | 66% | 0.31% | 0.27 | 0.34 |
| high | 68% | 0.32% | 0.32 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.045% | -9.7% | 1458 |
| OSTK@2004-01-02 | OSTK | -0.043% | -9.2% | 2181 |
| SM@2004-01-02 | SM | 0.039% | 8.5% | 2307 |
| GME@2004-01-02 | GME | -0.039% | -8.3% | 2285 |
| CPE@2004-01-02 | CPE | 0.038% | 8.2% | 1426 |
| MED@2004-01-02 | MED | -0.036% | -7.7% | 2517 |
| BOOT@2014-10-30 | BOOT | 0.035% | 7.5% | 1450 |
| AMHC@2004-01-02 | TVTY | 0.034% | 7.3% | 2517 |
| SIG@2004-11-16 | SIG | 0.033% | 7.2% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.031% | 6.8% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00142 | 199.7% | -0.2833% | -6.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00085 | 295.4% | 0.2509% | 5.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00299 | 68.6% | -0.2055% | -4.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00129 | 151.2% | 0.1956% | 4.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00104 | 168.1% | 0.1753% | 3.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00084 | 193.5% | -0.1618% | -3.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00150 | 98.0% | -0.1466% | -3.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1445% | 3.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00135 | 101.1% | 0.1367% | 2.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00142 | 95.2% | -0.1349% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.18 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **6,120**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
