# r2_xs21_ea_insider_contra_response__sell

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); abnormal sales (IS_15 above its seasonal mean) after R > 0, x = -ln(1 + bps) / 2; DEC(x, 40) (the sale leg alone).

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -230% / 22% / 24% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.91 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.85 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.60 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.83% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / -0.33% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.33 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.27 | 0.33 |
| residual Sharpe after momentum and reversal | 0.61 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.24 |
| rank IC x 100 | 0.40 | 0.25 |
| IC t-stat | 2.91 | 2.15 |
| P&L t-stat, gross, unsmoothed | 0.85 | 1.04 |
| Sharpe, gross, best-net half-life | -0.13 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.29 |
| best-net half-life | 40 | 20 |
| style R² | 0.61 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.27 | **0.61** | -0.24 | 0.02 | 0.38 |
| unsmoothed (h0) | 0.27 | 0.61 | -0.24 | 0.02 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.15 | -0.04 | -0.05 | 0.01 | 0.14 | -0.72 | 0.01 | -0.36 | -0.17 | 0.33 | 0.32 | 0.16 | 0.24 | -0.26 | 0.61 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | 0.27 | -1.07% | 1.31% | 10.4% |
| 2 | -0.60 | 0.06 | -1.05% | 0.91% | 7.2% |
| 5 | -0.58 | -0.05 | -1.01% | 0.67% | 5.4% |
| 10 | -0.52 | -0.08 | -0.92% | 0.52% | 4.1% |
| 20 | -0.46 | -0.09 | -0.83% | 0.42% | 3.3% |
| 40 | -0.45 | -0.13 | -0.83% | 0.35% | 2.8% |
| 60 | -0.47 | -0.16 | -0.87% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.35 | 0.31 | 0.29 | 0.32 | 0.29 | 0.26 | 0.27 | 0.29 | 0.30 | 0.32 | 0.31 | 0.34 | 0.34 | 0.35 | 0.31 | 0.30 | 0.32 | 0.39 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | 1.24 | 0.18 | 1.24 | 0.18 | 0.63 | 0.18 |
| 2013 | 0.75 | 0.28 | -1.05 | 0.28 | -1.05 | 0.64 | 0.13 |
| 2014 | 0.54 | -0.12 | -1.40 | -0.12 | -1.40 | 0.33 | -0.17 |
| 2015 | 0.99 | -0.30 | -1.26 | -0.30 | -1.26 | -1.14 | -1.49 |
| 2016 | -0.43 | 0.55 | -0.55 | 0.55 | -0.55 | 1.20 | 0.84 |
| 2017 | 0.09 | -0.14 | -1.37 | -0.14 | -1.37 | -0.52 | -0.97 |
| 2018 | 0.46 | -0.24 | -1.23 | -0.24 | -1.23 | -1.12 | -1.49 |
| 2019 | 0.23 | 1.85 | 0.89 | 1.85 | 0.89 | 1.19 | 0.83 |
| 2020 | 0.65 | 0.78 | 0.27 | 0.78 | 0.27 | -0.15 | -0.35 |
| 2021 | 0.01 | -1.11 | -1.81 | -1.11 | -1.81 | -1.52 | -1.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.27

- Top 1% of name-days: -230% of the gross P&L (22% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.33% against 0.49%).
- Against the market: long side 0.47% a year (Sharpe 0.37), short side 0.04% (Sharpe 0.02; positive = its names lagged the market); long share 92%. Raw: long 8.33%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.22% | 0.26 | 0.29 |
| mid | -22% | -0.11% | -0.10 | 0.33 |
| high | 76% | 0.37% | 0.35 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.058% | 11.9% | 2014 |
| FLWS@2004-01-02 | FLWS | 0.052% | 10.7% | 588 |
| GIII@2004-01-02 | GIII | 0.051% | 10.5% | 2517 |
| SPWH@2014-04-17 | SPWH | -0.051% | -10.5% | 464 |
| APOL@2004-01-02 |  | 0.048% | 9.8% | 1298 |
| CYRX@2015-07-24 | CYRX | -0.045% | -9.3% | 588 |
| JBLU@2004-01-02 | JBLU | 0.045% | 9.3% | 2434 |
| CD@2004-01-02 | CAR | 0.043% | 8.9% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.043% | -8.8% | 2517 |
| DAR@2004-01-02 | DAR | -0.043% | -8.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00897 | -48.4% | 0.4346% | 8.9% |  |
| 2015-07-22 | CZR@2012-02-08 | CZR | -0.00968 | -40.6% | 0.3934% | 8.1% |  |
| 2021-02-02 | VRNT@2004-01-02 | VRNT | -0.01056 | -32.9% | 0.3469% | 7.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00303 | -92.8% | 0.2812% | 5.8% | yes |
| 2019-07-25 | QSII@2004-01-02 | NXGN | -0.00981 | -21.7% | 0.2130% | 4.4% |  |
| 2020-10-29 | FLWS@2004-01-02 | FLWS | -0.01295 | -15.3% | 0.1977% | 4.1% |  |
| 2016-01-28 | ICPT@2012-10-11 | ICPT | -0.01876 | -9.9% | 0.1851% | 3.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00184 | 95.2% | -0.1751% | -3.6% |  |
| 2015-07-21 | CZR@2012-02-08 | CZR | -0.00767 | 22.4% | -0.1722% | -3.5% |  |
| 2012-04-18 | HLEX@2004-01-02 | CHSI | -0.00488 | 34.1% | -0.1666% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.24 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **43,192**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
