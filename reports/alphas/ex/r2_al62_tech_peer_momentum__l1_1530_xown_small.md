# r2_al62_tech_peer_momentum__l1_1530_xown_small

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; the partial day, all peers, residual on own; names in the lower half of the universe by 63-session dollar volume.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.97 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.93 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 13% / 21% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.92 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 1.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.64 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -3.10 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 19.5% |
| cost-model cost a year | 18.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.37% / 0.10% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 13% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.94 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.83 | 0.83 |
| residual Sharpe after momentum and reversal | 0.97 | 0.97 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.89 |
| rank IC x 100 | 0.31 | 0.32 |
| IC t-stat | 1.92 | 1.84 |
| P&L t-stat, gross, unsmoothed | 2.58 | 2.56 |
| Sharpe, gross, best-net half-life | 0.73 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.94 | **0.97** | -0.03 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.83 | 0.81 | -0.01 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.05 | 0.04 | -0.02 | 0.04 | 0.01 | 0.06 | -0.00 | 0.02 | -0.04 | -0.06 | -0.01 | -0.04 | -0.01 | 0.01 | 0.01 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.82 | 0.83 | -14.18% | 17.00% | 134.9% |
| 2 | -1.64 | 0.94 | -6.46% | 9.93% | 78.8% |
| 5 | -1.02 | 0.73 | -4.09% | 6.78% | 53.8% |
| 10 | -0.48 | 0.80 | -1.98% | 5.01% | 39.8% |
| 20 | -0.23 | 0.72 | -0.98% | 3.77% | 29.9% |
| 40 | -0.02 | 0.68 | -0.07% | 2.85% | 22.6% |
| 60 | 0.16 | 0.73 | 0.78% | 2.46% | 19.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.06 | 0.05 | -0.13 | 0.17 | -0.11 | -0.02 | -0.10 | -0.16 | 0.29 | -0.12 | 0.01 | -0.10 | -0.06 | -0.10 | 0.03 | 0.17 | 0.07 | 0.04 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.16 | 1.78 | -0.96 | 1.85 | -3.38 | -0.91 | -1.51 |
| 2013 | 1.25 | 4.07 | 0.75 | 2.86 | -2.80 | 2.46 | 1.81 |
| 2014 | 0.73 | 1.73 | -1.00 | 1.47 | -3.83 | 1.98 | 1.27 |
| 2015 | -0.43 | 0.52 | -2.51 | -0.12 | -4.80 | -0.43 | -1.18 |
| 2016 | 0.02 | 1.15 | -1.72 | 0.60 | -4.53 | 0.44 | -0.29 |
| 2017 | -0.00 | 0.41 | -2.15 | 1.09 | -3.57 | 0.62 | -0.02 |
| 2018 | 0.13 | -0.67 | -3.25 | -0.22 | -4.59 | 0.34 | -0.25 |
| 2019 | 0.10 | 2.16 | 0.04 | 1.02 | -3.40 | 0.80 | 0.20 |
| 2020 | 0.20 | -0.04 | -2.15 | 1.23 | -2.44 | 1.06 | 0.76 |
| 2021 | -0.04 | -0.74 | -3.26 | -0.85 | -5.27 | 1.01 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.94

- Top 1% of name-days: 45% of the gross P&L (13% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 3.34% against 3.73%).
- Against the market: long side 3.60% a year (Sharpe 0.90), short side 0.13% (Sharpe 0.03; positive = its names lagged the market); long share 96%. Raw: long 11.48%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 2.76% | 0.91 | 0.62 |
| mid | 26% | 0.97% | 0.37 | 0.38 |
| high | 0% | 0.00% | 0.13 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FARO@2004-01-02 | FARO | 0.240% | 6.4% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.224% | 6.0% | 814 |
| SZYM@2011-05-27 | SZYM | 0.168% | 4.5% | 523 |
| SGMS@2004-01-02 | SGMS | -0.167% | -4.5% | 1798 |
| CUB@2004-01-02 |  | 0.160% | 4.3% | 2368 |
| IMGN@2004-01-02 | IMGN | 0.155% | 4.2% | 1484 |
| RETA@2016-05-26 | RETA | -0.151% | -4.0% | 421 |
| SPPI@2004-01-02 | SPPI | 0.150% | 4.0% | 1339 |
| SGMO@2004-01-02 | SGMO | 0.148% | 4.0% | 1606 |
| SMTC@2004-01-02 | SMTC | -0.147% | -3.9% | 2396 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.01605 | 99.8% | 1.6021% | 4.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00764 | 193.5% | 1.4775% | 4.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00792 | 168.1% | -1.3306% | -3.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00751 | 170.8% | 1.2831% | 3.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00421 | 281.1% | 1.1820% | 3.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00941 | 103.9% | 0.9771% | 2.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00790 | 120.1% | 0.9484% | 2.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00779 | 121.7% | 0.9481% | 2.5% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.01045 | 87.3% | 0.9123% | 2.5% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00897 | 101.1% | -0.9074% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: 25% of the gross P&L (12% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 3.10% against 3.07%).
- Against the market: long side 2.83% a year (Sharpe 0.74), short side 0.24% (Sharpe 0.06; positive = its names lagged the market); long share 92%. Raw: long 10.72%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 2.07% | 0.69 | 0.63 |
| mid | 33% | 1.01% | 0.45 | 0.37 |
| high | -0% | -0.00% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.324% | -10.5% | 674 |
| FARO@2004-01-02 | FARO | 0.221% | 7.2% | 2517 |
| IRWD@2010-02-03 | IRWD | 0.197% | 6.4% | 2459 |
| CTMX@2015-10-08 | CTMX | 0.170% | 5.5% | 908 |
| KRYS@2017-09-20 | KRYS | 0.163% | 5.3% | 315 |
| AXL@2004-01-02 | AXL | 0.163% | 5.3% | 1337 |
| VECO@2004-01-02 | VECO | -0.160% | -5.2% | 2164 |
| IMGN@2004-01-02 | IMGN | 0.158% | 5.1% | 1478 |
| AERI@2013-10-25 | AERI | 0.157% | 5.1% | 1528 |
| PTCT@2013-06-20 | PTCT | 0.157% | 5.1% | 1167 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00651 | 170.8% | 1.1113% | 3.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00803 | 121.7% | 0.9767% | 3.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00423 | 230.9% | -0.9764% | -3.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00436 | 193.5% | 0.8427% | 2.7% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00710 | 101.1% | -0.7173% | -2.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00669 | 103.9% | 0.6945% | 2.3% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.00999 | 67.1% | 0.6706% | 2.2% |  |
| 2012-07-16 | ALNY@2004-05-28 | ALNY | -0.01152 | 53.0% | -0.6108% | -2.0% |  |
| 2012-10-17 | CYMI@2004-01-02 | CYMI | 0.01228 | 49.4% | 0.6063% | 2.0% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00655 | 92.4% | -0.6058% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.27 | nan |

## Trials

Trials in this window, every evaluation counted: **56,296**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
