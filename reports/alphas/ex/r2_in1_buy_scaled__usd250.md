# r2_in1_buy_scaled__usd250

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; control: the old fixed-dollar rule, 1 per owner-day of at least $250,000, decayed over 40 sessions.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.36 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 655% / 34% / 102% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.28 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.01% / 0.06% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.32 | 0.39 |
| residual Sharpe after momentum and reversal | 0.36 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.44 |
| rank IC x 100 | 0.18 | 0.16 |
| IC t-stat | 1.28 | 1.40 |
| P&L t-stat, gross, unsmoothed | 1.01 | 1.24 |
| Sharpe, gross, best-net half-life | 0.04 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.32 | **0.36** | -0.15 | 0.06 | 0.08 |
| unsmoothed (h0) | 0.32 | 0.36 | -0.15 | 0.06 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.15 | -0.15 | -0.09 | 0.04 | 0.05 | -0.38 | -0.11 | -0.23 | -0.04 | 0.26 | 0.26 | 0.20 | 0.30 | -0.17 | 0.26 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.32 | -0.67% | 1.19% | 9.5% |
| 2 | -0.29 | 0.15 | -0.71% | 0.84% | 6.6% |
| 5 | -0.27 | 0.12 | -0.65% | 0.68% | 5.4% |
| 10 | -0.24 | 0.11 | -0.56% | 0.56% | 4.4% |
| 20 | -0.24 | 0.08 | -0.53% | 0.46% | 3.6% |
| 40 | -0.25 | 0.04 | -0.53% | 0.37% | 3.0% |
| 60 | -0.24 | 0.04 | -0.50% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.17 | 0.18 | 0.17 | 0.13 | 0.10 | 0.12 | 0.14 | 0.16 | 0.14 | 0.15 | 0.16 | 0.18 | 0.13 | 0.12 | 0.14 | 0.13 | 0.14 | 0.17 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | -0.72 | -1.22 | -0.72 | -1.22 | -0.02 | -0.23 |
| 2013 | 0.22 | 0.65 | 0.01 | 0.65 | 0.01 | 1.47 | 1.12 |
| 2014 | 0.34 | 0.29 | -0.42 | 0.29 | -0.42 | 0.60 | 0.22 |
| 2015 | 0.37 | -1.80 | -2.41 | -1.80 | -2.41 | -1.48 | -1.76 |
| 2016 | 0.12 | 1.72 | 1.15 | 1.72 | 1.15 | 1.91 | 1.56 |
| 2017 | -0.16 | 1.08 | 0.44 | 1.08 | 0.44 | -0.85 | -1.20 |
| 2018 | 0.12 | -0.25 | -0.95 | -0.25 | -0.95 | -1.03 | -1.36 |
| 2019 | 0.39 | 2.21 | 1.58 | 2.21 | 1.58 | 2.25 | 1.97 |
| 2020 | -0.09 | -0.10 | -0.57 | -0.10 | -0.57 | -0.85 | -1.07 |
| 2021 | 0.12 | 0.39 | -0.16 | 0.39 | -0.16 | -0.52 | -0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.32

- Top 1% of name-days: 655% of the gross P&L (34% of the absolute contributions); top 10 names: 102%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.90% against 0.78%).
- Against the market: long side 0.66% a year (Sharpe 0.22), short side 0.10% (Sharpe 0.07; positive = its names lagged the market); long share 87%. Raw: long 8.54%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.17% | 0.12 | 0.26 |
| mid | 76% | 0.59% | 0.35 | 0.31 |
| high | 3% | 0.02% | 0.01 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.231% | 29.8% | 2517 |
| AXK@2004-01-02 | AXDX | 0.135% | 17.4% | 1302 |
| KOD@2018-10-04 | KOD | 0.131% | 16.9% | 504 |
| AVEO@2010-03-12 | AVEO | -0.116% | -14.9% | 355 |
| MDCO@2004-01-02 |  | 0.111% | 14.4% | 2034 |
| SGEN@2004-01-02 | SGEN | 0.108% | 13.9% | 2517 |
| POL@2004-01-02 | AVNT | 0.101% | 13.0% | 2517 |
| REXX@2007-07-25 | REXX | -0.100% | -12.9% | 839 |
| KMRT@2004-01-02 | SHLD | 0.099% | 12.8% | 1490 |
| AKAM@2004-01-02 | AKAM | 0.093% | 12.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00938 | 199.7% | 1.8726% | 24.2% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.01374 | -49.6% | -0.6817% | -8.8% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.01246 | -49.8% | -0.6202% | -8.0% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00920 | 62.1% | 0.5711% | 7.4% |  |
| 2012-11-06 | SREV@2011-03-25 | SREV | 0.01482 | -37.9% | -0.5621% | -7.3% |  |
| 2013-04-30 | AVEO@2010-03-12 | AVEO | 0.01386 | -31.3% | -0.4341% | -5.6% |  |
| 2012-03-01 | HGO@2006-07-26 | HUSA | 0.01201 | -35.4% | -0.4255% | -5.5% |  |
| 2013-04-24 | VOCS@2005-12-07 | VOCS | 0.01074 | -37.1% | -0.3990% | -5.1% |  |
| 2014-05-08 | LQDT@2006-02-23 | LQDT | 0.01334 | -29.7% | -0.3962% | -5.1% |  |
| 2015-07-22 | CZR@2012-02-08 | CZR | 0.00972 | -40.6% | -0.3951% | -5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.38 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **13,470**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
