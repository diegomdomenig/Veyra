# r2_xs18_ea_drift_news_silence__noconly

SEC seasonal surprise S (mean cross-sectional z of a new eps_sue / revenue_sue, release-dated) from two sessions after the release, releases without a Benzinga consensus only, no multiplier.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.25 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.43 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 49% / -46% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.70 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.84% |
| daily turnover | 4.8% |
| cost-model cost a year | 2.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.06% / 1.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.42 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.13 | 0.34 |
| residual Sharpe after momentum and reversal | 0.25 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.47 |
| rank IC x 100 | 0.08 | 0.09 |
| IC t-stat | 1.70 | 1.74 |
| P&L t-stat, gross, unsmoothed | 0.41 | 1.05 |
| Sharpe, gross, best-net half-life | 0.35 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.29 |
| best-net half-life | 20 | 20 |
| style R² | 0.09 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.35 | **0.25** | 0.26 | 0.03 | 0.06 |
| unsmoothed (h0) | 0.13 | 0.06 | 0.20 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.06 | 0.02 | 0.03 | -0.00 | -0.02 | 0.22 | -0.04 | 0.16 | 0.02 | -0.13 | -0.13 | -0.09 | -0.11 | 0.21 | 0.09 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.13 | -1.79% | 2.39% | 19.0% |
| 2 | -0.05 | 0.23 | -0.33% | 1.54% | 12.2% |
| 5 | -0.02 | 0.22 | -0.12% | 1.19% | 9.4% |
| 10 | 0.14 | 0.33 | 0.76% | 0.80% | 6.3% |
| 20 | 0.18 | 0.35 | 0.84% | 0.60% | 4.8% |
| 40 | 0.16 | 0.34 | 0.69% | 0.47% | 3.8% |
| 60 | 0.11 | 0.28 | 0.44% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.06 | 0.07 | 0.11 | 0.10 | 0.11 | 0.11 | 0.12 | 0.17 | 0.16 | 0.16 | 0.15 | 0.15 | 0.13 | 0.16 | 0.18 | 0.11 | 0.07 | 0.10 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 0.98 | 0.60 | 1.54 | 0.50 | 0.98 | 0.60 |
| 2013 | 0.00 | -0.91 | -1.23 | 0.16 | -0.72 | -0.91 | -1.23 |
| 2014 | 0.00 | 0.78 | 0.55 | 0.15 | -0.62 | 0.78 | 0.55 |
| 2015 | 0.27 | 1.12 | 0.91 | 0.14 | -0.27 | 1.12 | 0.91 |
| 2016 | -0.07 | -0.10 | -0.26 | -0.53 | -0.95 | -0.10 | -0.26 |
| 2017 | 0.01 | 1.73 | 1.52 | 0.70 | 0.28 | 1.73 | 1.52 |
| 2018 | 0.23 | 1.61 | 1.44 | -0.05 | -0.47 | 1.61 | 1.44 |
| 2019 | -0.18 | -1.89 | -2.08 | -0.96 | -1.41 | -1.89 | -2.08 |
| 2020 | 0.05 | 0.46 | 0.30 | 0.54 | 0.27 | 0.46 | 0.30 |
| 2021 | 0.01 | 0.20 | 0.08 | 0.26 | 0.04 | 0.20 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.35

- Top 1% of name-days: 63% of the gross P&L (49% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.93% against 1.69%).
- Against the market: long side 0.06% a year (Sharpe 0.02), short side 1.52% (Sharpe 0.37; positive = its names lagged the market); long share 4%. Raw: long 7.94%, short -6.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.92% | 0.29 | 0.42 |
| mid | 28% | 0.47% | 0.16 | 0.32 |
| high | 18% | 0.30% | 0.12 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDUS@2014-06-06 | RDUS | 0.528% | 31.2% | 1611 |
| VYGR@2015-11-11 | VYGR | -0.322% | -19.1% | 412 |
| AXK@2004-01-02 | AXDX | -0.320% | -18.9% | 1293 |
| GHQ@2008-03-20 | IRDM | 0.302% | 17.9% | 1930 |
| TEN@2004-01-02 | TEN | -0.273% | -16.1% | 1991 |
| URBN@2004-01-02 | URBN | -0.260% | -15.4% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.253% | 14.9% | 2358 |
| BBIO@2019-06-27 | BBIO | -0.239% | -14.1% | 288 |
| RYTM@2017-10-05 | RYTM | -0.228% | -13.5% | 417 |
| NCS@2004-01-02 | CNR | -0.226% | -13.4% | 619 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.06861 | -44.3% | 3.0393% | 18.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00707 | 295.4% | -2.0882% | -12.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.01228 | 145.0% | 1.7802% | 10.5% |  |
| 2021-08-09 | LCA@2019-06-06 | GNOG | -0.03348 | 50.8% | -1.7002% | -10.1% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.02606 | 59.9% | -1.5608% | -9.2% |  |
| 2019-05-09 | TEN@2004-01-02 | TEN | 0.03982 | -37.5% | -1.4926% | -8.8% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | -0.02936 | 47.1% | -1.3836% | -8.2% |  |
| 2018-05-11 | TTD@2016-09-21 | TTD | 0.02983 | 43.4% | 1.2944% | 7.7% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.04060 | 28.1% | -1.1396% | -6.7% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.02285 | 49.0% | 1.1188% | 6.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -69% of the gross P&L (24% of the absolute contributions); top 10 names: 222%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 1.03% against 0.81%).
- Against the market: long side -0.87% a year (Sharpe -0.17), short side 1.55% (Sharpe 0.31; positive = its names lagged the market); long share -128%. Raw: long 6.12%, short -5.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 263% | 2.13% | 0.47 | 0.37 |
| mid | -106% | -0.85% | -0.24 | 0.27 |
| high | -57% | -0.46% | -0.14 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDUS@2014-06-06 | RDUS | 0.847% | 104.6% | 1034 |
| APPY@2007-08-28 | RIOT | -0.636% | -78.6% | 129 |
| RSC@2004-01-02 | REX | 0.467% | 57.7% | 353 |
| XBIT@2015-04-15 | XBIT | 0.418% | 51.6% | 153 |
| NTN@2004-01-02 | BTX | 0.401% | 49.5% | 63 |
| CMTL@2004-01-02 | CMTL | -0.344% | -42.5% | 176 |
| KNDI@2008-03-18 | KNDI | -0.342% | -42.2% | 488 |
| BEAT@2008-03-19 | BEAT | 0.336% | 41.5% | 590 |
| NHTC@2015-02-17 | NHTC | 0.325% | 40.2% | 239 |
| GHQ@2008-03-20 | IRDM | 0.323% | 39.9% | 80 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.07046 | -44.3% | 3.1211% | 38.6% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.15131 | 20.1% | 3.0340% | 37.5% |  |
| 2015-04-27 | AKN@2004-11-24 | AKRX | 0.13414 | -22.0% | -2.9480% | -36.5% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.05262 | -55.7% | -2.9316% | -36.2% |  |
| 2018-09-07 | APPY@2007-08-28 | RIOT | 0.07269 | -24.3% | -1.7662% | -21.8% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.02873 | 59.9% | -1.7207% | -21.3% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | -0.03360 | 50.7% | -1.7032% | -21.1% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.03057 | 53.0% | 1.6197% | 20.0% |  |
| 2021-12-31 | MBI@2004-01-02 | MBI | 0.08727 | 18.2% | 1.5874% | 19.6% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | -0.03334 | 47.1% | -1.5716% | -19.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.03 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **27,512**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
