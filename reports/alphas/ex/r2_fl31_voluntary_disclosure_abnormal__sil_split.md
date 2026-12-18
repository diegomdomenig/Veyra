# r2_fl31_voluntary_disclosure_abnormal__sil_split

FL31 silence by item, each against its own habit: the mean of the cross-sectional ranks of Reg FD silence (7.01 8-Ks) and other-events silence (8.01 8-Ks), each -min(sessions since the firm's last such 8-K / its median gap over the 480 sessions to that filing, 5) among firms with 6+ such 8-Ks on rows t-504 .. t-1; a firm covered by one takes that rank (others neutral).

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.85 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.78 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 17% / 3% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 2.69 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.00% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / 1.40% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.76 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.70 | 0.54 |
| residual Sharpe after momentum and reversal | 0.85 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.68 |
| rank IC x 100 | 0.12 | 0.10 |
| IC t-stat | 2.69 | 2.19 |
| P&L t-stat, gross, unsmoothed | 2.30 | 1.74 |
| Sharpe, gross, best-net half-life | 0.88 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.88 | **0.85** | 0.06 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.70 | 0.67 | 0.04 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | -0.10 | -0.05 | 0.11 | -0.21 | 0.12 | 0.00 | 0.09 | 0.09 | -0.05 | -0.08 | 0.01 | -0.10 | -0.00 | 0.09 | 0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.70 | -0.50% | 1.52% | 12.0% |
| 2 | 0.05 | 0.75 | 0.09% | 1.01% | 8.0% |
| 5 | 0.17 | 0.76 | 0.30% | 0.80% | 6.4% |
| 10 | 0.26 | 0.77 | 0.47% | 0.65% | 5.2% |
| 20 | 0.38 | 0.81 | 0.69% | 0.52% | 4.1% |
| 40 | 0.48 | 0.84 | 0.88% | 0.41% | 3.3% |
| 60 | 0.54 | 0.88 | 1.00% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.12 | 0.13 | 0.14 | 0.15 | 0.14 | 0.12 | 0.10 | 0.10 | 0.12 | 0.13 | 0.14 | 0.13 | 0.13 | 0.13 | 0.15 | 0.13 | 0.13 | 0.12 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.96 | 0.63 | 0.83 | -0.35 | 0.96 | 0.63 |
| 2013 | -0.04 | -0.18 | -0.57 | -0.28 | -1.49 | -0.18 | -0.57 |
| 2014 | 0.05 | 1.65 | 1.30 | 0.44 | -0.86 | 1.65 | 1.30 |
| 2015 | 0.02 | 0.78 | 0.43 | 0.57 | -0.43 | 0.78 | 0.43 |
| 2016 | 0.29 | 2.16 | 1.84 | 2.05 | 1.14 | 2.16 | 1.84 |
| 2017 | 0.03 | -0.50 | -0.84 | -0.80 | -1.90 | -0.50 | -0.84 |
| 2018 | 0.35 | 0.99 | 0.63 | 1.53 | 0.60 | 0.99 | 0.63 |
| 2019 | 0.10 | 0.67 | 0.31 | 0.52 | -0.46 | 0.67 | 0.31 |
| 2020 | -0.08 | 0.61 | 0.28 | -0.03 | -0.79 | 0.61 | 0.28 |
| 2021 | 0.36 | 1.27 | 1.01 | 1.75 | 0.97 | 1.27 | 1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.88

- Top 1% of name-days: 15% of the gross P&L (17% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.32% against 1.62%).
- Against the market: long side 0.20% a year (Sharpe 0.13), short side 1.40% (Sharpe 0.82; positive = its names lagged the market); long share 13%. Raw: long 8.07%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 1.28% | 1.06 | 0.30 |
| mid | -1% | -0.02% | -0.01 | 0.31 |
| high | 22% | 0.36% | 0.30 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.095% | 5.9% | 695 |
| TDG@2006-03-15 | TDG | -0.078% | -4.8% | 2517 |
| THO@2004-01-02 | THO | 0.078% | 4.8% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.076% | 4.7% | 1951 |
| LRCX@2004-01-02 | LRCX | 0.072% | 4.5% | 1458 |
| SGMS@2004-01-02 | SGMS | -0.072% | -4.4% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.069% | 4.2% | 1609 |
| LCC@2005-09-27 | AAL | -0.068% | -4.2% | 2516 |
| CRC@2014-12-01 | CRC | -0.068% | -4.2% | 864 |
| AMC@2013-12-18 | AMC | -0.063% | -3.9% | 1305 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00400 | 295.4% | 1.1821% | 7.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00391 | 199.7% | 0.7817% | 4.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00482 | 92.5% | -0.4456% | -2.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00475 | 86.9% | 0.4122% | 2.5% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00500 | 72.7% | -0.3633% | -2.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00381 | 83.0% | 0.3157% | 2.0% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00411 | 71.9% | -0.2959% | -1.8% |  |
| 2021-08-09 | LCA@2019-06-06 | GNOG | -0.00579 | 50.8% | -0.2940% | -1.8% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | 0.00451 | -64.7% | -0.2917% | -1.8% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00450 | -62.9% | 0.2834% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.70

- Top 1% of name-days: 42% of the gross P&L (12% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.07% against 1.27%).
- Against the market: long side -0.08% a year (Sharpe -0.05), short side 1.33% (Sharpe 0.75; positive = its names lagged the market); long share -6%. Raw: long 7.79%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 1.06% | 0.90 | 0.29 |
| mid | 13% | 0.16% | 0.13 | 0.30 |
| high | 3% | 0.04% | 0.04 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.120% | 9.5% | 583 |
| SM@2004-01-02 | SM | 0.116% | 9.2% | 2294 |
| NLNK@2011-11-11 | NLNK | -0.094% | -7.4% | 1049 |
| SAGE@2014-07-18 | SAGE | 0.080% | 6.3% | 1130 |
| VIA.B@2004-01-02 | VIAC | 0.075% | 5.9% | 884 |
| OSTK@2004-01-02 | OSTK | 0.075% | 5.9% | 958 |
| ITCI@2014-01-31 | ITCI | -0.071% | -5.6% | 1595 |
| BCRX@2004-01-02 | BCRX | 0.068% | 5.4% | 987 |
| LRCX@2004-01-02 | LRCX | 0.067% | 5.3% | 1377 |
| KSS@2004-01-02 | KSS | 0.066% | 5.2% | 1043 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00496 | 230.9% | 1.1462% | 9.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00283 | 193.5% | -0.5482% | -4.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00219 | 199.7% | 0.4380% | 3.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00182 | 172.2% | -0.3131% | -2.5% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00363 | -85.4% | -0.3100% | -2.5% | yes |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00430 | 71.9% | 0.3096% | 2.4% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00358 | 81.4% | 0.2913% | 2.3% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00353 | 81.6% | 0.2881% | 2.3% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00460 | -61.3% | 0.2820% | 2.2% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00386 | 71.9% | -0.2776% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.09 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **33,140**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
