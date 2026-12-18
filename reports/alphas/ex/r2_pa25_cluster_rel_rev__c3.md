# r2_pa25_cluster_rel_rev__c3

PA25 (a) with clusters cut to about n / 3 (groups of 2 or more).

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.34** |
| Sharpe, gross, unsmoothed | 1.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.16 / 1.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.42 / 1.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 11% / 13% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.27 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.77 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -1.15 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 9.4% |
| cost-model cost a year | 2.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.88% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.34 | 1.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.34 | 1.04 |
| residual Sharpe after momentum and reversal | 1.16 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 1.42 | 1.09 |
| rank IC x 100 | 0.16 | 0.12 |
| IC t-stat | 1.84 | 1.37 |
| P&L t-stat, gross, unsmoothed | 3.27 | 2.83 |
| Sharpe, gross, best-net half-life | 0.91 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.00 |
| best-net half-life | 10 | 10 |
| style R² | 0.37 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.34 | **1.16** | -0.02 | 0.34 | 0.53 |
| unsmoothed (h0) | 1.34 | 1.16 | -0.02 | 0.34 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.30 | 0.00 | -0.11 | 0.07 | 0.26 | -0.26 | -0.39 | -0.02 | -0.30 | 0.15 | 0.22 | 0.12 | 0.15 | -0.00 | 0.37 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.77 | 1.34 | -3.13% | 5.26% | 41.8% |
| 2 | -0.31 | 1.22 | -0.53% | 2.41% | 19.1% |
| 5 | -0.02 | 1.16 | -0.03% | 1.64% | 13.0% |
| 10 | -0.01 | 0.91 | -0.02% | 1.19% | 9.4% |
| 20 | -0.10 | 0.56 | -0.16% | 0.82% | 6.5% |
| 40 | -0.15 | 0.34 | -0.27% | 0.62% | 4.9% |
| 60 | -0.21 | 0.23 | -0.38% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.13 | 0.09 | 0.04 | 0.04 | 0.11 | 0.07 | 0.08 | 0.05 | 0.06 | 0.04 | -0.02 | -0.02 | -0.03 | -0.02 | -0.00 | -0.03 | -0.10 | -0.12 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 3.28 | -1.64 | 3.28 | -1.64 | 2.55 | 1.37 |
| 2013 | 0.01 | 0.03 | -5.69 | 0.03 | -5.69 | -0.38 | -1.77 |
| 2014 | -0.00 | -0.60 | -4.88 | -0.60 | -4.88 | 0.10 | -1.04 |
| 2015 | 0.32 | 1.49 | -2.74 | 1.49 | -2.74 | -0.31 | -1.38 |
| 2016 | 0.27 | 1.06 | -2.74 | 1.06 | -2.74 | 2.03 | 1.00 |
| 2017 | 0.22 | 2.00 | -2.57 | 2.00 | -2.57 | -0.02 | -1.31 |
| 2018 | -0.10 | 1.44 | -2.98 | 1.44 | -2.98 | -0.32 | -1.47 |
| 2019 | -0.07 | 0.22 | -3.53 | 0.22 | -3.53 | 0.99 | -0.15 |
| 2020 | 0.45 | 2.83 | 1.34 | 2.83 | 1.34 | 2.02 | 1.54 |
| 2021 | 0.05 | 1.09 | -1.61 | 1.09 | -1.61 | 1.18 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.34

- Top 1% of name-days: 62% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.42 (return a year 2.45% against 2.39%).
- Against the market: long side 0.96% a year (Sharpe 0.99), short side 1.43% (Sharpe 1.30; positive = its names lagged the market); long share 40%. Raw: long 8.84%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.60% | 0.68 | 0.33 |
| mid | 38% | 0.91% | 0.95 | 0.33 |
| high | 37% | 0.88% | 1.19 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | 0.042% | 1.8% | 410 |
| PCR@2004-01-02 | TPC | 0.035% | 1.5% | 1731 |
| UAUA@2006-02-02 | UAL | 0.033% | 1.4% | 1890 |
| URI@2004-01-02 | URI | 0.032% | 1.4% | 1918 |
| MOV@2004-01-02 | MOV | 0.032% | 1.4% | 1925 |
| SEDG@2015-03-26 | SEDG | 0.032% | 1.3% | 1107 |
| TGTX@2013-05-30 | TGTX | 0.029% | 1.2% | 950 |
| AEL@2004-01-02 | AEL | 0.028% | 1.2% | 1570 |
| TPNL@2018-08-10 | PAYS | 0.027% | 1.1% | 246 |
| RLYP@2013-11-15 | RLYP | 0.027% | 1.1% | 308 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00121 | 193.5% | -0.2346% | -1.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00168 | 99.8% | 0.1674% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00119 | 130.4% | 0.1555% | 0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00124 | 121.7% | 0.1513% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00081 | 168.1% | -0.1360% | -0.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00129 | 98.0% | 0.1262% | 0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00105 | 112.4% | -0.1178% | -0.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00100 | 114.4% | 0.1147% | 0.5% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00137 | 83.4% | -0.1140% | -0.5% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.00165 | 67.1% | -0.1107% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.18 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **50,136**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
