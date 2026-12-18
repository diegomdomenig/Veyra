# r2_in1_buy_scaled__z

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; size LB, decayed over 40 sessions, z-scored (the size of the purchase sets the weight).

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 491% / 29% / 71% |
| rank IC (1 session ahead), mean | 0.0066 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 3.59 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0062 / -2.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.08% / 0.15% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.35 | 0.36 |
| residual Sharpe after momentum and reversal | 0.46 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.40 |
| rank IC x 100 | 0.66 | 0.12 |
| IC t-stat | 3.59 | 1.15 |
| P&L t-stat, gross, unsmoothed | 1.03 | 1.08 |
| Sharpe, gross, best-net half-life | 0.11 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.35 | **0.46** | -0.17 | 0.02 | 0.10 |
| unsmoothed (h0) | 0.35 | 0.46 | -0.17 | 0.02 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.19 | -0.13 | -0.10 | 0.04 | 0.02 | -0.42 | -0.06 | -0.25 | -0.07 | 0.28 | 0.31 | 0.20 | 0.34 | -0.17 | 0.30 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.35 | -0.60% | 1.20% | 9.5% |
| 2 | -0.31 | 0.15 | -0.76% | 0.88% | 7.0% |
| 5 | -0.31 | 0.10 | -0.74% | 0.72% | 5.7% |
| 10 | -0.28 | 0.07 | -0.67% | 0.60% | 4.7% |
| 20 | -0.24 | 0.07 | -0.56% | 0.49% | 3.9% |
| 40 | -0.17 | 0.10 | -0.41% | 0.40% | 3.2% |
| 60 | -0.15 | 0.11 | -0.36% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.66 | 0.66 | 0.66 | 0.65 | 0.67 | 0.67 | 0.67 | 0.67 | 0.67 | 0.63 | 0.69 | 0.67 | 0.69 | 0.69 | 0.71 | 0.68 | 0.68 | 0.68 | 0.67 | 0.66 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 0.65 | 0.06 | 0.65 | 0.06 | 0.43 | 0.19 |
| 2013 | 0.78 | 1.25 | 0.52 | 1.25 | 0.52 | 0.19 | -0.10 |
| 2014 | 1.21 | -1.62 | -2.30 | -1.62 | -2.30 | -1.16 | -1.49 |
| 2015 | 0.22 | -1.20 | -1.76 | -1.20 | -1.76 | -0.99 | -1.23 |
| 2016 | -0.29 | 1.48 | 0.96 | 1.48 | 0.96 | 2.26 | 1.98 |
| 2017 | 0.96 | 0.77 | 0.12 | 0.77 | 0.12 | -0.21 | -0.55 |
| 2018 | 0.44 | 0.24 | -0.44 | 0.24 | -0.44 | -0.77 | -1.06 |
| 2019 | 0.99 | 1.64 | 1.02 | 1.64 | 1.02 | 2.52 | 2.28 |
| 2020 | 0.73 | -0.05 | -0.57 | -0.05 | -0.57 | -0.51 | -0.75 |
| 2021 | 1.04 | 0.43 | -0.11 | 0.43 | -0.11 | -0.77 | -1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.35

- Top 1% of name-days: 491% of the gross P&L (29% of the absolute contributions); top 10 names: 71%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.13% against 0.85%).
- Against the market: long side 0.63% a year (Sharpe 0.19), short side 0.20% (Sharpe 0.10; positive = its names lagged the market); long share 75%. Raw: long 8.51%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 122% | 1.04% | 0.62 | 0.43 |
| mid | -37% | -0.32% | -0.20 | 0.34 |
| high | 15% | 0.13% | 0.13 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAVL@2014-07-31 | ADVM | -0.144% | -16.9% | 650 |
| ASPS@2009-08-10 | ASPS | 0.134% | 15.8% | 2223 |
| AXK@2004-01-02 | AXDX | 0.131% | 15.4% | 1302 |
| ARVN@2018-09-27 | ARVN | 0.108% | 12.7% | 525 |
| REXX@2007-07-25 | REXX | -0.107% | -12.6% | 839 |
| KOD@2018-10-04 | KOD | 0.104% | 12.3% | 504 |
| AVII@2004-01-02 | SRPT | 0.102% | 12.0% | 2328 |
| AAOI@2013-09-26 | AAOI | 0.096% | 11.3% | 1553 |
| VRX@2004-01-02 | BHC | 0.088% | 10.4% | 2517 |
| MDCO@2004-01-02 |  | 0.088% | 10.4% | 2034 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00726 | 199.7% | 1.4502% | 17.1% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.01490 | -62.3% | -0.9283% | -10.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00699 | 95.1% | 0.6647% | 7.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00564 | -81.2% | -0.4576% | -5.4% | yes |
| 2021-05-07 | EPZM@2013-05-31 | EPZM | 0.02039 | 21.7% | 0.4432% | 5.2% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00559 | 67.6% | 0.3777% | 4.4% |  |
| 2021-11-05 | ANVS@2020-01-29 | ANVS | 0.01945 | 18.1% | 0.3525% | 4.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00290 | 114.4% | -0.3318% | -3.9% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00753 | -44.1% | -0.3318% | -3.9% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.00852 | -36.0% | -0.3067% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.60 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **13,512**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
