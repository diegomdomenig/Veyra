# r2_al1_fda_decision_reaction_drift__ap_univ_cont

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, the whole universe as the control group, x = clip(RZ, +-4) without threshold, decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.19** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.07 / -0.24 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.09 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 141% / 55% / 300% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.15 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0096 / -0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.58 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.05% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / -0.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.13 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.18 | -0.07 |
| residual Sharpe after momentum and reversal | 0.07 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | 0.02 |
| rank IC x 100 | -0.04 | -0.03 |
| IC t-stat | -0.15 | -0.15 |
| P&L t-stat, gross, unsmoothed | -0.58 | -0.22 |
| Sharpe, gross, best-net half-life | 0.19 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.02 |
| best-net half-life | 40 | 40 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.19 | **0.07** | 0.16 | 0.11 | 0.03 |
| unsmoothed (h0) | -0.18 | -0.24 | 0.08 | 0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.00 | 0.02 | 0.01 | -0.01 | 0.04 | 0.13 | -0.08 | 0.10 | -0.01 | -0.09 | -0.07 | -0.07 | -0.07 | 0.10 | 0.03 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | -0.18 | -3.63% | 2.42% | 19.2% |
| 2 | -0.58 | -0.24 | -3.22% | 1.65% | 13.1% |
| 5 | -0.60 | -0.32 | -3.28% | 1.29% | 10.2% |
| 10 | -0.47 | -0.23 | -2.47% | 1.04% | 8.2% |
| 20 | -0.09 | 0.12 | -0.44% | 0.79% | 6.3% |
| 40 | 0.01 | 0.19 | 0.05% | 0.63% | 5.0% |
| 60 | -0.02 | 0.16 | -0.07% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | 0.07 | -0.13 | -0.06 | 0.09 | 0.02 | -0.04 | 0.08 | 0.19 | 0.26 | 0.40 | 0.51 | 0.35 | 0.38 | 0.50 | 0.39 | 0.34 | 0.30 | 0.22 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.57 | 1.37 | 1.21 | -0.10 | -0.52 | 1.37 | 1.21 |
| 2013 | 0.32 | 1.38 | 1.15 | -0.51 | -1.08 | 1.38 | 1.15 |
| 2014 | 0.90 | 0.41 | 0.23 | -1.87 | -2.37 | 0.41 | 0.23 |
| 2015 | 0.68 | 0.17 | -0.03 | 0.45 | -0.13 | 0.17 | -0.03 |
| 2016 | 0.73 | 0.12 | -0.05 | 0.21 | -0.21 | 0.12 | -0.05 |
| 2017 | -0.34 | -0.44 | -0.69 | 0.02 | -0.56 | -0.44 | -0.69 |
| 2018 | -0.35 | -1.93 | -2.11 | -0.76 | -1.26 | -1.93 | -2.11 |
| 2019 | 0.56 | -0.49 | -0.69 | 1.81 | 1.35 | -0.49 | -0.69 |
| 2020 | -0.93 | 0.79 | 0.63 | -0.34 | -0.78 | 0.79 | 0.63 |
| 2021 | -1.53 | 0.13 | -0.03 | -1.20 | -1.68 | 0.13 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.19

- Top 1% of name-days: 141% of the gross P&L (55% of the absolute contributions); top 10 names: 300%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.43% against 0.93%).
- Against the market: long side 1.00% a year (Sharpe 0.18), short side -0.09% (Sharpe -0.02; positive = its names lagged the market); long share 110%. Raw: long 8.88%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -113% | -1.05% | -0.43 | 0.18 |
| mid | 22% | 0.21% | 0.08 | 0.20 |
| high | 191% | 1.77% | 0.46 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HZNP@2011-07-28 | HZNP | 0.710% | 76.4% | 2015 |
| INCY@2004-01-02 | INCY | 0.532% | 57.3% | 2517 |
| JNJ@2004-01-02 | JNJ | -0.512% | -55.1% | 2517 |
| ABBVw@2012-12-10 | ABBV | 0.503% | 54.2% | 2035 |
| EXEL@2004-01-02 | EXEL | 0.446% | 48.0% | 1648 |
| VRTX@2004-01-02 | VRTX | 0.421% | 45.3% | 2517 |
| HSP@2004-05-03 |  | -0.397% | -42.8% | 943 |
| LLY@2004-01-02 | LLY | 0.392% | 42.2% | 2517 |
| ARRY@2004-01-02 |  | 0.359% | 38.7% | 1015 |
| REGN@2004-01-02 | REGN | 0.328% | 35.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.04405 | 56.9% | 2.5083% | 27.0% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.04504 | 55.4% | 2.4932% | 26.9% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.06454 | -34.0% | 2.1933% | 23.6% |  |
| 2012-08-08 | HZNP@2011-07-28 | HZNP | -0.14097 | -11.0% | 1.5543% | 16.8% |  |
| 2016-08-09 | VRX@2004-01-02 | VRX | -0.05530 | 25.4% | -1.4065% | -15.2% |  |
| 2012-08-14 | HZNP@2011-07-28 | HZNP | -0.15830 | -7.9% | 1.2573% | 13.6% |  |
| 2016-06-06 | EXEL@2004-01-02 | EXEL | 0.11084 | 11.2% | 1.2447% | 13.4% |  |
| 2012-08-20 | HZNP@2011-07-28 | HZNP | -0.16218 | -7.6% | 1.2308% | 13.3% |  |
| 2015-02-05 | HSP@2004-05-03 | HSP | -0.03372 | 35.2% | -1.1885% | -12.8% |  |
| 2017-09-19 | SUPN@2012-05-01 | SUPN | -0.04889 | -23.4% | 1.1421% | 12.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: 63% of the gross P&L (50% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -1.32% against -0.98%).
- Against the market: long side -0.96% a year (Sharpe -0.17), short side -0.05% (Sharpe -0.01; positive = its names lagged the market); long share 95%. Raw: long 6.75%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | -0.26% | -0.09 | 0.18 |
| mid | 17% | -0.17% | -0.06 | 0.17 |
| high | 57% | -0.56% | -0.12 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | -0.767% | 78.0% | 2344 |
| ARRY@2004-01-02 |  | 0.723% | -73.5% | 975 |
| AMGN@2004-01-02 | AMGN | -0.634% | 64.5% | 2344 |
| JNJ@2004-01-02 | JNJ | -0.622% | 63.3% | 2344 |
| MRK@2004-01-02 | MRK | 0.508% | -51.7% | 2344 |
| MYL@2004-01-02 |  | -0.374% | 38.0% | 2074 |
| PFE@2004-01-02 | PFE | 0.362% | -36.8% | 2344 |
| JAZZ@2007-06-01 | JAZZ | 0.349% | -35.5% | 2344 |
| BIIB@2004-01-02 | BIIB | -0.349% | 35.5% | 2344 |
| ESPR@2013-06-26 | ESPR | 0.343% | -34.9% | 1724 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-09 | VRX@2004-01-02 | VRX | -0.13701 | 25.4% | -3.4849% | 35.5% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.06112 | 56.9% | 3.4807% | -35.4% |  |
| 2020-10-15 | VRTX@2004-01-02 | VRTX | 0.08580 | -20.7% | -1.7756% | 18.1% |  |
| 2020-03-12 | PBYI@2012-10-19 | PBYI | -0.08100 | -20.3% | 1.6427% | -16.7% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.11352 | 14.3% | 1.6245% | -16.5% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.08163 | -18.5% | 1.5117% | -15.4% |  |
| 2016-08-05 | MRK@2004-01-02 | MRK | 0.13730 | 10.4% | 1.4290% | -14.6% |  |
| 2018-08-27 | ALNY@2004-05-28 | ALNY | -0.08692 | 16.2% | -1.4105% | 14.4% |  |
| 2019-10-08 | PBYI@2012-10-19 | PBYI | -0.06167 | -21.9% | 1.3535% | -13.8% |  |
| 2018-11-01 | RDUS@2014-06-06 | RDUS | -0.10862 | 12.1% | -1.3175% | 13.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.05 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **18,104**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
