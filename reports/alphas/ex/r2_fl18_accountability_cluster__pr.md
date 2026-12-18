# r2_fl18_accountability_cluster__pr

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; only 5.02 filings with a press-release item (7.01 or 8.01), more often a senior departure than a pay arrangement; held flat for 126 sessions.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.75 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -37% / 50% / -16% |
| rank IC (1 session ahead), mean | -0.0054 |
| IC information ratio, annualised | -0.81 |
| IC t-stat (Newey-West, 10 lags) | -2.65 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0102 / -1.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 2.69% |
| daily turnover | 4.2% |
| cost-model cost a year | 2.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.98% / 4.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.62 |
| residual Sharpe after momentum and reversal | 0.71 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.67 |
| rank IC x 100 | -0.54 | -0.18 |
| IC t-stat | -2.65 | -1.15 |
| P&L t-stat, gross, unsmoothed | 2.21 | 1.92 |
| Sharpe, gross, best-net half-life | 0.70 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.50 |
| best-net half-life | 2 | 0 |
| style R² | 0.04 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.71** | 0.09 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.72 | 0.71 | 0.09 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | -0.09 | 0.05 | 0.04 | -0.10 | 0.07 | 0.03 | -0.00 | 0.07 | -0.07 | -0.04 | -0.01 | -0.02 | 0.01 | 0.04 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.54 | 0.72 | 2.66% | 0.68% | 5.4% |
| 2 | 0.55 | 0.70 | 2.69% | 0.53% | 4.2% |
| 5 | 0.53 | 0.68 | 2.55% | 0.48% | 3.8% |
| 10 | 0.52 | 0.67 | 2.46% | 0.45% | 3.6% |
| 20 | 0.52 | 0.66 | 2.36% | 0.42% | 3.3% |
| 40 | 0.46 | 0.61 | 1.97% | 0.39% | 3.1% |
| 60 | 0.41 | 0.57 | 1.69% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.54 | -0.51 | -0.52 | -0.51 | -0.52 | -0.52 | -0.48 | -0.48 | -0.47 | -0.45 | -0.46 | -0.48 | -0.49 | -0.50 | -0.48 | -0.47 | -0.47 | -0.49 | -0.50 | -0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.98 | -1.10 | -1.27 | -1.10 | -1.27 | -0.98 | -1.11 |
| 2013 | -0.46 | 0.10 | -0.14 | 0.10 | -0.14 | 0.02 | -0.18 |
| 2014 | -0.26 | 1.23 | 0.97 | 1.23 | 0.97 | 1.28 | 1.06 |
| 2015 | -0.88 | 1.78 | 1.57 | 1.78 | 1.57 | 1.57 | 1.40 |
| 2016 | 0.29 | 0.98 | 0.79 | 0.98 | 0.79 | 1.04 | 0.87 |
| 2017 | -0.40 | 0.53 | 0.34 | 0.53 | 0.34 | 0.72 | 0.55 |
| 2018 | 0.88 | 0.98 | 0.82 | 0.98 | 0.82 | 0.91 | 0.77 |
| 2019 | -0.91 | -0.59 | -0.83 | -0.59 | -0.83 | -0.76 | -0.96 |
| 2020 | -0.45 | 1.20 | 1.05 | 1.20 | 1.05 | 1.12 | 0.99 |
| 2021 | -2.22 | 1.94 | 1.76 | 1.94 | 1.76 | 1.90 | 1.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: -37% of the gross P&L (50% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 3.48% against 3.58%).
- Against the market: long side -1.02% a year (Sharpe -0.45), short side 4.58% (Sharpe 0.83; positive = its names lagged the market); long share -29%. Raw: long 6.85%, short -3.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 1.93% | 0.59 | 0.39 |
| mid | 18% | 0.63% | 0.20 | 0.32 |
| high | 29% | 1.02% | 0.39 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | 0.545% | 15.2% | 439 |
| CWEI@2004-01-02 |  | -0.447% | -12.5% | 1340 |
| MARA@2014-07-28 | MARA | -0.406% | -11.3% | 251 |
| IMMU@2004-01-02 |  | -0.363% | -10.1% | 926 |
| NTN@2004-01-02 | BTX | 0.319% | 8.9% | 127 |
| ANF@2004-01-02 | ANF | -0.313% | -8.7% | 2517 |
| AEGR@2010-10-22 | AEGR | 0.304% | 8.5% | 817 |
| PUMP@2017-03-17 | PUMP | 0.289% | 8.1% | 525 |
| TERP@2014-07-18 |  | -0.260% | -7.3% | 1281 |
| AVII@2004-01-02 | SRPT | -0.253% | -7.1% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.02094 | 199.7% | -4.1823% | -11.7% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.04229 | -41.2% | 1.7407% | 4.9% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.02004 | -75.9% | 1.5208% | 4.2% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.02804 | -51.5% | 1.4429% | 4.0% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.02720 | 47.2% | -1.2827% | -3.6% |  |
| 2018-07-17 | APPY@2007-08-28 | RIOT | -0.03256 | 37.6% | -1.2255% | -3.4% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.02836 | -41.8% | 1.1845% | 3.3% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.02777 | 42.4% | -1.1777% | -3.3% |  |
| 2020-02-05 | PLT@2004-01-02 | PLT | -0.03006 | -38.4% | 1.1541% | 3.2% |  |
| 2018-02-16 | APPY@2007-08-28 | RIOT | -0.03373 | -33.4% | 1.1255% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | -0.41 | -0.60 |

## Trials

Trials in this window, every evaluation counted: **14,100**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
