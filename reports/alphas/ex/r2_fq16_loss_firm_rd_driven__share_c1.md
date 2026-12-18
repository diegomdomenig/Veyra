# r2_fq16_loss_firm_rd_driven__share_c1

__share capped at 1: every loss fully explained by R&D ties at the top.

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.93 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.10 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 13% / -10% |
| rank IC (1 session ahead), mean | 0.0081 |
| IC information ratio, annualised | 1.54 |
| IC t-stat (Newey-West, 10 lags) | 4.42 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 35% |
| event IC (scored names only), mean / t-stat | 0.0058 / 2.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.78 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.82 |
| Sharpe, net, traded one session later | 0.82 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 4.11% |
| daily turnover | 4.0% |
| cost-model cost a year | 3.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.32% / 1.46% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.81 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.95 | 0.79 |
| residual Sharpe after momentum and reversal | 0.93 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.91 |
| rank IC x 100 | 0.81 | 0.91 |
| IC t-stat | 4.42 | 4.47 |
| P&L t-stat, gross, unsmoothed | 2.78 | 2.36 |
| Sharpe, gross, best-net half-life | 0.97 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.82 | 0.69 |
| best-net half-life | 2 | 2 |
| style R² | 0.21 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.97 | **0.93** | 0.34 | -0.06 | 0.09 |
| unsmoothed (h0) | 0.95 | 0.92 | 0.34 | -0.06 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.13 | 0.09 | -0.00 | -0.00 | -0.05 | 0.26 | 0.05 | 0.29 | 0.02 | -0.25 | -0.30 | -0.17 | -0.23 | 0.26 | 0.21 | 1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.79 | 0.95 | 4.00% | 0.55% | 4.4% |
| 2 | 0.82 | 0.97 | 4.11% | 0.51% | 4.0% |
| 5 | 0.79 | 0.93 | 3.96% | 0.49% | 3.9% |
| 10 | 0.73 | 0.88 | 3.66% | 0.48% | 3.8% |
| 20 | 0.70 | 0.85 | 3.48% | 0.47% | 3.7% |
| 40 | 0.78 | 0.92 | 3.80% | 0.46% | 3.6% |
| 60 | 0.74 | 0.88 | 3.54% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.81 | 0.80 | 0.82 | 0.80 | 0.82 | 0.80 | 0.77 | 0.76 | 0.74 | 0.74 | 0.74 | 0.72 | 0.71 | 0.70 | 0.73 | 0.72 | 0.73 | 0.71 | 0.72 | 0.71 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.11 | 1.57 | 1.42 | 1.50 | 1.34 | 1.57 | 1.42 |
| 2013 | 0.10 | 1.60 | 1.43 | 1.65 | 1.46 | 1.60 | 1.43 |
| 2014 | 0.94 | 1.09 | 0.94 | 0.93 | 0.76 | 1.09 | 0.94 |
| 2015 | 0.54 | 1.89 | 1.73 | 1.92 | 1.75 | 1.89 | 1.73 |
| 2016 | -0.22 | -1.65 | -1.80 | -1.57 | -1.73 | -1.65 | -1.80 |
| 2017 | 0.48 | -0.37 | -0.53 | -0.46 | -0.62 | -0.37 | -0.53 |
| 2018 | 2.13 | 2.40 | 2.26 | 2.41 | 2.26 | 2.40 | 2.26 |
| 2019 | 0.32 | -0.50 | -0.67 | -0.37 | -0.55 | -0.50 | -0.67 |
| 2020 | 1.31 | 2.26 | 2.13 | 2.25 | 2.10 | 2.26 | 2.13 |
| 2021 | 1.43 | 0.82 | 0.68 | 0.77 | 0.61 | 0.82 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.97

- Top 1% of name-days: -8% of the gross P&L (13% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 5.20% against 4.87%).
- Against the market: long side 3.32% a year (Sharpe 0.50), short side 1.46% (Sharpe 0.25; positive = its names lagged the market); long share 69%. Raw: long 11.19%, short -6.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.69% | 0.53 | 0.42 |
| mid | 17% | 0.83% | 0.28 | 0.35 |
| high | 48% | 2.35% | 0.92 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRM@2004-06-23 | CRM | 0.286% | 5.9% | 1051 |
| BVSN@2004-01-02 | BVSN | -0.254% | -5.2% | 225 |
| TQNT@2004-01-02 | TQNT | -0.238% | -4.9% | 500 |
| TSRO@2012-06-28 |  | -0.224% | -4.6% | 1407 |
| FOLD@2007-05-31 | FOLD | -0.207% | -4.2% | 1783 |
| BSX@2004-01-02 | BSX | -0.206% | -4.2% | 804 |
| ONCE@2015-01-30 |  | -0.197% | -4.0% | 951 |
| TIVO@2004-01-02 | TIVO | 0.193% | 4.0% | 240 |
| AVAN@2008-04-07 | CLDX | 0.185% | 3.8% | 907 |
| SGEN@2004-01-02 | SGEN | 0.184% | 3.8% | 2416 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01899 | 97.6% | -1.8538% | -3.8% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.02646 | 54.5% | -1.4405% | -3.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00573 | 230.9% | 1.3240% | 2.7% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | 0.03259 | 39.7% | 1.2951% | 2.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00959 | 120.1% | -1.1519% | -2.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00779 | 145.0% | -1.1291% | -2.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00599 | 170.8% | -1.0224% | -2.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00765 | 130.4% | 0.9975% | 2.1% |  |
| 2012-02-23 | LEAP@2005-06-29 | LEAP | -0.08698 | 11.0% | -0.9565% | -2.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00880 | 108.0% | -0.9510% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.95

- Top 1% of name-days: -10% of the gross P&L (13% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 5.11% against 4.80%).
- Against the market: long side 3.35% a year (Sharpe 0.50), short side 1.37% (Sharpe 0.23; positive = its names lagged the market); long share 71%. Raw: long 11.22%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.60% | 0.50 | 0.42 |
| mid | 20% | 0.96% | 0.32 | 0.35 |
| high | 47% | 2.23% | 0.88 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRM@2004-06-23 | CRM | 0.285% | 5.9% | 1043 |
| BVSN@2004-01-02 | BVSN | -0.250% | -5.2% | 225 |
| TSRO@2012-06-28 |  | -0.227% | -4.7% | 1407 |
| TQNT@2004-01-02 | TQNT | -0.220% | -4.6% | 496 |
| FOLD@2007-05-31 | FOLD | -0.211% | -4.4% | 1783 |
| TIVO@2004-01-02 | TIVO | 0.208% | 4.3% | 228 |
| BSX@2004-01-02 | BSX | -0.206% | -4.3% | 792 |
| ONCE@2015-01-30 |  | -0.205% | -4.3% | 947 |
| NKTR@2004-01-02 | NKTR | 0.190% | 4.0% | 2223 |
| REGN@2004-01-02 | REGN | 0.186% | 3.9% | 137 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01902 | 97.6% | -1.8567% | -3.9% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.02645 | 54.5% | -1.4405% | -3.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00568 | 230.9% | 1.3118% | 2.7% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | 0.03270 | 39.7% | 1.2994% | 2.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00964 | 120.1% | -1.1575% | -2.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00780 | 145.0% | -1.1309% | -2.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00621 | 170.8% | -1.0601% | -2.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00778 | 130.4% | 1.0147% | 2.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.01040 | 95.9% | 0.9976% | 2.1% |  |
| 2012-02-16 | LEAP@2005-06-29 | LEAP | -0.09649 | 10.3% | -0.9959% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.59 | 1.85 |

## Trials

Trials in this window, every evaluation counted: **51,116**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
