# r2_al1_fda_decision_reaction_drift__ap_unsigned

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; control: approvals only, x = +1 whatever the reaction, decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.05** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.18 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.14 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1180% / 15% / 2170% |
| rank IC (1 session ahead), mean | -0.0035 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.43 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0125 / -0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / -0.66% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.45.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | -0.11 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | -0.07 | -0.17 |
| residual Sharpe after momentum and reversal | 0.18 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.04 |
| rank IC x 100 | -0.35 | 1.35 |
| IC t-stat | -1.43 | 3.33 |
| P&L t-stat, gross, unsmoothed | -0.20 | -0.55 |
| Sharpe, gross, best-net half-life | 0.05 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.19 |
| best-net half-life | 60 | 40 |
| style R² | 0.09 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.05 | **0.18** | -0.11 | -0.12 | 0.03 |
| unsmoothed (h0) | -0.07 | -0.01 | -0.15 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.07 | -0.12 | -0.09 | 0.15 | -0.10 | -0.14 | 0.11 | -0.15 | 0.01 | 0.10 | 0.04 | 0.06 | 0.06 | -0.14 | 0.09 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | -0.07 | -2.01% | 1.45% | 11.5% |
| 2 | -0.36 | -0.11 | -1.78% | 0.98% | 7.8% |
| 5 | -0.25 | -0.04 | -1.21% | 0.77% | 6.1% |
| 10 | -0.26 | -0.07 | -1.21% | 0.63% | 5.0% |
| 20 | -0.22 | -0.05 | -0.95% | 0.49% | 3.9% |
| 40 | -0.12 | 0.04 | -0.49% | 0.40% | 3.2% |
| 60 | -0.10 | 0.05 | -0.43% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.35 | -0.36 | -0.37 | -0.41 | -0.36 | -0.45 | -0.55 | -0.49 | -0.51 | -0.54 | -0.46 | -0.52 | -0.58 | -0.56 | -0.54 | -0.65 | -0.58 | -0.58 | -0.59 | -0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | -0.00 | -0.16 | -0.11 | -0.51 | -0.00 | -0.16 |
| 2013 | -1.10 | -0.90 | -1.09 | 0.22 | -0.19 | -0.90 | -1.09 |
| 2014 | -1.85 | -0.13 | -0.27 | -1.98 | -2.31 | -0.13 | -0.27 |
| 2015 | -0.23 | 0.60 | 0.43 | 0.96 | 0.56 | 0.60 | 0.43 |
| 2016 | 0.64 | 0.53 | 0.37 | 1.99 | 1.68 | 0.53 | 0.37 |
| 2017 | 0.17 | 0.55 | 0.37 | -0.91 | -1.27 | 0.55 | 0.37 |
| 2018 | -0.03 | 1.67 | 1.51 | -0.28 | -0.62 | 1.67 | 1.51 |
| 2019 | -0.25 | -0.09 | -0.25 | 0.96 | 0.66 | -0.09 | -0.25 |
| 2020 | -0.59 | -1.67 | -1.81 | -1.84 | -2.13 | -1.67 | -1.81 |
| 2021 | -0.37 | 0.27 | 0.15 | 0.56 | 0.25 | 0.27 | 0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.05

- Top 1% of name-days: 1180% of the gross P&L (15% of the absolute contributions); top 10 names: 2170%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.55% against 0.19%).
- Against the market: long side 0.85% a year (Sharpe 0.13), short side -0.66% (Sharpe -0.11; positive = its names lagged the market); long share 458%. Raw: long 8.71%, short -8.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 764% | 1.47% | 0.55 | 0.16 |
| mid | -222% | -0.43% | -0.17 | 0.18 |
| high | -442% | -0.85% | -0.25 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JNJ@2004-01-02 | JNJ | 0.673% | 348.8% | 2517 |
| ABBVw@2012-12-10 | ABBV | 0.586% | 303.3% | 2035 |
| MRK@2004-01-02 | MRK | 0.542% | 280.6% | 2517 |
| PFE@2004-01-02 | PFE | 0.532% | 275.7% | 2517 |
| BMY@2004-01-02 | BMY | 0.470% | 243.2% | 2517 |
| GILD@2004-01-02 | GILD | 0.440% | 227.7% | 2517 |
| LLY@2004-01-02 | LLY | 0.433% | 224.1% | 2517 |
| MED@2004-01-02 | MED | 0.413% | 213.6% | 1738 |
| ANAC@2010-11-24 |  | 0.396% | 205.2% | 501 |
| PG@2004-01-02 | PG | -0.294% | -152.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00809 | 295.4% | -2.3916% | -124.0% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.02248 | 56.9% | 1.2802% | 66.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00373 | 281.1% | -1.0474% | -54.3% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01682 | 55.4% | 0.9312% | 48.3% |  |
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.06715 | -12.4% | -0.8353% | -43.3% |  |
| 2021-02-02 | BCRX@2004-01-02 | BCRX | 0.07434 | -11.1% | -0.8281% | -42.9% |  |
| 2014-02-21 | HZNP@2011-07-28 | HZNP | 0.09544 | 8.4% | 0.7989% | 41.4% |  |
| 2015-10-22 | ABBVw@2012-12-10 | ABBV | 0.07354 | -10.3% | -0.7596% | -39.4% |  |
| 2021-02-25 | BCRX@2004-01-02 | BCRX | 0.06548 | -11.3% | -0.7430% | -38.5% |  |
| 2021-03-01 | BCRX@2004-01-02 | BCRX | 0.06518 | 11.1% | 0.7255% | 37.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: -532% of the gross P&L (23% of the absolute contributions); top 10 names: -752%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.13% against -0.33%).
- Against the market: long side -0.87% a year (Sharpe -0.12), short side 0.55% (Sharpe 0.09; positive = its names lagged the market); long share 266%. Raw: long 6.70%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -82% | 0.27% | 0.09 | 0.13 |
| mid | 304% | -1.01% | -0.34 | 0.16 |
| high | -123% | 0.41% | 0.10 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.604% | 181.2% | 1906 |
| BMY@2004-01-02 | BMY | 0.585% | -175.5% | 2347 |
| ARRY@2004-01-02 |  | 0.543% | -163.1% | 976 |
| VNDA@2006-04-12 | VNDA | 0.494% | -148.2% | 2042 |
| VRTX@2004-01-02 | VRTX | -0.484% | 145.2% | 2347 |
| GILD@2004-01-02 | GILD | 0.432% | -129.8% | 2347 |
| AMGN@2004-01-02 | AMGN | 0.426% | -127.8% | 2347 |
| ABBVw@2012-12-10 | ABBV | 0.416% | -125.0% | 1987 |
| MRK@2004-01-02 | MRK | 0.353% | -105.9% | 2347 |
| JNJ@2004-01-02 | JNJ | 0.344% | -103.3% | 2347 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.05407 | 56.9% | 3.0792% | -92.6% |  |
| 2016-08-09 | VRX@2004-01-02 | VRX | 0.07567 | 25.4% | 1.9245% | -57.8% |  |
| 2017-05-08 | HZNP@2011-07-28 | HZNP | 0.04778 | -35.0% | -1.6743% | 50.3% |  |
| 2017-09-19 | SUPN@2012-05-01 | SUPN | 0.06944 | -23.4% | -1.6223% | 48.8% |  |
| 2019-10-08 | PBYI@2012-10-19 | PBYI | 0.07294 | -21.9% | -1.6008% | 48.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00528 | 295.4% | -1.5614% | 46.9% |  |
| 2020-03-12 | PBYI@2012-10-19 | PBYI | 0.07550 | -20.3% | -1.5311% | 46.0% |  |
| 2016-05-11 | RMTI@2004-01-02 | RMTI | 0.09294 | 15.4% | 1.4347% | -43.1% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | 0.07383 | -18.5% | -1.3672% | 41.1% |  |
| 2014-02-07 | VNDA@2006-04-12 | VNDA | 0.16021 | 8.2% | 1.3122% | -39.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.33 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **76,022**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
