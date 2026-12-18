# r2_fs78_opinc_reclass_shift__t10

As the main score, event threshold 0.1% of revenue.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.07 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.02 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4263% / 38% / -338% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 2.30 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0048 / -1.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / -0.39% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | 0.03 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.14 | -0.15 |
| residual Sharpe after momentum and reversal | -0.07 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | -0.00 |
| rank IC x 100 | 0.38 | 0.37 |
| IC t-stat | 2.30 | 2.58 |
| P&L t-stat, gross, unsmoothed | -0.43 | -0.46 |
| Sharpe, gross, best-net half-life | 0.01 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.01 | **-0.07** | 0.06 | 0.04 | 0.01 |
| unsmoothed (h0) | -0.14 | -0.21 | 0.05 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.03 | 0.10 | -0.07 | 0.03 | 0.10 | 0.11 | -0.05 | 0.07 | -0.05 | -0.06 | -0.04 | -0.03 | -0.02 | 0.12 | 0.04 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | -0.14 | -1.12% | 0.46% | 3.6% |
| 2 | -0.31 | -0.10 | -0.94% | 0.39% | 3.1% |
| 5 | -0.31 | -0.10 | -0.93% | 0.36% | 2.9% |
| 10 | -0.30 | -0.10 | -0.91% | 0.35% | 2.8% |
| 20 | -0.29 | -0.09 | -0.86% | 0.33% | 2.6% |
| 40 | -0.22 | -0.02 | -0.64% | 0.32% | 2.5% |
| 60 | -0.19 | 0.01 | -0.52% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.35 | 0.35 | 0.35 | 0.35 | 0.35 | 0.34 | 0.32 | 0.33 | 0.36 | 0.37 | 0.35 | 0.35 | 0.33 | 0.31 | 0.32 | 0.30 | 0.28 | 0.25 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.65 | 0.85 | 0.61 | 1.00 | 0.71 | 0.85 | 0.61 |
| 2013 | 0.05 | -0.87 | -1.13 | -1.24 | -1.58 | -0.87 | -1.13 |
| 2014 | -0.30 | 0.31 | 0.05 | 0.29 | -0.01 | 0.31 | 0.05 |
| 2015 | 0.83 | -0.24 | -0.49 | -0.70 | -0.95 | -0.24 | -0.49 |
| 2016 | 0.04 | 0.78 | 0.56 | -0.04 | -0.28 | 0.78 | 0.56 |
| 2017 | 0.02 | 0.47 | 0.27 | 1.34 | 1.10 | 0.47 | 0.27 |
| 2018 | -0.36 | 0.20 | -0.03 | -1.32 | -1.60 | 0.20 | -0.03 |
| 2019 | 1.17 | 0.26 | 0.02 | 0.32 | 0.07 | 0.26 | 0.02 |
| 2020 | 0.31 | 0.25 | 0.11 | -0.21 | -0.39 | 0.25 | 0.11 |
| 2021 | 1.44 | -1.57 | -1.73 | -0.83 | -1.01 | -1.57 | -1.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.01

- Top 1% of name-days: -4263% of the gross P&L (38% of the absolute contributions); top 10 names: -338%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.05% against 0.03%).
- Against the market: long side 0.42% a year (Sharpe 0.20), short side -0.39% (Sharpe -0.17; positive = its names lagged the market); long share 1274%. Raw: long 8.28%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -191% | -0.06% | -0.03 | 0.32 |
| mid | -99% | -0.03% | -0.02 | 0.34 |
| high | 390% | 0.13% | 0.09 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | 0.322% | 1000.8% | 926 |
| BLNK@2018-02-14 | BLNK | 0.287% | 892.1% | 336 |
| CPE@2004-01-02 | CPE | 0.260% | 809.2% | 1426 |
| BCEI@2011-12-15 |  | -0.229% | -710.6% | 1379 |
| DAR@2004-01-02 | DAR | -0.203% | -632.3% | 2517 |
| REGI@2012-01-19 | REGI | -0.201% | -625.4% | 2098 |
| TLRY@2018-07-19 | TLRY | -0.177% | -551.2% | 588 |
| FTNT@2009-11-18 | FTNT | -0.168% | -522.4% | 2456 |
| SGMS@2004-01-02 | SGMS | 0.152% | 472.5% | 2517 |
| AVLR@2018-06-15 | AVLR | -0.151% | -470.3% | 652 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.01792 | 99.8% | 1.7879% | 556.4% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.01665 | 59.3% | -0.9874% | -307.3% |  |
| 2021-11-05 | EBS@2006-11-15 | EBS | 0.02250 | -37.1% | -0.8341% | -259.6% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.01011 | 74.6% | -0.7541% | -234.7% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.01509 | 46.8% | -0.7065% | -219.9% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.01334 | 48.3% | 0.6445% | 200.6% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.01609 | 38.3% | -0.6164% | -191.9% |  |
| 2020-03-09 | PE@2014-05-23 | PE | -0.01507 | -39.0% | 0.5873% | 182.8% |  |
| 2021-08-05 | VDSI@2004-01-02 | OSPN | 0.02303 | -24.1% | -0.5554% | -172.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00543 | 98.0% | 0.5321% | 165.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: 354% of the gross P&L (43% of the absolute contributions); top 10 names: 72%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.45% against -0.42%).
- Against the market: long side -0.21% a year (Sharpe -0.09), short side -0.19% (Sharpe -0.08; positive = its names lagged the market); long share 53%. Raw: long 7.64%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -79% | 0.33% | 0.15 | 0.33 |
| mid | 128% | -0.54% | -0.26 | 0.34 |
| high | 50% | -0.21% | -0.13 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.275% | 65.9% | 588 |
| NBR@2004-01-02 | NBR | 0.268% | -64.2% | 2037 |
| FTNT@2009-11-18 | FTNT | -0.262% | 62.7% | 2456 |
| EB@2018-09-20 | EB | 0.257% | -61.5% | 568 |
| CPE@2004-01-02 | CPE | 0.244% | -58.4% | 1426 |
| DAR@2004-01-02 | DAR | -0.229% | 54.9% | 2517 |
| IMMU@2004-01-02 |  | 0.219% | -52.6% | 926 |
| REGI@2012-01-19 | REGI | -0.185% | 44.2% | 2098 |
| BCEI@2011-12-15 | BCEI | -0.171% | 40.9% | 1259 |
| COH@2004-01-02 | TPR | -0.166% | 39.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.01579 | 99.8% | 1.5760% | -37.8% |  |
| 2021-11-05 | EBS@2006-11-15 | EBS | 0.02685 | -37.1% | -0.9952% | 23.9% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.02389 | 37.1% | 0.8872% | -21.3% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.01456 | 59.3% | -0.8635% | 20.7% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.01109 | 74.6% | -0.8273% | 19.8% |  |
| 2019-07-30 | MDR@2004-01-02 | MDR | 0.02226 | -35.3% | -0.7862% | 18.9% |  |
| 2021-11-08 | CRON@2018-02-27 | CRON | -0.02901 | 25.7% | -0.7444% | 17.9% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.02158 | -33.3% | 0.7178% | -17.2% |  |
| 2021-04-08 | PTC@2004-01-02 | PAR | 0.02777 | 25.5% | 0.7079% | -17.0% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.02001 | 34.7% | -0.6944% | 16.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.29 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **38,698**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
