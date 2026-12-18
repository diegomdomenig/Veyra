# r2_ow80_activist_sub5__a2_new

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; A2, NEW positions only.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.19 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.21 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 727% / 48% / 86% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.33 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0044 / 0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.38 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / -0.13% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.17 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.11 | 0.13 |
| residual Sharpe after momentum and reversal | 0.19 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.18 |
| rank IC x 100 | 0.06 | 0.06 |
| IC t-stat | 0.33 | 0.38 |
| P&L t-stat, gross, unsmoothed | 0.38 | 0.45 |
| Sharpe, gross, best-net half-life | 0.19 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.02 |
| best-net half-life | 10 | 10 |
| style R² | 0.07 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.19 | **0.19** | 0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.11 | 0.11 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.11 | 0.02 | 0.06 | -0.07 | 0.12 | -0.03 | -0.00 | 0.03 | 0.08 | -0.08 | -0.01 | -0.03 | 0.02 | 0.08 | 0.07 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.11 | -0.55% | 0.82% | 6.5% |
| 2 | -0.07 | 0.12 | -0.35% | 0.69% | 5.4% |
| 5 | -0.01 | 0.18 | -0.05% | 0.62% | 4.9% |
| 10 | 0.01 | 0.19 | 0.04% | 0.56% | 4.5% |
| 20 | -0.00 | 0.18 | -0.01% | 0.49% | 3.9% |
| 40 | -0.02 | 0.17 | -0.06% | 0.41% | 3.2% |
| 60 | -0.02 | 0.17 | -0.07% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.06 | 0.04 | 0.07 | 0.05 | 0.03 | 0.07 | 0.09 | 0.05 | 0.01 | -0.01 | 0.01 | 0.02 | -0.01 | -0.03 | -0.09 | -0.13 | -0.17 | -0.18 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.13 | 0.45 | 0.27 | 0.73 | 0.50 | 0.45 | 0.27 |
| 2013 | -0.50 | 1.06 | 0.86 | 1.14 | 0.87 | 1.06 | 0.86 |
| 2014 | -0.11 | 1.56 | 1.31 | 1.32 | 1.02 | 1.56 | 1.31 |
| 2015 | -0.65 | -0.81 | -1.03 | -0.57 | -0.84 | -0.81 | -1.03 |
| 2016 | 0.38 | -1.20 | -1.39 | -0.91 | -1.15 | -1.20 | -1.39 |
| 2017 | 0.31 | -0.28 | -0.48 | -0.47 | -0.71 | -0.28 | -0.48 |
| 2018 | -0.61 | 1.27 | 1.06 | 0.73 | 0.47 | 1.27 | 1.06 |
| 2019 | 0.69 | -0.34 | -0.56 | -0.71 | -0.98 | -0.34 | -0.56 |
| 2020 | -0.37 | 0.37 | 0.23 | -0.08 | -0.24 | 0.37 | 0.23 |
| 2021 | 0.31 | 0.17 | 0.01 | 0.41 | 0.22 | 0.17 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.19

- Top 1% of name-days: 727% of the gross P&L (48% of the absolute contributions); top 10 names: 86%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.88% against 0.86%).
- Against the market: long side 1.03% a year (Sharpe 0.23), short side -0.13% (Sharpe -0.08; positive = its names lagged the market); long share 114%. Raw: long 8.84%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -179% | -1.53% | -0.58 | 0.25 |
| mid | 126% | 1.08% | 0.38 | 0.34 |
| high | 153% | 1.31% | 0.47 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | 0.452% | 52.8% | 944 |
| UPWK@2018-10-03 | UPWK | -0.331% | -38.7% | 568 |
| NEWR@2014-12-12 | NEWR | 0.267% | 31.2% | 1532 |
| IMMU@2004-01-02 |  | 0.257% | 30.0% | 926 |
| SWN@2004-01-02 | SWN | 0.245% | 28.6% | 1702 |
| TWLO@2016-06-23 | TWLO | 0.244% | 28.5% | 1133 |
| TRMR@2013-06-27 |  | -0.228% | -26.7% | 167 |
| NNBR@2004-02-06 | NNBR | 0.222% | 26.0% | 1153 |
| EXTR@2004-01-02 | EXTR | -0.199% | -23.3% | 878 |
| PENN@2004-01-02 | PENN | -0.189% | -22.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.02467 | 98.0% | 2.4177% | 28.3% |  |
| 2012-10-31 | WRNC@2004-01-02 | WRC | 0.05468 | 38.7% | 2.1171% | 24.8% |  |
| 2021-11-09 | NEWR@2014-12-12 | NEWR | 0.05241 | 38.5% | 2.0189% | 23.6% |  |
| 2013-02-14 | STZ@2004-01-02 | STZ | 0.04857 | 37.2% | 1.8084% | 21.2% |  |
| 2017-11-15 | ACOR@2006-02-10 | ACOR | 0.03823 | -39.7% | -1.5185% | -17.8% |  |
| 2012-11-06 | AOL@2009-12-10 | AOL | 0.06176 | 22.0% | 1.3608% | 15.9% |  |
| 2020-03-26 | ACHC@2011-11-01 | ACHC | 0.03946 | 31.0% | 1.2220% | 14.3% |  |
| 2020-03-24 | VIA.B@2004-01-02 | VIAC | 0.03764 | 30.8% | 1.1578% | 13.5% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | 0.02660 | -43.3% | -1.1515% | -13.5% |  |
| 2020-05-18 | FSCT@2017-10-27 | FSCT | 0.04877 | -23.5% | -1.1482% | -13.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: 1066% of the gross P&L (50% of the absolute contributions); top 10 names: 118%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.49% against 0.52%).
- Against the market: long side 0.89% a year (Sharpe 0.18), short side -0.31% (Sharpe -0.18; positive = its names lagged the market); long share 155%. Raw: long 8.70%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -271% | -1.41% | -0.49 | 0.25 |
| mid | 176% | 0.92% | 0.30 | 0.34 |
| high | 195% | 1.01% | 0.33 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | 0.376% | 72.3% | 926 |
| UPWK@2018-10-03 | UPWK | -0.375% | -72.1% | 568 |
| PD@2019-04-11 | PD | 0.331% | 63.6% | 442 |
| NEWR@2014-12-12 | NEWR | 0.295% | 56.6% | 1532 |
| TWLO@2016-06-23 | TWLO | 0.294% | 56.6% | 1133 |
| EXTR@2004-01-02 | EXTR | -0.281% | -54.0% | 878 |
| TRMR@2013-06-27 |  | -0.271% | -52.0% | 167 |
| BILL@2019-12-12 | BILL | 0.256% | 49.3% | 273 |
| BBBY@2004-01-02 | BBBY | -0.220% | -42.3% | 2496 |
| WRNC@2004-01-02 |  | 0.208% | 40.0% | 291 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.03620 | 98.0% | 3.5473% | 68.3% |  |
| 2012-10-31 | WRNC@2004-01-02 | WRC | 0.05580 | 38.7% | 2.1605% | 41.6% |  |
| 2021-11-09 | NEWR@2014-12-12 | NEWR | 0.05356 | 38.5% | 2.0631% | 39.7% |  |
| 2013-02-14 | STZ@2004-01-02 | STZ | 0.04462 | 37.2% | 1.6612% | 32.0% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | 0.03952 | -40.8% | -1.6122% | -31.0% |  |
| 2012-11-06 | AOL@2009-12-10 | AOL | 0.06308 | 22.0% | 1.3899% | 26.7% |  |
| 2020-03-26 | ACHC@2011-11-01 | ACHC | 0.04438 | 31.0% | 1.3742% | 26.4% |  |
| 2020-12-04 | PD@2019-04-11 | PD | 0.05242 | 26.2% | 1.3737% | 26.4% |  |
| 2020-03-24 | VIA.B@2004-01-02 | VIAC | 0.04335 | 30.8% | 1.3334% | 25.7% |  |
| 2019-12-09 | AMHC@2004-01-02 | TVTY | 0.12377 | -10.6% | -1.3175% | -25.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.03 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **72,130**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
