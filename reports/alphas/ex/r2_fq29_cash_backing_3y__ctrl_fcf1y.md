# r2_fq29_cash_backing_3y__ctrl_fcf1y

Control: the main score over the last 4 quarters only (one-year cash backing, FCF - net income).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.96 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 13% / 6% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.31 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.04 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.58 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.99% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 1.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.87 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.95 | 0.87 |
| residual Sharpe after momentum and reversal | 0.96 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.78 |
| rank IC x 100 | 0.20 | 0.07 |
| IC t-stat | 2.31 | 0.69 |
| P&L t-stat, gross, unsmoothed | 3.04 | 2.69 |
| Sharpe, gross, best-net half-life | 0.95 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.60 |
| best-net half-life | 0 | 0 |
| style R² | 0.25 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.95 | **0.96** | 0.10 | -0.04 | 0.08 |
| unsmoothed (h0) | 0.95 | 0.96 | 0.10 | -0.04 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.03 | 0.23 | -0.04 | -0.03 | 0.09 | 0.22 | 0.07 | 0.01 | -0.04 | -0.23 | -0.24 | -0.39 | -0.19 | 0.13 | 0.25 | 1.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.58 | 0.95 | 0.99% | 0.40% | 3.2% |
| 2 | 0.48 | 0.83 | 0.84% | 0.34% | 2.7% |
| 5 | 0.44 | 0.78 | 0.76% | 0.32% | 2.6% |
| 10 | 0.41 | 0.74 | 0.71% | 0.31% | 2.5% |
| 20 | 0.36 | 0.68 | 0.62% | 0.30% | 2.4% |
| 40 | 0.27 | 0.58 | 0.46% | 0.29% | 2.3% |
| 60 | 0.20 | 0.50 | 0.34% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.16 | 0.14 | 0.14 | 0.13 | 0.12 | 0.12 | 0.11 | 0.11 | 0.10 | 0.10 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 | 0.07 | 0.07 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 1.46 | 0.98 | 1.46 | 0.98 | 1.46 | 0.98 |
| 2013 | 0.22 | 1.50 | 0.95 | 1.50 | 0.95 | 1.50 | 0.95 |
| 2014 | 0.53 | 1.73 | 1.34 | 1.73 | 1.34 | 1.73 | 1.34 |
| 2015 | 0.19 | 1.24 | 0.83 | 1.24 | 0.83 | 1.24 | 0.83 |
| 2016 | -0.07 | 0.16 | -0.20 | 0.16 | -0.20 | 0.16 | -0.20 |
| 2017 | 0.14 | 1.38 | 0.97 | 1.38 | 0.97 | 1.38 | 0.97 |
| 2018 | 0.80 | 2.16 | 1.82 | 2.16 | 1.82 | 2.16 | 1.82 |
| 2019 | -0.01 | 0.49 | 0.12 | 0.49 | 0.12 | 0.49 | 0.12 |
| 2020 | -0.20 | -0.30 | -0.62 | -0.30 | -0.62 | -0.30 | -0.62 |
| 2021 | 0.11 | 0.84 | 0.50 | 0.84 | 0.50 | 0.84 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.95

- Top 1% of name-days: 50% of the gross P&L (13% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 1.54% against 1.65%).
- Against the market: long side 0.58% a year (Sharpe 0.33), short side 1.09% (Sharpe 0.73; positive = its names lagged the market); long share 35%. Raw: long 8.44%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.22% | 0.24 | 0.33 |
| mid | 53% | 0.87% | 0.93 | 0.34 |
| high | 34% | 0.55% | 0.71 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CDIS@2004-01-02 | HLX | 0.053% | 3.2% | 1968 |
| AMHC@2004-01-02 | TVTY | 0.049% | 3.0% | 2427 |
| BLUE@2013-06-19 | BLUE | -0.049% | -2.9% | 1868 |
| TTD@2016-09-21 | TTD | -0.047% | -2.8% | 1070 |
| IMMU@2004-01-02 |  | 0.046% | 2.8% | 926 |
| ADPT@2014-06-25 | ADPT | 0.045% | 2.7% | 442 |
| EBIX@2004-01-02 | EBIX | -0.043% | -2.6% | 2426 |
| PANW@2012-07-20 | PANW | 0.043% | 2.6% | 2081 |
| AMD@2004-01-02 | AMD | -0.041% | -2.5% | 1532 |
| FTNT@2009-11-18 | FTNT | 0.041% | 2.5% | 2429 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00131 | 281.1% | 0.3669% | 2.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00171 | 199.7% | -0.3419% | -2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00186 | 146.0% | -0.2711% | -1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00150 | 171.6% | -0.2574% | -1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00167 | 130.4% | -0.2181% | -1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00119 | 168.1% | 0.2008% | 1.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00200 | -92.8% | 0.1859% | 1.1% | yes |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00117 | 151.2% | 0.1769% | 1.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00190 | 92.4% | -0.1754% | -1.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00168 | 95.9% | -0.1616% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.33 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **37,410**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
