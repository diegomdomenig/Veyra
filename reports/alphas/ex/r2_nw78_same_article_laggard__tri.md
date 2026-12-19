# r2_nw78_same_article_laggard__tri

As main on three-ticker articles (three universe companies): leader = largest |z|; each other member with |z_lead - z_i| >= 1.5 scores (z_lead - z_i) / 2 (variant b).

Family NW, catalogue idea NW78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.40 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.37 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 141% / 50% / 12% |
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.35 |
| IC t-stat (Newey-West, 10 lags) | -0.94 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0142 / 0.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.50 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -1.35 |
| annual return, net of 5 bps | -1.64% |
| daily turnover | 18.9% |
| cost-model cost a year | 6.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.92% / 1.96% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.45 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.16 | 0.25 |
| residual Sharpe after momentum and reversal | 0.40 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.44 |
| rank IC x 100 | -0.25 | -0.11 |
| IC t-stat | -0.94 | -0.62 |
| P&L t-stat, gross, unsmoothed | 0.50 | 0.73 |
| Sharpe, gross, best-net half-life | 0.24 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.13 |
| best-net half-life | 5 | 5 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.39 | **0.40** | -0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.16 | 0.15 | -0.00 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.04 | 0.02 | -0.01 | 0.04 | -0.08 | -0.01 | 0.05 | 0.02 | -0.03 | -0.02 | -0.01 | -0.04 | -0.02 | -0.00 | 0.02 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | 0.16 | -6.44% | 7.40% | 58.8% |
| 2 | -0.44 | 0.39 | -2.35% | 4.20% | 33.3% |
| 5 | -0.39 | 0.24 | -1.64% | 2.38% | 18.9% |
| 10 | -0.48 | 0.01 | -1.72% | 1.53% | 12.1% |
| 20 | -0.47 | -0.08 | -1.49% | 0.99% | 7.9% |
| 40 | -0.59 | -0.27 | -1.71% | 0.69% | 5.5% |
| 60 | -0.66 | -0.37 | -1.86% | 0.59% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.13 | -0.20 | 0.26 | -0.13 | -0.02 | -0.37 | -0.42 | -0.39 | -0.21 | 0.33 | 0.45 | -0.02 | -0.34 | -0.59 | -0.12 | -0.13 | 0.20 | -0.11 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.11 | -0.83 | 0.32 | -1.09 | -0.28 | -0.94 |
| 2013 | 0.49 | -0.25 | -1.26 | -0.68 | -2.17 | 0.32 | -0.41 |
| 2014 | 0.74 | 0.88 | -0.37 | 1.42 | 0.21 | 0.67 | -0.35 |
| 2015 | 0.38 | -0.31 | -0.99 | -1.31 | -2.07 | 0.51 | -0.08 |
| 2016 | -0.97 | -0.41 | -1.33 | -0.78 | -2.00 | -0.60 | -1.30 |
| 2017 | 0.56 | 1.67 | 0.93 | 0.99 | -0.09 | 1.09 | 0.32 |
| 2018 | -1.71 | -0.31 | -1.14 | 0.76 | -0.55 | -0.84 | -1.47 |
| 2019 | 0.04 | -0.07 | -0.92 | 0.50 | -0.74 | -0.54 | -1.13 |
| 2020 | -1.52 | 1.31 | 0.62 | 0.93 | -0.02 | 1.25 | 0.80 |
| 2021 | -0.66 | 0.76 | 0.05 | -0.07 | -0.97 | 0.44 | -0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.39

- Top 1% of name-days: 141% of the gross P&L (50% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.98% against 2.08%).
- Against the market: long side -0.71% a year (Sharpe -0.15), short side 2.82% (Sharpe 0.66; positive = its names lagged the market); long share -34%. Raw: long 6.61%, short -4.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.26% | -0.13 | 0.19 |
| mid | -21% | -0.44% | -0.16 | 0.20 |
| high | 134% | 2.78% | 0.55 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RENT@2004-01-02 |  | -0.605% | -29.1% | 320 |
| IMMU@2004-01-02 |  | 0.539% | 25.9% | 841 |
| TERP@2014-07-18 |  | -0.506% | -24.4% | 1170 |
| AAPL@2004-01-02 | AAPL | -0.443% | -21.3% | 2349 |
| VRX@2004-01-02 | BHC | 0.373% | 18.0% | 2349 |
| FL@2004-01-02 | FL | 0.320% | 15.4% | 2349 |
| AMC@2013-12-18 | AMC | 0.305% | 14.7% | 1392 |
| RCL@2004-01-02 | RCL | 0.288% | 13.9% | 2349 |
| DALw@2007-04-26 | DAL | -0.267% | -12.9% | 2349 |
| MGG@2004-01-02 | MGM | 0.252% | 12.1% | 2349 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-18 | FL@2004-01-02 | FL | -0.13892 | -27.9% | 3.8792% | 18.7% |  |
| 2015-08-25 | TERP@2014-07-18 | TERP | 0.26650 | -10.2% | -2.7291% | -13.2% |  |
| 2017-12-06 | IMMU@2004-01-02 | IMMU | 0.19485 | 13.0% | 2.5340% | 12.2% |  |
| 2020-06-11 | IBM@2004-01-02 | IBM | 0.26434 | -9.1% | -2.4140% | -11.6% |  |
| 2017-12-07 | IMMU@2004-01-02 | IMMU | 0.14307 | 16.2% | 2.3121% | 11.1% |  |
| 2015-08-11 | RENT@2004-01-02 | RENT | 0.13039 | -17.3% | -2.2511% | -10.9% |  |
| 2015-03-25 | KRFT@2012-10-02 | KRFT | 0.06189 | 35.6% | 2.2048% | 10.6% |  |
| 2020-03-12 | RCL@2004-01-02 | RCL | -0.06161 | -31.8% | 1.9579% | 9.4% |  |
| 2015-11-19 | VRX@2004-01-02 | VRX | 0.12084 | 15.7% | 1.8975% | 9.1% |  |
| 2013-10-11 | SAVE@2011-05-26 | SAVE | 0.12029 | 14.8% | 1.7836% | 8.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: 146% of the gross P&L (50% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 1.09% against 1.15%).
- Against the market: long side -1.92% a year (Sharpe -0.31), short side 3.05% (Sharpe 0.56; positive = its names lagged the market); long share -170%. Raw: long 4.52%, short -3.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -82% | -0.95% | -0.29 | 0.17 |
| mid | -21% | -0.24% | -0.07 | 0.16 |
| high | 203% | 2.34% | 0.38 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RENT@2004-01-02 |  | -1.245% | -107.9% | 257 |
| CGC@2018-05-24 | CGC | -0.682% | -59.1% | 502 |
| HE@2004-01-02 | HE | 0.629% | 54.6% | 1877 |
| CCL@2004-01-02 | CCL | 0.468% | 40.6% | 1877 |
| IMMU@2004-01-02 |  | 0.427% | 37.0% | 635 |
| RCL@2004-01-02 | RCL | 0.426% | 36.9% | 1877 |
| MGG@2004-01-02 | MGM | 0.398% | 34.5% | 1877 |
| FL@2004-01-02 | FL | 0.388% | 33.6% | 1877 |
| IRWD@2010-02-03 | IRWD | 0.340% | 29.5% | 1877 |
| VIA.B@2006-01-03 |  | -0.339% | -29.4% | 1470 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-11 | CGC@2018-05-24 | CGC | 0.32230 | -22.1% | -7.1169% | -61.8% |  |
| 2015-05-13 | RENT@2004-01-02 | RENT | -0.34064 | 20.8% | -7.0980% | -61.6% |  |
| 2014-12-04 | HE@2004-01-02 | HE | 0.39400 | 14.3% | 5.6326% | 48.9% |  |
| 2017-08-18 | FL@2004-01-02 | FL | -0.17287 | -27.9% | 4.8273% | 41.9% |  |
| 2020-03-12 | RCL@2004-01-02 | RCL | -0.12949 | -31.8% | 4.1150% | 35.7% |  |
| 2020-03-12 | CCL@2004-01-02 | CCL | -0.12957 | -31.2% | 4.0390% | 35.1% |  |
| 2015-08-06 | VIA.B@2006-01-03 | VIAB | 0.19628 | -14.2% | -2.7909% | -24.2% |  |
| 2016-11-01 | VRX@2004-01-02 | VRX | 0.07982 | 33.7% | 2.6933% | 23.4% |  |
| 2017-12-06 | IMMU@2004-01-02 | IMMU | 0.19475 | 13.0% | 2.5327% | 22.0% |  |
| 2015-10-07 | TASR@2004-01-02 | TASR | -0.35236 | 7.1% | -2.4843% | -21.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | -0.41 | -0.38 |

## Trials

Trials in this window, every evaluation counted: **86,193**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
