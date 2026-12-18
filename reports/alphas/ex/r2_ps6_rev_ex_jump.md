# r2_ps6_rev_ex_jump

Minus the sum of z over ordinary days of the last 5 (over sqrt 5) plus 0.5 x the sum of z over jump days (|z| > 3 on dollar volume > 2x norm): catalogue main.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.97 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.13 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.33 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.53 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 13.3% |
| cost-model cost a year | 4.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 0.75% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.96 | 0.77 |
| residual Sharpe after momentum and reversal | 0.68 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.78 |
| rank IC x 100 | 0.02 | 0.13 |
| IC t-stat | 0.13 | 0.68 |
| P&L t-stat, gross, unsmoothed | 2.33 | 1.96 |
| Sharpe, gross, best-net half-life | 0.53 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.00 |
| best-net half-life | 20 | 20 |
| style R² | 0.54 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.96 | **0.68** | 0.02 | 0.78 | 0.92 |
| unsmoothed (h0) | 0.96 | 0.68 | 0.02 | 0.78 | 0.92 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.33 | 0.01 | -0.12 | 0.07 | 0.23 | -0.41 | -0.48 | -0.14 | -0.30 | 0.21 | 0.30 | 0.22 | 0.22 | -0.09 | 0.54 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.53 | 0.96 | -4.69% | 7.38% | 58.5% |
| 2 | -0.56 | 0.87 | -1.72% | 4.16% | 33.0% |
| 5 | -0.23 | 0.80 | -0.73% | 2.99% | 23.7% |
| 10 | -0.06 | 0.72 | -0.18% | 2.25% | 17.8% |
| 20 | -0.04 | 0.53 | -0.15% | 1.67% | 13.3% |
| 40 | -0.13 | 0.30 | -0.44% | 1.25% | 9.9% |
| 60 | -0.19 | 0.17 | -0.69% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.05 | 0.02 | -0.05 | -0.08 | -0.08 | -0.06 | -0.01 | 0.04 | 0.13 | 0.08 | 0.04 | 0.01 | -0.05 | -0.06 | -0.06 | -0.13 | -0.16 | -0.16 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 2.23 | -3.02 | 2.23 | -3.02 | 1.76 | 0.84 |
| 2013 | 0.43 | 3.52 | -2.35 | 3.52 | -2.35 | 0.58 | -0.59 |
| 2014 | -0.20 | -0.32 | -4.39 | -0.32 | -4.39 | -0.90 | -1.63 |
| 2015 | -0.20 | 0.63 | -2.87 | 0.63 | -2.87 | -0.78 | -1.39 |
| 2016 | -0.59 | -0.79 | -4.39 | -0.79 | -4.39 | 1.08 | 0.24 |
| 2017 | 0.36 | 1.72 | -2.69 | 1.72 | -2.69 | 1.51 | 0.54 |
| 2018 | 0.04 | 0.62 | -3.39 | 0.62 | -3.39 | -0.08 | -0.92 |
| 2019 | -0.52 | -0.40 | -4.13 | -0.40 | -4.13 | 2.09 | 1.30 |
| 2020 | 0.59 | 2.28 | 1.20 | 2.28 | 1.20 | 0.58 | 0.32 |
| 2021 | 0.17 | 0.70 | -1.41 | 0.70 | -1.41 | 0.88 | 0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.96

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 2.89% against 2.93%).
- Against the market: long side 1.52% a year (Sharpe 0.93), short side 1.42% (Sharpe 0.92; positive = its names lagged the market); long share 52%. Raw: long 9.39%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.57% | 0.47 | 0.34 |
| mid | 43% | 1.26% | 0.97 | 0.34 |
| high | 38% | 1.10% | 0.88 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.037% | 1.3% | 1742 |
| TLRY@2018-07-19 | TLRY | -0.037% | -1.2% | 588 |
| ICPT@2012-10-11 | ICPT | -0.033% | -1.1% | 2013 |
| BWS@2004-01-02 | CAL | 0.030% | 1.0% | 2517 |
| GME@2004-01-02 | GME | -0.029% | -1.0% | 2285 |
| HOLI@2008-08-01 | HOLI | 0.028% | 1.0% | 2390 |
| UAUA@2006-02-02 | UAL | 0.026% | 0.9% | 2517 |
| GCO@2004-01-02 | GCO | 0.026% | 0.9% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.026% | 0.9% | 1491 |
| LRN@2007-12-13 | LRN | -0.026% | -0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00076 | 281.1% | -0.2149% | -0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00146 | 121.7% | -0.1777% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00161 | 99.8% | -0.1604% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00091 | 171.6% | 0.1557% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00094 | 140.1% | 0.1323% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00061 | 199.7% | -0.1211% | -0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00125 | 95.2% | -0.1194% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00080 | 145.0% | 0.1155% | 0.4% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00178 | -61.9% | 0.1100% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00096 | 109.7% | 0.1056% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | 0.06 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **8,024**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
