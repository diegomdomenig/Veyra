# r2_in1_buy_scaled__bps10

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; only purchases of at least 10 bp of market cap; size LB, decayed over 40 sessions.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.60 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.44 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 339% / 43% / 109% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.18 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0257 / -1.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.58 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.00 |
| annual return, net of 5 bps | 1.28% |
| daily turnover | 1.8% |
| cost-model cost a year | 1.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.90% / -0.31% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 10% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.54 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.19 | 0.35 |
| residual Sharpe after momentum and reversal | 0.60 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.41 |
| rank IC x 100 | 0.13 | 0.28 |
| IC t-stat | 0.18 | 0.61 |
| P&L t-stat, gross, unsmoothed | 0.58 | 1.18 |
| Sharpe, gross, best-net half-life | 0.55 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.47 |
| best-net half-life | 40 | 40 |
| style R² | 0.04 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.55 | **0.60** | -0.07 | 0.00 | 0.01 |
| unsmoothed (h0) | 0.19 | 0.25 | -0.03 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.07 | 0.06 | -0.08 | -0.01 | 0.08 | -0.11 | -0.03 | -0.05 | -0.03 | 0.03 | 0.03 | -0.04 | 0.00 | -0.04 | 0.04 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.19 | 0.03% | 0.21% | 1.7% |
| 2 | 0.06 | 0.19 | 0.09% | 0.17% | 1.3% |
| 5 | -0.07 | 0.06 | -0.11% | 0.17% | 1.3% |
| 10 | 0.04 | 0.17 | 0.08% | 0.18% | 1.4% |
| 20 | 0.20 | 0.33 | 0.44% | 0.20% | 1.6% |
| 40 | 0.44 | 0.55 | 1.28% | 0.22% | 1.8% |
| 60 | 0.38 | 0.50 | 1.17% | 0.23% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | -0.06 | -0.18 | -0.33 | -0.54 | -0.45 | -0.80 | -0.61 | -0.88 | -1.12 | -1.19 | -0.79 | -1.35 | -0.84 | -1.05 | -0.72 | -0.69 | 0.02 | -0.03 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.01 | -0.43 | -0.60 | -0.52 | -0.75 | -0.43 | -0.60 |
| 2013 | -3.98 | -0.74 | -0.85 | 1.31 | 1.07 | -0.74 | -0.85 |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | 4.41 | -0.28 | -0.37 | -0.22 | -0.47 | -0.28 | -0.37 |
| 2016 | -1.36 | 0.82 | 0.64 | 0.73 | 0.50 | 0.82 | 0.64 |
| 2017 | -0.47 | 0.37 | 0.29 | 0.26 | 0.16 | 0.37 | 0.29 |
| 2018 | 2.17 | 0.07 | -0.05 | -0.93 | -1.09 | 0.07 | -0.05 |
| 2019 | 0.97 | 1.68 | 1.56 | 1.64 | 1.33 | 1.68 | 1.56 |
| 2020 | -1.39 | 1.61 | 1.44 | -0.21 | -0.39 | 1.61 | 1.44 |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.55

- Top 1% of name-days: 339% of the gross P&L (43% of the absolute contributions); top 10 names: 109%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.08% against 1.60%).
- Against the market: long side 1.90% a year (Sharpe 0.54), short side -0.31% (Sharpe -0.19; positive = its names lagged the market); long share 120%. Raw: long 7.03%, short -5.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 1.39% | 0.59 | 0.17 |
| mid | 1% | 0.01% | 0.01 | 0.13 |
| high | 13% | 0.21% | 0.18 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.335% | 20.9% | 802 |
| MDCO@2004-01-02 |  | 0.246% | 15.3% | 838 |
| CWH@2016-10-07 | CWH | 0.245% | 15.3% | 519 |
| SPWRA@2008-09-30 | SPWR | 0.227% | 14.2% | 842 |
| AMHC@2004-01-02 | TVTY | 0.199% | 12.4% | 985 |
| IMMU@2004-01-02 | IMMU | 0.174% | 10.9% | 519 |
| CUTR@2004-03-31 | CUTR | 0.173% | 10.8% | 504 |
| PAH@2014-01-23 | ESI | -0.165% | -10.3% | 802 |
| FOSL@2004-01-02 | FOSL | 0.155% | 9.7% | 846 |
| AIMT@2015-08-06 | AIMT | 0.153% | 9.5% | 519 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.02015 | 193.5% | 3.8985% | 24.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.01908 | 87.7% | 1.6741% | 10.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00852 | 171.6% | 1.4616% | 9.1% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.01454 | 75.0% | 1.0896% | 6.8% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.01599 | 58.6% | 0.9372% | 5.8% |  |
| 2013-04-24 | VOCS@2005-12-07 | VOCS | 0.01999 | -37.1% | -0.7424% | -4.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00728 | 98.0% | 0.7131% | 4.4% |  |
| 2016-10-04 | ENH@2004-01-02 | ENH | 0.01945 | 35.3% | 0.6858% | 4.3% |  |
| 2018-12-11 | CORT@2004-04-14 | CORT | 0.02110 | 32.3% | 0.6812% | 4.3% |  |
| 2015-12-16 | SCTY@2012-12-13 | SCTY | 0.01922 | 34.1% | 0.6547% | 4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: 1287% of the gross P&L (45% of the absolute contributions); top 10 names: 401%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.38% against 0.27%).
- Against the market: long side 0.74% a year (Sharpe 0.36), short side -0.48% (Sharpe -0.37; positive = its names lagged the market); long share 282%. Raw: long 4.40%, short -4.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 157% | 0.42% | 0.36 | 0.04 |
| mid | -9% | -0.02% | -0.03 | 0.03 |
| high | -47% | -0.13% | -0.25 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLCE@2004-01-02 | PLCE | 0.151% | 57.0% | 254 |
| AMHC@2004-01-02 | TVTY | 0.120% | 45.1% | 254 |
| SPWRA@2008-09-30 | SPWR | 0.110% | 41.5% | 231 |
| CUTR@2004-03-31 | CUTR | 0.106% | 39.9% | 138 |
| RRGB@2004-01-02 | RRGB | 0.104% | 39.0% | 254 |
| XONE@2013-02-07 | XONE | 0.103% | 38.7% | 99 |
| AAWW@2006-05-31 | AAWW | 0.098% | 37.1% | 254 |
| OSTK@2004-01-02 | OSTK | 0.095% | 35.9% | 209 |
| SFIX@2017-11-17 | SFIX | 0.091% | 34.2% | 132 |
| BGC@2004-01-02 | BGC | 0.087% | 32.7% | 122 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.01324 | 58.6% | 0.7760% | 29.2% |  |
| 2018-12-11 | CORT@2004-04-14 | CORT | 0.02110 | 32.3% | 0.6812% | 25.7% |  |
| 2020-03-18 | EBIX@2004-01-02 | EBIX | 0.01541 | -35.9% | -0.5534% | -20.9% |  |
| 2020-03-17 | AAWW@2006-05-31 | AAWW | 0.01875 | 26.6% | 0.4990% | 18.8% |  |
| 2016-06-15 | AXK@2004-01-02 | AXDX | 0.02122 | 23.3% | 0.4947% | 18.6% |  |
| 2020-03-18 | CWH@2016-10-07 | CWH | 0.01473 | -33.2% | -0.4886% | -18.4% |  |
| 2020-03-18 | CD@2004-01-02 | CAR | 0.01247 | -36.0% | -0.4485% | -16.9% |  |
| 2020-03-17 | CDIS@2004-01-02 | HLX | 0.01876 | -23.7% | -0.4449% | -16.8% |  |
| 2019-06-26 | OSTK@2004-01-02 | OSTK | 0.01687 | 25.5% | 0.4295% | 16.2% |  |
| 2019-01-07 | RETA@2016-05-26 | RETA | 0.01783 | 23.2% | 0.4144% | 15.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | -0.05 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **13,890**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
