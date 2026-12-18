# r2_fq29_cash_backing_3y__ctrl_resid1y

Control: the one-year score (__ctrl_fcf1y) at equal one-year profitability (rank residual on the rank of 4-quarter net income / assets).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.26** |
| Sharpe, gross, unsmoothed | 1.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.31 / 1.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.30 / 1.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.95 |
| IC t-stat (Newey-West, 10 lags) | 6.01 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 6.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.12 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.84 |
| Sharpe, net, traded one session later | 0.69 |
| Sharpe, net of the cost model ($100M) | 0.33 |
| annual return, net of 5 bps | 1.30% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 1.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.26 | 1.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.26 | 1.17 |
| residual Sharpe after momentum and reversal | 1.31 | 1.32 |
| Sharpe, gross, returns clipped at ±30% | 1.30 | 1.20 |
| rank IC x 100 | 0.46 | 0.46 |
| IC t-stat | 6.01 | 5.64 |
| P&L t-stat, gross, unsmoothed | 4.12 | 3.83 |
| Sharpe, gross, best-net half-life | 1.26 | 1.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.84 | 0.80 |
| best-net half-life | 0 | 0 |
| style R² | 0.13 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.26 | **1.31** | 0.09 | -0.05 | 0.09 |
| unsmoothed (h0) | 1.26 | 1.31 | 0.09 | -0.05 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.10 | 0.04 | -0.01 | -0.00 | -0.03 | 0.20 | 0.11 | -0.05 | 0.06 | -0.15 | -0.22 | -0.13 | -0.15 | 0.06 | 0.13 | 1.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.84 | 1.26 | 1.30% | 0.39% | 3.1% |
| 2 | 0.71 | 1.09 | 1.09% | 0.34% | 2.7% |
| 5 | 0.64 | 1.01 | 0.98% | 0.32% | 2.5% |
| 10 | 0.58 | 0.94 | 0.90% | 0.30% | 2.4% |
| 20 | 0.52 | 0.87 | 0.80% | 0.29% | 2.3% |
| 40 | 0.42 | 0.77 | 0.65% | 0.28% | 2.2% |
| 60 | 0.36 | 0.70 | 0.56% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.42 | 0.39 | 0.38 | 0.37 | 0.37 | 0.36 | 0.35 | 0.34 | 0.33 | 0.33 | 0.32 | 0.32 | 0.31 | 0.31 | 0.31 | 0.30 | 0.29 | 0.29 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 1.27 | 0.78 | 1.27 | 0.78 | 1.27 | 0.78 |
| 2013 | 0.40 | 1.37 | 0.79 | 1.37 | 0.79 | 1.37 | 0.79 |
| 2014 | 0.74 | 1.54 | 1.08 | 1.54 | 1.08 | 1.54 | 1.08 |
| 2015 | 0.50 | 2.20 | 1.74 | 2.20 | 1.74 | 2.20 | 1.74 |
| 2016 | 0.26 | 1.14 | 0.69 | 1.14 | 0.69 | 1.14 | 0.69 |
| 2017 | 0.60 | 1.59 | 1.13 | 1.59 | 1.13 | 1.59 | 1.13 |
| 2018 | 1.12 | 2.74 | 2.36 | 2.74 | 2.36 | 2.74 | 2.36 |
| 2019 | 0.06 | -0.12 | -0.54 | -0.12 | -0.54 | -0.12 | -0.54 |
| 2020 | -0.18 | -0.77 | -1.12 | -0.77 | -1.12 | -0.77 | -1.12 |
| 2021 | 0.74 | 2.49 | 2.15 | 2.49 | 2.15 | 2.49 | 2.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.26

- Top 1% of name-days: 4% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.30 (return a year 1.95% against 1.94%).
- Against the market: long side 0.80% a year (Sharpe 0.54), short side 1.15% (Sharpe 0.80; positive = its names lagged the market); long share 41%. Raw: long 8.66%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.39% | 0.46 | 0.33 |
| mid | 45% | 0.88% | 1.00 | 0.33 |
| high | 35% | 0.67% | 0.86 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CDIS@2004-01-02 | HLX | 0.050% | 2.6% | 1968 |
| EXAS@2004-01-02 | EXAS | -0.050% | -2.6% | 2430 |
| CD@2004-01-02 | CAR | 0.046% | 2.3% | 2517 |
| MED@2004-01-02 | MED | 0.044% | 2.2% | 2426 |
| BLUE@2013-06-19 | BLUE | -0.042% | -2.2% | 1868 |
| FTNT@2009-11-18 | FTNT | 0.042% | 2.1% | 2429 |
| AMD@2004-01-02 | AMD | -0.042% | -2.1% | 1532 |
| UNT@2004-01-02 | UNT | 0.040% | 2.1% | 1929 |
| NFLX@2004-01-02 | NFLX | -0.040% | -2.0% | 2517 |
| IMMU@2004-01-02 |  | 0.039% | 2.0% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00169 | 199.7% | -0.3377% | -1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00109 | 281.1% | 0.3062% | 1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00143 | 171.6% | -0.2452% | -1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00138 | 146.0% | -0.2012% | -1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00149 | 130.4% | -0.1940% | -1.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00187 | 97.6% | -0.1823% | -0.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00185 | -92.8% | 0.1711% | 0.9% | yes |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00110 | 151.2% | 0.1658% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00135 | 121.7% | -0.1646% | -0.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00164 | 92.4% | -0.1512% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.56 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **38,474**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
