# r2_sh1_svr_level_structural__ew10

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; exponentially weighted short and total volume (half-life 10 sessions, cut at 126 sessions) in place of the 21-session window: same centre, smoother edges.

Family SH, catalogue idea SH1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.88** |
| Sharpe, gross, unsmoothed | 1.36 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.95 / 1.37 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 2.00 / 1.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 10% / 10% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.79 |
| IC t-stat (Newey-West, 10 lags) | 2.34 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 2.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.83 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.53 |
| Sharpe, net, traded one session later | 1.54 |
| Sharpe, net of the cost model ($100M) | 1.20 |
| annual return, net of 5 bps | 2.91% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.00% / 1.60% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.88 | 1.46 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 1.36 | 1.03 |
| residual Sharpe after momentum and reversal | 1.95 | 1.79 |
| Sharpe, gross, returns clipped at ±30% | 2.00 | 1.53 |
| rank IC x 100 | 0.45 | 0.54 |
| IC t-stat | 2.34 | 2.43 |
| P&L t-stat, gross, unsmoothed | 1.83 | 1.44 |
| Sharpe, gross, best-net half-life | 1.88 | 1.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.53 | 1.20 |
| best-net half-life | 20 | 40 |
| style R² | 0.38 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.88 | **1.95** | 0.15 | 0.00 | 0.16 |
| unsmoothed (h0) | 1.36 | 1.37 | 0.12 | -0.02 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.33 | -0.30 | 0.03 | 0.07 | -0.04 | -0.34 | 0.35 | -0.05 | -0.16 | 0.32 | -0.21 | 0.11 | 0.10 | 0.08 | -0.05 | 0.38 | 1.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.51 | 1.36 | 0.92% | 1.29% | 10.2% |
| 2 | 0.97 | 1.54 | 1.77% | 0.79% | 6.3% |
| 5 | 1.24 | 1.71 | 2.28% | 0.61% | 4.8% |
| 10 | 1.43 | 1.84 | 2.66% | 0.50% | 4.0% |
| 20 | 1.53 | 1.88 | 2.91% | 0.42% | 3.3% |
| 40 | 1.51 | 1.82 | 2.97% | 0.36% | 2.9% |
| 60 | 1.43 | 1.73 | 2.87% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.46 | 0.48 | 0.52 | 0.53 | 0.55 | 0.52 | 0.53 | 0.54 | 0.55 | 0.55 | 0.54 | 0.52 | 0.51 | 0.54 | 0.53 | 0.53 | 0.54 | 0.54 | 0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.63 | 2.55 | 2.21 | 2.03 | 1.22 | 2.55 | 2.21 |
| 2023 | 0.27 | 1.11 | 0.75 | 0.59 | -0.31 | 1.11 | 0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.88

- Top 1% of name-days: 7% of the gross P&L (10% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 2.00 (return a year 3.73% against 3.58%).
- Against the market: long side 2.00% a year (Sharpe 2.08), short side 1.60% (Sharpe 1.52; positive = its names lagged the market); long share 56%. Raw: long 2.89%, short 0.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 1.41% | 0.89 | 0.34 |
| mid | 24% | 0.86% | 0.58 | 0.34 |
| high | 37% | 1.31% | 1.05 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.150% | -4.2% | 501 |
| CVNA@2017-04-28 | CVNA | 0.106% | 3.0% | 481 |
| YNDX@2011-05-24 |  | -0.081% | -2.3% | 40 |
| ARQT@2020-01-31 | ARQT | 0.073% | 2.0% | 250 |
| GSAH@2018-07-30 | VRT | 0.071% | 2.0% | 501 |
| FRC@2010-12-09 |  | 0.069% | 1.9% | 333 |
| KOD@2018-10-04 | KOD | 0.068% | 1.9% | 40 |
| STNG@2010-03-31 | STNG | 0.068% | 1.9% | 501 |
| OPHT@2013-09-25 |  | 0.067% | 1.9% | 374 |
| RDFN@2017-07-28 | RDFN | 0.066% | 1.8% | 420 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00092 | 268.1% | -0.2465% | -3.5% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00115 | 67.7% | 0.0776% | 1.1% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00082 | 93.9% | 0.0766% | 1.1% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00095 | -80.4% | 0.0765% | 1.1% | yes |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00113 | 66.3% | 0.0752% | 1.1% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00028 | 259.7% | -0.0728% | -1.0% |  |
| 2022-12-01 | GIII@2004-01-02 | GIII | 0.00160 | -44.7% | -0.0714% | -1.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00035 | 198.9% | -0.0692% | -1.0% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00082 | -83.1% | -0.0681% | -1.0% | yes |
| 2022-08-09 | QTRX@2017-12-07 | QTRX | 0.00121 | -54.8% | -0.0661% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.36

- Top 1% of name-days: -6% of the gross P&L (10% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.53 (return a year 2.71% against 2.45%).
- Against the market: long side 1.67% a year (Sharpe 1.78), short side 0.78% (Sharpe 0.81; positive = its names lagged the market); long share 68%. Raw: long 2.60%, short -0.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.95% | 0.65 | 0.35 |
| mid | 15% | 0.37% | 0.26 | 0.34 |
| high | 46% | 1.14% | 0.97 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| YMAB@2018-09-21 | YMAB | -0.089% | -3.6% | 210 |
| FRC@2010-12-09 |  | 0.088% | 3.6% | 333 |
| PRTA@2012-12-21 | PRTA | 0.087% | 3.5% | 501 |
| SNTA@2007-02-06 | MDGL | -0.082% | -3.3% | 501 |
| APLS@2017-11-09 | APLS | -0.081% | -3.3% | 501 |
| OMI@2004-01-02 | OMI | 0.079% | 3.2% | 501 |
| ARQT@2020-01-31 | ARQT | 0.076% | 3.1% | 250 |
| SPAR@2004-01-02 | SHYF | -0.070% | -2.9% | 501 |
| BLI@2004-01-02 | BIG | 0.070% | 2.8% | 461 |
| ACMR@2017-11-03 | ACMR | 0.068% | 2.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00050 | 259.7% | -0.1301% | -2.7% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00046 | 268.1% | -0.1234% | -2.5% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00051 | 198.9% | -0.1010% | -2.1% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00077 | 118.4% | -0.0909% | -1.9% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00092 | 87.5% | 0.0809% | 1.7% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00092 | -80.6% | -0.0739% | -1.5% | yes |
| 2022-12-01 | GIII@2004-01-02 | GIII | 0.00159 | -44.7% | -0.0712% | -1.5% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00087 | 79.2% | -0.0689% | -1.4% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00112 | -61.5% | -0.0688% | -1.4% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00102 | 66.3% | 0.0678% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.42 | 0.94 |

## Trials

Trials in this window, every evaluation counted: **1,016**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
