# r2_pr17_predicted_jump_premium__annual_half_s

__annual in the less liquid half only.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.78 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.74 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 180% / 18% / 31% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.96 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.48 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.01 |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -4.66 |
| annual return, net of 5 bps | -1.18% |
| daily turnover | 18.9% |
| cost-model cost a year | 10.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.46% / -0.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.81 | 0.83 |
| residual Sharpe after momentum and reversal | 0.78 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.75 |
| rank IC x 100 | 0.13 | 0.15 |
| IC t-stat | 0.96 | 1.14 |
| P&L t-stat, gross, unsmoothed | 2.48 | 2.47 |
| Sharpe, gross, best-net half-life | 0.71 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 | -0.49 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.81 | **0.78** | -0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.81 | 0.78 | -0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.00 | -0.01 | -0.02 | 0.02 | 0.04 | 0.02 | -0.05 | -0.02 | -0.02 | 0.00 | 0.06 | 0.01 | 0.05 | 0.02 | 0.02 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | 0.81 | -2.12% | 3.56% | 28.3% |
| 2 | -0.58 | 0.71 | -1.18% | 2.38% | 18.9% |
| 5 | -0.74 | 0.34 | -1.41% | 1.81% | 14.4% |
| 10 | -0.90 | 0.01 | -1.64% | 1.41% | 11.2% |
| 20 | -0.88 | -0.14 | -1.58% | 1.08% | 8.6% |
| 40 | -0.69 | -0.11 | -1.26% | 0.82% | 6.5% |
| 60 | -0.58 | -0.06 | -1.06% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.10 | 0.12 | 0.14 | 0.12 | 0.10 | 0.11 | 0.01 | 0.00 | -0.03 | -0.02 | -0.07 | -0.02 | -0.04 | -0.07 | -0.03 | -0.03 | 0.01 | -0.03 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 1.39 | -0.56 | 1.39 | -0.56 | 0.94 | -0.54 |
| 2013 | -0.68 | -0.20 | -2.64 | -0.20 | -2.64 | -0.13 | -1.77 |
| 2014 | 0.50 | 1.36 | -0.81 | 1.36 | -0.81 | 1.34 | -0.24 |
| 2015 | -0.07 | 0.39 | -1.45 | 0.39 | -1.45 | 0.33 | -0.99 |
| 2016 | -0.69 | 1.45 | -0.44 | 1.45 | -0.44 | 2.13 | 0.74 |
| 2017 | 0.55 | 1.13 | -0.87 | 1.13 | -0.87 | 1.91 | 0.64 |
| 2018 | 0.00 | 0.95 | -0.85 | 0.95 | -0.85 | 1.81 | 0.50 |
| 2019 | 0.83 | 0.11 | -1.78 | 0.11 | -1.78 | -0.79 | -2.17 |
| 2020 | 0.78 | 2.25 | 0.87 | 2.25 | 0.87 | 0.85 | -0.09 |
| 2021 | 0.09 | -1.04 | -2.68 | -1.04 | -2.68 | -1.01 | -2.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.81

- Top 1% of name-days: 180% of the gross P&L (18% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.45% against 1.69%).
- Against the market: long side 1.48% a year (Sharpe 0.55), short side 0.19% (Sharpe 0.09; positive = its names lagged the market); long share 89%. Raw: long 9.37%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 1.26% | 0.68 | 0.64 |
| mid | 26% | 0.44% | 0.32 | 0.36 |
| high | -0% | -0.00% | -0.11 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOV@2004-01-02 | MOV | 0.136% | 8.0% | 2517 |
| AIMT@2015-08-06 | AIMT | 0.096% | 5.7% | 635 |
| PRTA@2012-12-21 | PRTA | 0.082% | 4.8% | 1725 |
| ATU@2004-01-02 | EPAC | -0.081% | -4.8% | 2491 |
| SPWRA@2008-09-30 | SPWR | 0.073% | 4.3% | 819 |
| AMBA@2012-10-10 | AMBA | 0.073% | 4.3% | 446 |
| LCI@2004-01-02 | LCI | -0.073% | -4.3% | 1027 |
| VSAT@2004-01-02 | VSAT | 0.072% | 4.2% | 2195 |
| FLXN@2014-02-12 |  | 0.071% | 4.2% | 999 |
| HTI@2004-11-01 | HALO | 0.070% | 4.2% | 2275 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00545 | 171.6% | 0.9354% | 5.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00607 | 146.0% | 0.8860% | 5.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00575 | 99.8% | 0.5736% | 3.4% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00678 | 78.7% | 0.5335% | 3.2% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00567 | 92.4% | 0.5243% | 3.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00430 | 121.7% | 0.5230% | 3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00218 | 230.9% | 0.5040% | 3.0% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00524 | -82.8% | -0.4338% | -2.6% | yes |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00563 | -75.9% | -0.4274% | -2.5% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.00676 | 57.4% | 0.3884% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.13 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **6,442**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
