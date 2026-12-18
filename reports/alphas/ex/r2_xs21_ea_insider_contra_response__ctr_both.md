# r2_xs21_ea_insider_contra_response__ctr_both

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); contra buys (R < 0) x = ln((1 + bps) / 2) (1 + |EAR2| / sigma63 / 3) (IN1's signed size); abnormal sales (IS_15 above its seasonal mean) after R > 0, x = -ln(1 + bps) / 2; DEC(x, 40).

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.96 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 21% / 30% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 3.11 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.91 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / -0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.61 | 0.61 |
| residual Sharpe after momentum and reversal | 0.96 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.50 |
| rank IC x 100 | 0.38 | 0.18 |
| IC t-stat | 3.11 | 1.66 |
| P&L t-stat, gross, unsmoothed | 1.91 | 1.90 |
| Sharpe, gross, best-net half-life | 0.22 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.12 |
| best-net half-life | 20 | 10 |
| style R² | 0.41 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.61 | **0.96** | -0.15 | -0.03 | 0.22 |
| unsmoothed (h0) | 0.61 | 0.96 | -0.15 | -0.03 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.11 | 0.01 | -0.02 | -0.02 | 0.10 | -0.57 | 0.11 | -0.26 | -0.17 | 0.23 | 0.22 | 0.04 | 0.15 | -0.17 | 0.41 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.61 | -0.71% | 1.36% | 10.8% |
| 2 | -0.40 | 0.42 | -0.59% | 0.95% | 7.5% |
| 5 | -0.32 | 0.35 | -0.46% | 0.71% | 5.6% |
| 10 | -0.26 | 0.29 | -0.37% | 0.55% | 4.3% |
| 20 | -0.25 | 0.22 | -0.36% | 0.44% | 3.5% |
| 40 | -0.30 | 0.13 | -0.43% | 0.37% | 2.9% |
| 60 | -0.33 | 0.07 | -0.49% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.35 | 0.29 | 0.27 | 0.27 | 0.24 | 0.25 | 0.25 | 0.27 | 0.29 | 0.31 | 0.34 | 0.39 | 0.39 | 0.40 | 0.39 | 0.38 | 0.37 | 0.43 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 1.94 | 0.68 | 1.94 | 0.68 | 0.85 | 0.27 |
| 2013 | 0.62 | -0.25 | -1.73 | -0.25 | -1.73 | 0.15 | -0.46 |
| 2014 | 0.53 | -0.27 | -1.72 | -0.27 | -1.72 | 0.66 | 0.06 |
| 2015 | 0.89 | 0.78 | -0.42 | 0.78 | -0.42 | -0.11 | -0.63 |
| 2016 | -0.26 | 0.16 | -1.03 | 0.16 | -1.03 | 0.64 | 0.11 |
| 2017 | 0.29 | 0.49 | -0.96 | 0.49 | -0.96 | 0.07 | -0.50 |
| 2018 | 0.22 | -0.02 | -1.26 | -0.02 | -1.26 | -0.37 | -0.94 |
| 2019 | 0.26 | 2.16 | 1.03 | 2.16 | 1.03 | 1.31 | 0.80 |
| 2020 | 0.23 | 1.47 | 0.78 | 1.47 | 0.78 | 0.72 | 0.41 |
| 2021 | 0.42 | -0.72 | -1.58 | -0.72 | -1.58 | -1.47 | -1.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.61

- Top 1% of name-days: 2% of the gross P&L (21% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.76% against 0.91%).
- Against the market: long side 0.60% a year (Sharpe 0.61), short side 0.32% (Sharpe 0.21; positive = its names lagged the market); long share 65%. Raw: long 8.47%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.59% | 0.58 | 0.30 |
| mid | -11% | -0.10% | -0.09 | 0.32 |
| high | 45% | 0.41% | 0.48 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | 0.061% | 6.7% | 1970 |
| CRR@2004-01-02 | CRR | 0.048% | 5.3% | 1721 |
| DECK@2004-01-02 | DECK | 0.045% | 5.0% | 2517 |
| FOSL@2004-01-02 | FOSL | 0.045% | 4.9% | 2053 |
| FLWS@2004-01-02 | FLWS | 0.038% | 4.1% | 588 |
| LE@2014-04-07 | LE | -0.038% | -4.1% | 1701 |
| MTSC@2004-01-02 |  | 0.037% | 4.1% | 2348 |
| ICPT@2012-10-11 | ICPT | 0.037% | 4.1% | 2014 |
| WFR@2004-01-02 | SUNE | 0.036% | 4.0% | 671 |
| SCH@2004-01-02 | SCHW | -0.035% | -3.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-22 | CZR@2012-02-08 | CZR | -0.00751 | -40.6% | 0.3053% | 3.4% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00624 | -48.4% | 0.3023% | 3.3% |  |
| 2021-02-02 | VRNT@2004-01-02 | VRNT | -0.00832 | -32.9% | 0.2733% | 3.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00239 | -92.8% | 0.2219% | 2.5% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00206 | 95.1% | 0.1955% | 2.2% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00478 | 39.7% | -0.1898% | -2.1% |  |
| 2020-10-29 | HOME@2016-08-04 | HOME | 0.00818 | -22.3% | -0.1825% | -2.0% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | -0.00525 | -34.4% | 0.1809% | 2.0% |  |
| 2017-01-25 | VIVO@2004-01-02 | VIVO | -0.00814 | -22.2% | 0.1806% | 2.0% |  |
| 2019-07-25 | QSII@2004-01-02 | NXGN | -0.00814 | -21.7% | 0.1768% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.24 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **43,864**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
