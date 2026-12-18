# r2_fl18_accountability_cluster__box

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; held flat for 126 sessions (a box instead of a decay).

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -160% / 35% / -33% |
| rank IC (1 session ahead), mean | -0.0041 |
| IC information ratio, annualised | -0.68 |
| IC t-stat (Newey-West, 10 lags) | -2.25 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0115 / -3.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.01 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 1.01% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.05% / 1.72% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.40 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.62 | 0.40 |
| residual Sharpe after momentum and reversal | 0.62 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.39 |
| rank IC x 100 | -0.41 | -0.00 |
| IC t-stat | -2.25 | -0.00 |
| P&L t-stat, gross, unsmoothed | 2.01 | 1.24 |
| Sharpe, gross, best-net half-life | 0.62 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.24 |
| best-net half-life | 2 | 2 |
| style R² | 0.05 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.62 | **0.62** | 0.04 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.62 | 0.62 | 0.04 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | -0.16 | 0.08 | -0.02 | -0.15 | 0.04 | 0.04 | -0.03 | 0.14 | -0.00 | 0.02 | 0.07 | 0.06 | -0.03 | 0.05 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.34 | 0.62 | 0.93% | 0.54% | 4.3% |
| 2 | 0.37 | 0.62 | 1.01% | 0.44% | 3.5% |
| 5 | 0.35 | 0.59 | 0.95% | 0.40% | 3.2% |
| 10 | 0.34 | 0.58 | 0.90% | 0.38% | 3.0% |
| 20 | 0.30 | 0.54 | 0.77% | 0.36% | 2.8% |
| 40 | 0.19 | 0.44 | 0.47% | 0.34% | 2.7% |
| 60 | 0.14 | 0.39 | 0.32% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.41 | -0.40 | -0.43 | -0.45 | -0.44 | -0.43 | -0.41 | -0.42 | -0.41 | -0.39 | -0.40 | -0.41 | -0.42 | -0.40 | -0.40 | -0.40 | -0.38 | -0.39 | -0.38 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.70 | -0.86 | -1.19 | -0.86 | -1.19 | -0.79 | -1.08 |
| 2013 | -0.28 | 1.05 | 0.65 | 1.05 | 0.65 | 0.91 | 0.56 |
| 2014 | -0.61 | 1.29 | 0.90 | 1.29 | 0.90 | 1.47 | 1.13 |
| 2015 | -0.46 | 0.46 | 0.13 | 0.46 | 0.13 | 0.57 | 0.28 |
| 2016 | -0.07 | 0.49 | 0.19 | 0.49 | 0.19 | 0.54 | 0.28 |
| 2017 | -0.47 | -0.91 | -1.22 | -0.91 | -1.22 | -0.89 | -1.15 |
| 2018 | 0.71 | 1.55 | 1.27 | 1.55 | 1.27 | 1.57 | 1.32 |
| 2019 | -0.13 | -0.11 | -0.43 | -0.11 | -0.43 | -0.25 | -0.53 |
| 2020 | -0.27 | 1.13 | 0.89 | 1.13 | 0.89 | 0.97 | 0.76 |
| 2021 | -1.88 | 1.47 | 1.27 | 1.47 | 1.27 | 1.52 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.62

- Top 1% of name-days: -160% of the gross P&L (35% of the absolute contributions); top 10 names: -33%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.48% against 1.72%).
- Against the market: long side -0.07% a year (Sharpe -0.04), short side 1.77% (Sharpe 0.52; positive = its names lagged the market); long share -4%. Raw: long 7.80%, short -6.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 1.11% | 0.60 | 0.40 |
| mid | 55% | 0.95% | 0.52 | 0.33 |
| high | -20% | -0.34% | -0.22 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.193% | -11.2% | 251 |
| APPY@2007-08-28 | RIOT | 0.172% | 10.0% | 439 |
| ADPT@2014-06-25 | ADPT | 0.157% | 9.1% | 442 |
| CWEI@2004-01-02 |  | -0.153% | -8.8% | 1340 |
| BE@2018-07-25 | BE | -0.150% | -8.7% | 547 |
| ANF@2004-01-02 | ANF | -0.141% | -8.2% | 2517 |
| PUMP@2017-03-17 | PUMP | 0.138% | 8.0% | 525 |
| NVAX@2004-01-02 | NVAX | -0.136% | -7.9% | 985 |
| PTC@2004-01-02 | PAR | -0.134% | -7.7% | 442 |
| FLR@2004-01-02 | FLR | -0.125% | -7.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00606 | 199.7% | -1.2106% | -7.0% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01148 | 64.9% | -0.7445% | -4.3% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00958 | -75.9% | 0.7268% | 4.2% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00838 | 76.2% | -0.6382% | -3.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00673 | 85.8% | -0.5778% | -3.4% |  |
| 2021-01-27 | SRNE@2013-10-25 | SRNE | -0.01111 | 46.2% | -0.5128% | -3.0% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.00781 | -64.1% | 0.5005% | 2.9% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.01099 | 45.2% | -0.4971% | -2.9% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00578 | -85.4% | 0.4933% | 2.9% | yes |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00718 | -68.0% | 0.4885% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.31 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **13,064**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
