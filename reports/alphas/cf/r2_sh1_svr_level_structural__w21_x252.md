# r2_sh1_svr_level_structural__w21_x252

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 21; also residual on the stock's 252-session level Q_252: the recent level against the long-run one.

Family SH, catalogue idea SH1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.76** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.76 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 2.06 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.39 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.31 |
| Sharpe, net, traded one session later | 1.33 |
| Sharpe, net of the cost model ($100M) | 0.84 |
| annual return, net of 5 bps | 2.04% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.07% / 1.68% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.76 | 1.56 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.16 | 0.13 |
| residual Sharpe after momentum and reversal | 1.76 | 1.76 |
| Sharpe, gross, returns clipped at ±30% | 2.06 | 1.78 |
| rank IC x 100 | 0.05 | 0.08 |
| IC t-stat | 0.39 | 0.55 |
| P&L t-stat, gross, unsmoothed | 0.21 | 0.18 |
| Sharpe, gross, best-net half-life | 1.76 | 1.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.31 | 1.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.76 | **1.76** | 0.05 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.16 | 0.15 | 0.02 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.24 | -0.16 | 0.05 | 0.02 | 0.07 | -0.17 | 0.12 | -0.03 | -0.24 | 0.19 | -0.13 | 0.06 | -0.11 | -0.00 | -0.07 | 0.21 | 1.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.26 | 0.16 | -1.65% | 1.61% | 12.8% |
| 2 | -0.49 | 0.50 | -0.64% | 1.04% | 8.3% |
| 5 | 0.06 | 0.90 | 0.08% | 0.84% | 6.7% |
| 10 | 0.53 | 1.24 | 0.70% | 0.70% | 5.6% |
| 20 | 0.95 | 1.55 | 1.30% | 0.58% | 4.6% |
| 40 | 1.20 | 1.70 | 1.76% | 0.49% | 3.9% |
| 60 | 1.31 | 1.76 | 2.04% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.06 | 0.08 | 0.11 | 0.12 | 0.13 | 0.14 | 0.15 | 0.18 | 0.19 | 0.20 | 0.21 | 0.21 | 0.22 | 0.25 | 0.24 | 0.22 | 0.22 | 0.21 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.27 | 2.90 | 2.45 | 0.93 | -0.40 | 2.90 | 2.45 |
| 2023 | -0.16 | 0.51 | 0.05 | -0.74 | -2.25 | 0.51 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.76

- Top 1% of name-days: 4% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 2.06 (return a year 3.07% against 2.74%).
- Against the market: long side 1.07% a year (Sharpe 1.22), short side 1.68% (Sharpe 1.59; positive = its names lagged the market); long share 39%. Raw: long 1.96%, short 0.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.72% | 0.52 | 0.35 |
| mid | 16% | 0.43% | 0.36 | 0.34 |
| high | 58% | 1.59% | 1.84 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RXDX@2021-03-12 |  | -0.142% | -5.2% | 186 |
| SNTA@2007-02-06 | MDGL | -0.137% | -5.0% | 501 |
| OPHT@2013-09-25 |  | 0.102% | 3.7% | 374 |
| ARQT@2020-01-31 | ARQT | 0.101% | 3.7% | 250 |
| FRC@2010-12-09 |  | 0.099% | 3.6% | 333 |
| W@2014-10-02 | W | 0.099% | 3.6% | 501 |
| MOTV@2021-02-01 | FRGE | 0.094% | 3.4% | 63 |
| HYFM@2020-12-10 | HYFM | -0.092% | -3.4% | 125 |
| INDO@2019-12-19 | INDO | 0.092% | 3.4% | 149 |
| CENX@2004-01-02 | CENX | -0.088% | -3.2% | 479 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00167 | 165.7% | -0.2761% | -5.1% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00087 | 268.1% | -0.2322% | -4.3% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00063 | 198.9% | -0.1254% | -2.3% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00187 | 66.3% | 0.1238% | 2.3% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00142 | 81.8% | -0.1161% | -2.1% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00161 | 69.3% | 0.1113% | 2.0% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00096 | 109.2% | 0.1043% | 1.9% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00113 | -83.1% | -0.0943% | -1.7% | yes |
| 2022-08-09 | QTRX@2017-12-07 | QTRX | 0.00168 | -54.8% | -0.0918% | -1.7% |  |
| 2022-03-09 | BMBL@2021-02-11 | BMBL | 0.00199 | 41.9% | 0.0832% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: -123% of the gross P&L (10% of the absolute contributions); top 10 names: -67%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.52% against 0.21%).
- Against the market: long side 0.51% a year (Sharpe 0.70), short side -0.31% (Sharpe -0.42; positive = its names lagged the market); long share 250%. Raw: long 1.44%, short -1.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -158% | -0.33% | -0.33 | 0.35 |
| mid | -219% | -0.45% | -0.45 | 0.34 |
| high | 477% | 0.99% | 1.38 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | 0.100% | 48.2% | 501 |
| YMAB@2018-09-21 | YMAB | -0.099% | -48.0% | 210 |
| PAGS@2018-01-24 | PAGS | 0.090% | 43.3% | 501 |
| ACCD@2020-07-02 | ACCD | -0.079% | -38.1% | 501 |
| APLS@2017-11-09 | APLS | -0.074% | -36.0% | 501 |
| RSVA@2021-01-05 | ENVX | -0.074% | -35.9% | 499 |
| SPAR@2004-01-02 | SHYF | -0.073% | -35.4% | 501 |
| EBIX@2004-01-02 | EBIX | 0.073% | 35.1% | 482 |
| EGRX@2014-02-12 | EGRX | -0.071% | -34.1% | 501 |
| PHR@2019-07-18 | PHR | 0.071% | 34.1% | 479 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00099 | 118.4% | -0.1168% | -28.4% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00062 | 165.7% | -0.1027% | -25.0% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00095 | 97.0% | -0.0925% | -22.5% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00035 | 259.7% | -0.0904% | -22.0% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00102 | 87.5% | 0.0896% | 21.8% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00104 | 81.8% | -0.0849% | -20.6% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00098 | 82.8% | -0.0812% | -19.7% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00115 | -70.5% | 0.0811% | 19.7% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00074 | 99.7% | -0.0738% | -17.9% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00091 | -80.6% | -0.0736% | -17.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.03 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **1,030**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
