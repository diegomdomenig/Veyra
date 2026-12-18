# r2_fs88_line_item_withdrawal__is

As the main score, income-statement lines only (cogs, gross profit, operating income, R&D, SG&A).

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.47 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -262% / 41% / -80% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.46 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.66% / 1.79% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.06 | -0.04 |
| residual Sharpe after momentum and reversal | 0.47 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.32 |
| rank IC x 100 | 0.31 | 0.10 |
| IC t-stat | 1.46 | 0.56 |
| P&L t-stat, gross, unsmoothed | 0.17 | -0.14 |
| Sharpe, gross, best-net half-life | 0.40 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.47** | 0.00 | -0.07 | 0.01 |
| unsmoothed (h0) | 0.06 | 0.12 | 0.02 | -0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.04 | -0.02 | -0.00 | -0.03 | -0.05 | -0.01 | 0.09 | 0.04 | -0.01 | -0.01 | -0.07 | 0.00 | -0.06 | 0.02 | 0.02 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.06 | -0.55% | 0.55% | 4.4% |
| 2 | -0.20 | -0.02 | -0.69% | 0.43% | 3.4% |
| 5 | -0.15 | 0.02 | -0.53% | 0.40% | 3.2% |
| 10 | -0.15 | 0.02 | -0.50% | 0.36% | 2.9% |
| 20 | -0.10 | 0.07 | -0.33% | 0.34% | 2.7% |
| 40 | 0.08 | 0.26 | 0.24% | 0.31% | 2.4% |
| 60 | 0.23 | 0.40 | 0.63% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.39 | 0.32 | 0.26 | 0.27 | 0.28 | 0.33 | 0.35 | 0.27 | 0.25 | 0.25 | 0.25 | 0.25 | 0.26 | 0.30 | 0.25 | 0.22 | 0.21 | 0.28 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.16 | -0.13 | -0.29 | 1.15 | 0.72 | -0.13 | -0.29 |
| 2014 | 1.33 | -1.60 | -1.84 | -1.37 | -1.68 | -1.60 | -1.84 |
| 2015 | -0.27 | 0.54 | 0.35 | -0.04 | -0.26 | 0.54 | 0.35 |
| 2016 | -0.22 | -0.04 | -0.25 | 0.43 | 0.18 | -0.04 | -0.25 |
| 2017 | 0.95 | 1.35 | 1.19 | 1.15 | 0.97 | 1.35 | 1.19 |
| 2018 | -0.12 | 1.60 | 1.39 | 1.06 | 0.81 | 1.60 | 1.39 |
| 2019 | 0.91 | -0.18 | -0.40 | 0.38 | 0.08 | -0.18 | -0.40 |
| 2020 | 0.78 | 0.92 | 0.75 | -1.00 | -1.19 | 0.92 | 0.75 |
| 2021 | -0.52 | 0.29 | 0.09 | -0.46 | -0.67 | 0.29 | 0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: -262% of the gross P&L (41% of the absolute contributions); top 10 names: -80%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.11% against 1.12%).
- Against the market: long side -0.66% a year (Sharpe -0.49), short side 1.79% (Sharpe 0.62; positive = its names lagged the market); long share -58%. Raw: long 5.20%, short -4.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 123% | 1.37% | 0.73 | 0.23 |
| mid | -17% | -0.19% | -0.10 | 0.28 |
| high | -5% | -0.06% | -0.04 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FMI@2013-09-25 |  | -0.314% | -28.0% | 862 |
| ISIS@2004-01-02 | IONS | -0.205% | -18.3% | 2118 |
| NTN@2004-01-02 | BTX | 0.204% | 18.2% | 127 |
| ZGNX@2010-11-23 | ZGNX | -0.204% | -18.2% | 1574 |
| SGMS@2004-01-02 | SGMS | -0.202% | -18.0% | 2118 |
| SPAR@2004-01-02 | SHYF | -0.198% | -17.7% | 442 |
| AGS@2018-01-26 | AGS | 0.191% | 17.1% | 253 |
| WFR@2004-01-02 | SUNE | 0.180% | 16.1% | 605 |
| WMS@2014-07-25 | WMS | -0.178% | -15.9% | 1616 |
| REGI@2012-01-19 | REGI | -0.167% | -14.9% | 2098 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.01027 | 98.0% | -1.0068% | -9.0% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.02463 | -39.7% | 0.9772% | 8.7% |  |
| 2013-10-31 | CRR@2004-01-02 | CRR | -0.03365 | 28.3% | -0.9529% | -8.5% |  |
| 2017-09-19 | SNCR@2006-06-15 | SNCR | -0.02038 | -41.4% | 0.8431% | 7.5% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.01694 | 44.0% | -0.7458% | -6.7% |  |
| 2020-03-13 | PTIE@2004-01-02 | SAVA | -0.02790 | 26.7% | -0.7446% | -6.7% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | -0.01996 | 36.4% | -0.7273% | -6.5% |  |
| 2018-06-19 | FMI@2013-09-25 | FMI | -0.02486 | 28.5% | -0.7075% | -6.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00404 | 172.2% | -0.6953% | -6.2% |  |
| 2020-03-18 | AGS@2018-01-26 | AGS | -0.01659 | -41.3% | 0.6859% | 6.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: -1206% of the gross P&L (48% of the absolute contributions); top 10 names: -456%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.21% against 0.19%).
- Against the market: long side -0.10% a year (Sharpe -0.08), short side 0.30% (Sharpe 0.09; positive = its names lagged the market); long share -54%. Raw: long 3.10%, short -2.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 283% | 0.53% | 0.24 | 0.20 |
| mid | 69% | 0.13% | 0.05 | 0.24 |
| high | -251% | -0.47% | -0.24 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | 0.339% | 182.0% | 503 |
| FMI@2013-09-25 |  | -0.292% | -156.5% | 730 |
| TGI@2004-01-02 | TGI | -0.263% | -141.1% | 1822 |
| LC@2014-12-11 | LC | -0.262% | -140.5% | 740 |
| SGMS@2004-01-02 | SGMS | -0.258% | -138.2% | 1822 |
| CDE@2004-01-02 | CDE | 0.234% | 125.3% | 1321 |
| LCI@2004-01-02 | LCI | 0.229% | 123.0% | 1383 |
| IMMU@2004-01-02 |  | -0.209% | -112.0% | 864 |
| ISIS@2004-01-02 | IONS | -0.187% | -100.4% | 1822 |
| REGI@2012-01-19 | REGI | -0.183% | -98.1% | 1802 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-27 | SNCR@2006-06-15 | SNCR | -0.03787 | -46.0% | 1.7428% | 93.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.01706 | 98.0% | -1.6719% | -89.8% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | -0.03158 | 37.7% | -1.1895% | -63.9% |  |
| 2018-11-12 | LITE@2015-08-04 | LITE | -0.03432 | -33.0% | 1.1318% | 60.8% |  |
| 2020-02-04 | PBYI@2012-10-19 | PBYI | -0.03326 | 31.6% | -1.0507% | -56.4% |  |
| 2019-01-31 | VPRT@2005-09-30 | CMPR | -0.03707 | -28.3% | 1.0480% | 56.3% |  |
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.04050 | 25.9% | -1.0477% | -56.3% |  |
| 2017-06-23 | SNCR@2006-06-15 | SNCR | -0.02950 | 33.3% | -0.9834% | -52.8% |  |
| 2016-01-07 | WFR@2004-01-02 | SUNE | -0.02379 | -39.4% | 0.9371% | 50.3% |  |
| 2017-05-25 | BCRX@2004-01-02 | BCRX | -0.02953 | 31.2% | -0.9209% | -49.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.38 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **48,288**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
