# r2_xs21_ea_insider_contra_response__ctr_conf

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); confirming buys (R > 0), x = ln((1 + bps) / 2) (1 + |EAR2| / sigma63 / 3), DEC(x, 40).

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.58 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.52 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -29% / 40% / 54% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.72 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.20 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 4.9% |
| cost-model cost a year | 2.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.36 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.39 | 0.33 |
| residual Sharpe after momentum and reversal | 0.58 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.37 |
| rank IC x 100 | 0.33 | -0.10 |
| IC t-stat | 1.72 | -0.62 |
| P&L t-stat, gross, unsmoothed | 1.20 | 1.05 |
| Sharpe, gross, best-net half-life | 0.48 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.02 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.48 | **0.58** | -0.00 | -0.07 | 0.01 |
| unsmoothed (h0) | 0.39 | 0.47 | 0.01 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.00 | 0.02 | 0.04 | -0.05 | -0.00 | 0.00 | 0.12 | 0.00 | 0.02 | 0.01 | -0.01 | -0.05 | -0.04 | 0.02 | 0.02 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.39 | -0.65% | 1.30% | 10.4% |
| 2 | -0.19 | 0.33 | -0.44% | 0.99% | 7.8% |
| 5 | -0.29 | 0.17 | -0.68% | 0.86% | 6.8% |
| 10 | 0.14 | 0.48 | 0.34% | 0.62% | 4.9% |
| 20 | 0.11 | 0.42 | 0.25% | 0.45% | 3.6% |
| 40 | 0.06 | 0.37 | 0.12% | 0.37% | 2.9% |
| 60 | 0.06 | 0.37 | 0.12% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.37 | 0.39 | 0.40 | 0.39 | 0.41 | 0.37 | 0.38 | 0.36 | 0.34 | 0.36 | 0.26 | 0.33 | 0.33 | 0.42 | 0.44 | 0.49 | 0.46 | 0.53 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 0.46 | 0.09 | -0.12 | -0.82 | 0.46 | 0.09 |
| 2013 | 0.28 | -0.34 | -0.72 | -0.02 | -0.74 | -0.34 | -0.72 |
| 2014 | 0.89 | -0.25 | -0.64 | 0.58 | -0.19 | -0.25 | -0.64 |
| 2015 | 1.43 | 0.52 | 0.20 | 0.06 | -0.56 | 0.52 | 0.20 |
| 2016 | -0.45 | 0.18 | -0.22 | -1.13 | -1.88 | 0.18 | -0.22 |
| 2017 | -0.27 | 0.34 | 0.02 | 0.98 | 0.29 | 0.34 | 0.02 |
| 2018 | -0.23 | -0.51 | -0.85 | -0.11 | -0.95 | -0.51 | -0.85 |
| 2019 | 0.77 | 1.41 | 1.03 | 1.32 | 0.55 | 1.41 | 1.03 |
| 2020 | -0.87 | 1.22 | 0.93 | 1.05 | 0.54 | 1.22 | 0.93 |
| 2021 | 1.47 | 1.44 | 1.10 | 0.88 | 0.21 | 1.44 | 1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.48

- Top 1% of name-days: -29% of the gross P&L (40% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.25% against 1.20%).
- Against the market: long side 0.94% a year (Sharpe 0.43), short side 0.27% (Sharpe 0.11; positive = its names lagged the market); long share 78%. Raw: long 8.84%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 122% | 1.47% | 0.80 | 0.31 |
| mid | 6% | 0.07% | 0.04 | 0.31 |
| high | -28% | -0.34% | -0.24 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REXX@2007-07-25 | REXX | -0.163% | -13.5% | 822 |
| OLG@2004-01-02 | BRS | 0.139% | 11.6% | 1719 |
| CLF@2004-01-02 | CLF | 0.135% | 11.3% | 2189 |
| GTHX@2017-05-17 | GTHX | 0.120% | 10.0% | 847 |
| CLN@2004-01-02 | CLSN | -0.117% | -9.7% | 21 |
| PCX@2007-11-01 | PCX | 0.113% | 9.4% | 99 |
| LC@2014-12-11 | LC | 0.111% | 9.3% | 800 |
| RCII@2004-01-02 | RCII | 0.105% | 8.8% | 2483 |
| CLNE@2007-05-25 | CLNE | 0.102% | 8.5% | 1101 |
| KOP@2006-02-01 | KOP | 0.102% | 8.5% | 2483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.01277 | -81.2% | -1.0368% | -8.6% | yes |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00531 | 146.0% | -0.7754% | -6.5% |  |
| 2014-10-31 | AEGR@2010-10-22 | AEGR | -0.01527 | -41.0% | 0.6259% | 5.2% |  |
| 2017-11-09 | OLG@2004-01-02 | BRS | 0.01393 | 44.4% | 0.6178% | 5.2% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01248 | 46.3% | -0.5784% | -4.8% |  |
| 2021-08-09 | AXSM@2015-11-19 | AXSM | -0.01193 | -46.5% | 0.5548% | 4.6% |  |
| 2015-07-22 | CZR@2012-02-08 | CZR | 0.01257 | -40.6% | -0.5111% | -4.3% |  |
| 2017-05-10 | VSI@2009-10-28 | VSI | 0.01306 | -33.2% | -0.4330% | -3.6% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | 0.00710 | -60.4% | -0.4288% | -3.6% |  |
| 2021-05-06 | COUP@2014-03-07 | QUOT | -0.01710 | -25.1% | 0.4288% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: -48% of the gross P&L (45% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.88% against 0.85%).
- Against the market: long side 0.74% a year (Sharpe 0.35), short side 0.12% (Sharpe 0.05; positive = its names lagged the market); long share 86%. Raw: long 6.09%, short -5.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 149% | 1.27% | 0.76 | 0.25 |
| mid | -9% | -0.08% | -0.05 | 0.25 |
| high | -40% | -0.34% | -0.28 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REXX@2007-07-25 | REXX | -0.307% | -36.1% | 623 |
| HLF@2004-12-16 | HLF | 0.132% | 15.5% | 1967 |
| CLNE@2007-05-25 | CLNE | 0.123% | 14.5% | 861 |
| SAVE@2011-05-26 | SAVE | 0.120% | 14.1% | 1904 |
| PRC@2006-08-29 | MHR | 0.108% | 12.7% | 270 |
| TROX@2012-06-18 | TROX | 0.106% | 12.4% | 1298 |
| CADE@2017-04-13 | CADE | -0.103% | -12.1% | 603 |
| AKS@2004-01-02 | AKS | -0.099% | -11.6% | 679 |
| LCI@2004-01-02 | LCI | 0.098% | 11.6% | 1356 |
| ERI@2014-09-22 | CZR | -0.094% | -11.1% | 923 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00630 | 146.0% | -0.9192% | -10.8% |  |
| 2020-11-09 | FHB@2016-08-04 | FHB | -0.02513 | 24.7% | -0.6216% | -7.3% |  |
| 2019-05-01 | ENPH@2012-03-30 | ENPH | 0.01861 | 29.3% | 0.5450% | 6.4% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | 0.01045 | -48.2% | -0.5040% | -5.9% |  |
| 2020-03-09 | PVAC@2016-12-28 | PVAC | -0.00971 | -48.9% | 0.4752% | 5.6% |  |
| 2015-10-20 | HZNP@2011-07-28 | HZNP | -0.02257 | -20.0% | 0.4509% | 5.3% |  |
| 2020-11-09 | TCBI@2004-01-02 | TCBI | -0.02511 | 16.7% | -0.4198% | -4.9% |  |
| 2015-11-05 | LCI@2004-01-02 | LCI | -0.02565 | -16.3% | 0.4189% | 4.9% |  |
| 2017-12-05 | RVNC@2014-02-06 | RVNC | 0.01210 | 33.7% | 0.4072% | 4.8% |  |
| 2018-05-09 | SUP@2004-01-02 | SUP | 0.01753 | 22.9% | 0.4020% | 4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.10 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **43,794**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
