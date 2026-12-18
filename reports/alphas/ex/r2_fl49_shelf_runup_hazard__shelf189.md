# r2_fl49_shelf_runup_hazard__shelf189

FL49 shelf filer: -1 for a firm with a non-automatic shelf (S-3, F-3, known by 15:30) known in the last 189 sessions, whether or not it has sold from it since; others 0, sessions with none NaN.

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.78 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.89 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -109% / 32% / -43% |
| rank IC (1 session ahead), mean | -0.0070 |
| IC information ratio, annualised | -0.87 |
| IC t-stat (Newey-West, 10 lags) | -2.84 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0218 / -5.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 1.72% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 1.98% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.48 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.58 | 0.45 |
| residual Sharpe after momentum and reversal | 0.78 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.71 |
| rank IC x 100 | -0.70 | -0.03 |
| IC t-stat | -2.84 | -0.24 |
| P&L t-stat, gross, unsmoothed | 1.88 | 1.40 |
| Sharpe, gross, best-net half-life | 0.66 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.37 |
| best-net half-life | 60 | 10 |
| style R² | 0.21 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.66 | **0.78** | -0.19 | -0.00 | 0.06 |
| unsmoothed (h0) | 0.58 | 0.62 | -0.14 | 0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | -0.29 | 0.08 | 0.05 | -0.20 | -0.26 | -0.01 | -0.08 | 0.08 | 0.09 | 0.16 | 0.33 | 0.20 | -0.13 | 0.21 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.37 | 0.58 | 1.48% | 0.56% | 4.5% |
| 2 | 0.42 | 0.60 | 1.66% | 0.47% | 3.7% |
| 5 | 0.44 | 0.62 | 1.74% | 0.44% | 3.5% |
| 10 | 0.46 | 0.63 | 1.78% | 0.42% | 3.3% |
| 20 | 0.47 | 0.64 | 1.79% | 0.40% | 3.2% |
| 40 | 0.48 | 0.66 | 1.76% | 0.39% | 3.1% |
| 60 | 0.48 | 0.66 | 1.72% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.70 | -0.69 | -0.68 | -0.69 | -0.68 | -0.67 | -0.66 | -0.66 | -0.64 | -0.65 | -0.66 | -0.66 | -0.66 | -0.66 | -0.65 | -0.64 | -0.64 | -0.65 | -0.67 | -0.66 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.01 | 0.89 | 0.66 | 1.03 | 0.74 | 0.89 | 0.66 |
| 2013 | -0.16 | 0.43 | 0.21 | 0.40 | 0.13 | 0.43 | 0.21 |
| 2014 | -1.20 | -1.22 | -1.36 | -0.99 | -1.15 | -1.22 | -1.36 |
| 2015 | -1.16 | 1.85 | 1.68 | 1.17 | 0.94 | 1.85 | 1.68 |
| 2016 | 0.03 | 2.04 | 1.83 | 1.52 | 1.29 | 2.04 | 1.83 |
| 2017 | -0.79 | 0.15 | -0.06 | 0.43 | 0.20 | 0.15 | -0.06 |
| 2018 | -0.35 | 1.81 | 1.62 | 1.45 | 1.24 | 1.81 | 1.62 |
| 2019 | -0.44 | 0.26 | 0.10 | 0.65 | 0.47 | 0.26 | 0.10 |
| 2020 | -0.30 | -0.07 | -0.24 | -0.17 | -0.35 | -0.07 | -0.24 |
| 2021 | -1.60 | 1.32 | 1.14 | 1.07 | 0.88 | 1.32 | 1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.66

- Top 1% of name-days: -109% of the gross P&L (32% of the absolute contributions); top 10 names: -43%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 2.84% against 2.35%).
- Against the market: long side 0.38% a year (Sharpe 0.16), short side 1.98% (Sharpe 0.44; positive = its names lagged the market); long share 16%. Raw: long 8.24%, short -5.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 1.85% | 0.61 | 0.48 |
| mid | 33% | 0.78% | 0.32 | 0.30 |
| high | -12% | -0.28% | -0.21 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.213% | -9.1% | 1909 |
| NVAX@2004-01-02 | NVAX | -0.187% | -8.0% | 985 |
| ENPH@2012-03-30 | ENPH | -0.187% | -8.0% | 947 |
| ITMN@2004-01-02 |  | -0.167% | -7.1% | 691 |
| RCPT@2013-05-09 |  | -0.152% | -6.5% | 295 |
| RCAP@2013-06-05 | RCAP | 0.145% | 6.2% | 210 |
| LBIO@2015-02-26 | IOVA | -0.132% | -5.6% | 904 |
| MRTX@2013-07-15 | MRTX | 0.123% | 5.2% | 1070 |
| MGNX@2013-10-10 | MGNX | -0.122% | -5.2% | 1700 |
| CONN@2004-01-02 | CONN | -0.111% | -4.7% | 1970 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00904 | 295.4% | -2.6703% | -11.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00710 | 170.8% | -1.2130% | -5.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00524 | 230.9% | -1.2106% | -5.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00537 | 193.5% | -1.0399% | -4.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00854 | 92.5% | -0.7901% | -3.4% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.00953 | -74.4% | 0.7089% | 3.0% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.01098 | -62.9% | 0.6910% | 2.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00428 | 145.0% | -0.6208% | -2.6% |  |
| 2015-10-15 | FPRX@2013-09-18 | FPRX | -0.00863 | 65.2% | -0.5622% | -2.4% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01037 | -54.0% | 0.5601% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: -122% of the gross P&L (37% of the absolute contributions); top 10 names: -62%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 2.99% against 2.30%).
- Against the market: long side 0.19% a year (Sharpe 0.08), short side 2.11% (Sharpe 0.43; positive = its names lagged the market); long share 8%. Raw: long 8.06%, short -5.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 1.65% | 0.48 | 0.50 |
| mid | 50% | 1.15% | 0.44 | 0.29 |
| high | -22% | -0.50% | -0.35 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.218% | -9.5% | 1909 |
| MGNX@2013-10-10 | MGNX | -0.197% | -8.6% | 1700 |
| AAOI@2013-09-26 | AAOI | -0.186% | -8.1% | 1511 |
| STRP@2013-08-01 |  | -0.175% | -7.6% | 523 |
| NVAX@2004-01-02 | NVAX | -0.174% | -7.6% | 985 |
| AMC@2013-12-18 | AMC | -0.164% | -7.2% | 1449 |
| ITMN@2004-01-02 |  | -0.163% | -7.1% | 691 |
| TMSTw@2014-06-19 | TMST | -0.154% | -6.7% | 1132 |
| RCAP@2013-06-05 | RCAP | 0.144% | 6.3% | 210 |
| RCPT@2013-05-09 |  | -0.144% | -6.3% | 295 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00966 | 295.4% | -2.8548% | -12.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00899 | 230.9% | -2.0763% | -9.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00872 | 193.5% | -1.6865% | -7.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00845 | 170.8% | -1.4437% | -6.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00780 | 151.2% | -1.1793% | -5.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00969 | 84.4% | -0.8173% | -3.6% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.01284 | -62.9% | 0.8081% | 3.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00851 | 92.5% | -0.7871% | -3.4% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.01042 | 75.0% | -0.7807% | -3.4% |  |
| 2015-10-15 | FPRX@2013-09-18 | FPRX | -0.01146 | 65.2% | -0.7466% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.41 | -0.56 | -0.78 |

## Trials

Trials in this window, every evaluation counted: **51,144**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
