# r2_in1_buy_scaled__dip

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; only purchases after a fall (log return over the 21 sessions before the known session < 0); size LB, decayed over 40 sessions.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.10** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.01 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.05 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1147% / 25% / -151% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.63 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0071 / 2.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.41% / 0.03% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.10 | 0.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.10 | 0.00 |
| residual Sharpe after momentum and reversal | -0.01 | -0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | 0.08 |
| rank IC x 100 | 0.41 | 0.01 |
| IC t-stat | 2.63 | 0.06 |
| P&L t-stat, gross, unsmoothed | -0.29 | 0.02 |
| Sharpe, gross, best-net half-life | -0.17 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.53 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.10 | **-0.01** | -0.22 | 0.06 | 0.22 |
| unsmoothed (h0) | -0.10 | -0.01 | -0.22 | 0.06 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.17 | -0.21 | -0.09 | 0.04 | -0.02 | -0.60 | -0.07 | -0.33 | -0.09 | 0.37 | 0.39 | 0.32 | 0.40 | -0.25 | 0.53 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | -0.10 | -1.62% | 1.16% | 9.2% |
| 2 | -0.67 | -0.17 | -1.45% | 0.83% | 6.6% |
| 5 | -0.59 | -0.16 | -1.27% | 0.68% | 5.4% |
| 10 | -0.54 | -0.16 | -1.15% | 0.56% | 4.4% |
| 20 | -0.51 | -0.18 | -1.09% | 0.46% | 3.6% |
| 40 | -0.48 | -0.18 | -1.00% | 0.38% | 3.0% |
| 60 | -0.46 | -0.17 | -0.95% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.42 | 0.41 | 0.42 | 0.41 | 0.39 | 0.37 | 0.40 | 0.41 | 0.41 | 0.45 | 0.43 | 0.43 | 0.44 | 0.41 | 0.37 | 0.39 | 0.39 | 0.44 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.73 | -1.34 | -2.11 | -1.34 | -2.11 | -0.22 | -0.60 |
| 2013 | 0.88 | 0.22 | -0.61 | 0.22 | -0.61 | 0.31 | -0.09 |
| 2014 | 0.36 | 0.26 | -0.48 | 0.26 | -0.48 | -0.89 | -1.28 |
| 2015 | -0.07 | -1.53 | -2.12 | -1.53 | -2.12 | -1.37 | -1.62 |
| 2016 | -0.67 | 0.80 | 0.17 | 0.80 | 0.17 | 1.93 | 1.64 |
| 2017 | 0.39 | -0.20 | -0.96 | -0.20 | -0.96 | 0.04 | -0.30 |
| 2018 | 0.42 | -0.08 | -0.81 | -0.08 | -0.81 | -1.22 | -1.53 |
| 2019 | 0.87 | 0.96 | 0.28 | 0.96 | 0.28 | 0.87 | 0.62 |
| 2020 | 0.60 | -0.27 | -0.77 | -0.27 | -0.77 | -0.75 | -0.98 |
| 2021 | 0.58 | 0.20 | -0.36 | 0.20 | -0.36 | -0.17 | -0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.10

- Top 1% of name-days: -1147% of the gross P&L (25% of the absolute contributions); top 10 names: -151%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.10% against -0.21%).
- Against the market: long side -0.44% a year (Sharpe -0.15), short side 0.22% (Sharpe 0.13; positive = its names lagged the market); long share 199%. Raw: long 7.44%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -303% | 0.63% | 0.46 | 0.36 |
| mid | 207% | -0.43% | -0.33 | 0.33 |
| high | 197% | -0.41% | -0.36 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.089% | -42.9% | 2223 |
| ARVN@2018-09-27 | ARVN | 0.084% | -40.7% | 525 |
| VRX@2004-01-02 | BHC | 0.083% | -40.3% | 2517 |
| AXK@2004-01-02 | AXDX | 0.081% | -39.2% | 1302 |
| AAVL@2014-07-31 | ADVM | -0.081% | 39.1% | 650 |
| OPK@2007-06-13 | OPK | -0.077% | 37.1% | 1321 |
| URGN@2017-05-04 | URGN | 0.070% | -33.9% | 293 |
| AVEO@2010-03-12 | AVEO | -0.070% | 33.6% | 355 |
| ADS@2004-01-02 | ADS | 0.067% | -32.4% | 2517 |
| SN@2011-12-14 | SN | 0.066% | -31.9% | 1116 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00723 | 95.1% | 0.6869% | -33.3% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00765 | -62.3% | -0.4764% | 23.1% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00668 | 62.1% | 0.4150% | -20.1% |  |
| 2020-07-29 | LTD@2004-01-02 | LB | 0.01121 | 35.4% | 0.3963% | -19.2% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | 0.00908 | -39.2% | -0.3559% | 17.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00436 | 76.3% | 0.3327% | -16.1% |  |
| 2021-05-07 | EPZM@2013-05-31 | EPZM | 0.01501 | 21.7% | 0.3262% | -15.8% |  |
| 2012-03-01 | HGO@2006-07-26 | HUSA | 0.00864 | -35.4% | -0.3059% | 14.8% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00616 | -49.6% | -0.3055% | 14.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00255 | 114.4% | -0.2919% | 14.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.39 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **13,666**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
