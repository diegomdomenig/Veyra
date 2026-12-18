# r2_ow80_activist_sub5__new

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; only NEW positions (absent at q - 1, value >= $1M).

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.00** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.14 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.03 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11617% / 52% / -6677% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.09 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0212 / -1.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.02 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.99% |
| daily turnover | 5.7% |
| cost-model cost a year | 3.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.39% / 0.29% |
| beta to the equal-weighted market | -0.06 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.00 | 0.01 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | -0.01 | 0.01 |
| residual Sharpe after momentum and reversal | 0.14 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | 0.04 |
| rank IC x 100 | -0.02 | 0.15 |
| IC t-stat | -0.09 | 0.90 |
| P&L t-stat, gross, unsmoothed | -0.02 | 0.04 |
| Sharpe, gross, best-net half-life | -0.00 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.09 |
| best-net half-life | 2 | 0 |
| style R² | 0.07 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.00 | **0.14** | -0.15 | -0.23 | 0.03 |
| unsmoothed (h0) | -0.01 | 0.14 | -0.16 | -0.24 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.10 | -0.05 | 0.08 | -0.06 | 0.03 | -0.13 | 0.14 | -0.06 | 0.06 | -0.01 | 0.01 | -0.05 | 0.02 | -0.00 | 0.07 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | -0.01 | -1.14% | 0.85% | 6.8% |
| 2 | -0.15 | -0.00 | -0.99% | 0.71% | 5.7% |
| 5 | -0.16 | -0.02 | -1.00% | 0.65% | 5.1% |
| 10 | -0.24 | -0.10 | -1.44% | 0.59% | 4.7% |
| 20 | -0.43 | -0.29 | -2.28% | 0.52% | 4.1% |
| 40 | -0.45 | -0.30 | -2.05% | 0.44% | 3.5% |
| 60 | -0.45 | -0.29 | -1.86% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.04 | -0.06 | -0.06 | -0.12 | -0.11 | -0.10 | -0.08 | -0.07 | -0.13 | -0.18 | -0.20 | -0.19 | -0.21 | -0.23 | -0.20 | -0.23 | -0.24 | -0.25 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.71 | -0.54 | -0.65 | -1.04 | -1.19 | -0.54 | -0.65 |
| 2013 | -1.13 | 1.16 | 0.97 | 1.21 | 1.00 | 1.16 | 0.97 |
| 2014 | -0.46 | -0.82 | -1.03 | -0.72 | -0.96 | -0.82 | -1.03 |
| 2015 | -0.79 | -1.43 | -1.63 | -1.20 | -1.42 | -1.43 | -1.63 |
| 2016 | 0.13 | -0.29 | -0.40 | -0.51 | -0.62 | -0.29 | -0.40 |
| 2017 | 0.09 | -0.04 | -0.20 | 0.08 | -0.11 | -0.04 | -0.20 |
| 2018 | -0.92 | 1.01 | 0.83 | 0.70 | 0.51 | 1.01 | 0.83 |
| 2019 | -0.18 | -0.29 | -0.50 | 0.05 | -0.18 | -0.29 | -0.50 |
| 2020 | -0.04 | 0.35 | 0.23 | 0.47 | 0.33 | 0.35 | 0.23 |
| 2021 | 1.84 | 0.41 | 0.27 | 0.54 | 0.38 | 0.41 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.00

- Top 1% of name-days: -11617% of the gross P&L (52% of the absolute contributions); top 10 names: -6677%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.17% against -0.03%).
- Against the market: long side -0.39% a year (Sharpe -0.06), short side 0.29% (Sharpe 0.11; positive = its names lagged the market); long share 406%. Raw: long 7.72%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8488% | -2.51% | -0.61 | 0.25 |
| mid | -2210% | 0.65% | 0.16 | 0.31 |
| high | -6177% | 1.82% | 0.40 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SWN@2004-01-02 | SWN | 1.213% | -4109.8% | 1643 |
| TWLO@2016-06-23 | TWLO | 0.830% | -2811.9% | 1133 |
| SLM@2004-01-02 | SLM | -0.481% | 1627.7% | 2458 |
| JOYG@2004-01-02 |  | -0.468% | 1584.5% | 1281 |
| NAVI@2014-05-01 | NAVI | 0.441% | -1492.0% | 1680 |
| HI@2008-04-01 | HI | 0.419% | -1419.3% | 2458 |
| MSG@2015-10-01 | MSGS | 0.392% | -1328.3% | 1321 |
| TSRA@2004-01-02 | XPER | -0.383% | 1296.3% | 2458 |
| PLCM@2004-01-02 |  | 0.368% | -1246.8% | 1137 |
| TCDA@2018-06-28 | TCDA | -0.361% | 1222.2% | 463 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-08-17 | CKP@2004-01-02 | CKP | 0.19224 | 21.5% | 4.1368% | -1402.7% |  |
| 2021-02-26 | TCDA@2018-06-28 | TCDA | 0.11362 | -30.6% | -3.4735% | 1177.8% |  |
| 2020-08-05 | NEWR@2014-12-12 | NEWR | 0.13698 | -24.1% | -3.3042% | 1120.4% |  |
| 2018-05-09 | TWLO@2016-06-23 | TWLO | 0.17048 | 18.2% | 3.0983% | -1050.6% |  |
| 2017-11-15 | ACOR@2006-02-10 | ACOR | 0.07426 | -39.7% | -2.9494% | 1000.1% |  |
| 2016-03-03 | SWN@2004-01-02 | SWN | 0.16171 | 18.2% | 2.9426% | -997.8% |  |
| 2016-04-12 | SWN@2004-01-02 | SWN | 0.18798 | 15.4% | 2.9031% | -984.4% |  |
| 2016-04-22 | SWN@2004-01-02 | SWN | 0.18705 | 15.0% | 2.8048% | -951.1% |  |
| 2020-03-16 | SLM@2004-01-02 | SLM | 0.15506 | -17.8% | -2.7596% | 935.7% |  |
| 2016-03-08 | SWN@2004-01-02 | SWN | 0.17094 | -14.7% | -2.5074% | 850.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: -7949% of the gross P&L (52% of the absolute contributions); top 10 names: -3334%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.15% against -0.04%).
- Against the market: long side -0.46% a year (Sharpe -0.07), short side 0.36% (Sharpe 0.13; positive = its names lagged the market); long share 453%. Raw: long 7.62%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6164% | -2.43% | -0.60 | 0.25 |
| mid | -2584% | 1.02% | 0.25 | 0.31 |
| high | -3480% | 1.37% | 0.29 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SWN@2004-01-02 | SWN | 0.899% | -2278.9% | 1639 |
| TWLO@2016-06-23 | TWLO | 0.857% | -2173.2% | 1132 |
| MSG@2015-10-01 | MSGS | 0.586% | -1485.5% | 1320 |
| HI@2008-04-01 | HI | 0.487% | -1234.5% | 2453 |
| NAVI@2014-05-01 | NAVI | 0.485% | -1228.1% | 1679 |
| JOYG@2004-01-02 |  | -0.453% | 1149.3% | 1277 |
| SLM@2004-01-02 | SLM | -0.415% | 1051.9% | 2453 |
| TSRA@2004-01-02 | XPER | -0.385% | 975.1% | 2453 |
| TCDA@2018-06-28 | TCDA | -0.378% | 958.1% | 462 |
| BBBY@2004-01-02 | BBBY | -0.368% | 931.5% | 2432 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-26 | TCDA@2018-06-28 | TCDA | 0.12268 | -30.6% | -3.7503% | 951.6% |  |
| 2020-08-05 | NEWR@2014-12-12 | NEWR | 0.13697 | -24.1% | -3.3041% | 838.4% |  |
| 2018-05-09 | TWLO@2016-06-23 | TWLO | 0.17065 | 18.2% | 3.1013% | -786.9% |  |
| 2016-03-03 | SWN@2004-01-02 | SWN | 0.16914 | 18.2% | 3.0777% | -781.0% |  |
| 2016-04-12 | SWN@2004-01-02 | SWN | 0.18796 | 15.4% | 2.9028% | -736.6% |  |
| 2016-02-19 | SWN@2004-01-02 | SWN | 0.17041 | -16.5% | -2.8101% | 713.0% |  |
| 2016-04-22 | SWN@2004-01-02 | SWN | 0.18722 | 15.0% | 2.8074% | -712.4% |  |
| 2020-03-16 | SLM@2004-01-02 | SLM | 0.15076 | -17.8% | -2.6830% | 680.8% |  |
| 2016-03-08 | SWN@2004-01-02 | SWN | 0.17319 | -14.7% | -2.5404% | 644.6% |  |
| 2016-06-28 | SCOR@2007-06-27 | SCOR | 0.12133 | -19.0% | -2.3007% | 583.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.02 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **71,297**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
