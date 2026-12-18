# r2_xs23_ea_surprise_x_cgo__xlt_unmatch

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; SURP on releases whose sign does not match OW38's main score (the complement of __xlt_match); decayed over 60 sessions from a+1, truncated at a+50 (decision 12).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.09** |
| Sharpe, gross, unsmoothed | -0.38 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.10 / -0.54 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.17 / -0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1045% / 20% / -188% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 2.96 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / -0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.18 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.38 | -0.34 |
| residual Sharpe after momentum and reversal | -0.10 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.26 |
| rank IC x 100 | 0.18 | 0.16 |
| IC t-stat | 2.96 | 2.67 |
| P&L t-stat, gross, unsmoothed | -1.15 | -1.02 |
| Sharpe, gross, best-net half-life | 0.09 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.09 | **-0.10** | 0.25 | -0.01 | 0.26 |
| unsmoothed (h0) | -0.38 | -0.54 | 0.20 | -0.03 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.10 | 0.06 | 0.06 | -0.06 | 0.08 | 0.46 | 0.01 | 0.27 | 0.10 | -0.23 | -0.21 | -0.16 | -0.15 | 0.27 | 0.27 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | -0.38 | -2.76% | 1.60% | 12.7% |
| 2 | -0.78 | -0.23 | -1.81% | 1.04% | 8.3% |
| 5 | -0.57 | -0.12 | -1.26% | 0.76% | 6.1% |
| 10 | -0.49 | -0.11 | -1.07% | 0.59% | 4.7% |
| 20 | -0.41 | -0.08 | -0.90% | 0.48% | 3.8% |
| 40 | -0.28 | 0.02 | -0.60% | 0.40% | 3.2% |
| 60 | -0.19 | 0.09 | -0.42% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.18 | 0.19 | 0.18 | 0.22 | 0.24 | 0.22 | 0.21 | 0.21 | 0.21 | 0.19 | 0.19 | 0.15 | 0.17 | 0.17 | 0.18 | 0.18 | 0.18 | 0.17 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | -1.68 | -1.89 | -2.18 | -2.62 | -1.68 | -1.89 |
| 2013 | 0.31 | 0.13 | -0.30 | 1.19 | 0.10 | 0.13 | -0.30 |
| 2014 | 0.04 | 1.47 | 1.03 | 0.48 | -0.60 | 1.47 | 1.03 |
| 2015 | 0.42 | 1.73 | 1.41 | 1.21 | 0.31 | 1.73 | 1.41 |
| 2016 | 0.25 | -2.95 | -3.24 | -2.44 | -3.25 | -2.95 | -3.24 |
| 2017 | 0.36 | 2.16 | 1.85 | 0.46 | -0.48 | 2.16 | 1.85 |
| 2018 | 0.32 | 1.74 | 1.45 | 0.54 | -0.36 | 1.74 | 1.45 |
| 2019 | -0.24 | -0.92 | -1.21 | -1.25 | -2.12 | -0.92 | -1.21 |
| 2020 | 0.18 | 0.25 | 0.02 | -0.61 | -1.22 | 0.25 | 0.02 |
| 2021 | 0.17 | 0.14 | -0.11 | -0.21 | -0.80 | 0.14 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.09

- Top 1% of name-days: -1045% of the gross P&L (20% of the absolute contributions); top 10 names: -188%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.34% against 0.19%).
- Against the market: long side 0.20% a year (Sharpe 0.13), short side -0.02% (Sharpe -0.01; positive = its names lagged the market); long share 112%. Raw: long 7.85%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -41% | -0.08% | -0.06 | 0.34 |
| mid | 203% | 0.38% | 0.31 | 0.33 |
| high | -61% | -0.11% | -0.10 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.115% | -61.3% | 1683 |
| BLNK@2018-02-14 | BLNK | -0.104% | -55.6% | 336 |
| CYBX@2004-01-02 | LIVN | 0.089% | 47.6% | 2407 |
| TSRO@2012-06-28 |  | -0.087% | -46.5% | 1407 |
| SHOP@2015-05-21 | SHOP | 0.078% | 41.7% | 1407 |
| FIVN@2014-04-04 | FIVN | 0.076% | 40.6% | 1298 |
| ENDP@2004-01-02 | ENDP | -0.074% | -39.5% | 1610 |
| MOV@2004-01-02 | MOV | -0.073% | -39.0% | 2407 |
| SGMS@2004-01-02 | SGMS | -0.073% | -38.7% | 2365 |
| STRP@2013-08-01 |  | -0.070% | -37.6% | 565 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00842 | 85.8% | 0.7229% | 38.6% |  |
| 2012-06-11 | MOV@2004-01-02 | MOV | 0.11555 | -5.4% | -0.6237% | -33.3% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.12679 | 4.6% | -0.5801% | -31.0% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.10272 | 5.6% | 0.5726% | 30.6% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.11334 | -5.0% | 0.5715% | 30.5% |  |
| 2012-06-29 | MOV@2004-01-02 | MOV | 0.09723 | 5.2% | 0.5070% | 27.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00416 | 108.0% | -0.4496% | -24.0% |  |
| 2012-07-27 | OCZ@2010-04-23 | OCZ | -0.01436 | 30.1% | -0.4330% | -23.1% |  |
| 2012-06-21 | ALOG@2004-01-02 | ALOG | -0.10261 | -4.2% | 0.4314% | 23.0% |  |
| 2012-06-19 | MOV@2004-01-02 | MOV | 0.10414 | 4.1% | 0.4287% | 22.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.38

- Top 1% of name-days: 306% of the gross P&L (17% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -0.70% against -0.92%).
- Against the market: long side -0.21% a year (Sharpe -0.11), short side -0.73% (Sharpe -0.36; positive = its names lagged the market); long share 22%. Raw: long 7.45%, short -8.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | -0.75% | -0.50 | 0.33 |
| mid | 7% | -0.07% | -0.05 | 0.33 |
| high | 11% | -0.10% | -0.08 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.144% | 15.7% | 997 |
| TSRO@2012-06-28 | TSRO | -0.108% | 11.8% | 895 |
| MIND@2004-01-02 | MIND | -0.095% | 10.4% | 99 |
| CYBX@2004-01-02 | LIVN | 0.092% | -10.0% | 542 |
| SM@2004-01-02 | SM | -0.090% | 9.8% | 670 |
| BE@2018-07-25 | BE | -0.087% | 9.5% | 374 |
| ENDP@2004-01-02 | ENDP | -0.083% | 9.1% | 824 |
| OCZ@2010-04-23 | OCZ | -0.078% | 8.4% | 50 |
| AXON@2015-06-11 | AXON | 0.073% | -8.0% | 137 |
| APOL@2004-01-02 |  | -0.071% | 7.8% | 483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00510 | 134.8% | -0.6877% | 7.5% |  |
| 2012-06-29 | BKS@2004-01-02 | BKS | -0.07926 | 7.9% | -0.6289% | 6.9% |  |
| 2012-06-11 | MOV@2004-01-02 | MOV | 0.11555 | -5.4% | -0.6237% | 6.8% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.12737 | 4.6% | -0.5827% | 6.4% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.09790 | 5.6% | 0.5457% | -6.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00491 | 108.0% | -0.5308% | 5.8% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.02105 | 23.0% | -0.4847% | 5.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00560 | 85.8% | 0.4802% | -5.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00461 | 99.8% | -0.4598% | 5.0% |  |
| 2016-07-26 | STRP@2013-08-01 | STRP | -0.01626 | -27.4% | 0.4462% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.41 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **59,292**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
