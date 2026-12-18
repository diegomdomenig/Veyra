# r2_ow23_forced_vs_chosen_selling__fb

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); forced sales minus forced purchases (flow >= +15%, adds to >= 60%): Coval-Stafford.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.30** |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.17 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.27 / -0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 18% / 14% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.64 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.95 |
| Sharpe, net, traded one session later | -0.78 |
| Sharpe, net of the cost model ($100M) | -1.14 |
| annual return, net of 5 bps | -1.39% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.38% / -0.44% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.30 | -0.20 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.30 | -0.23 |
| residual Sharpe after momentum and reversal | -0.17 | -0.29 |
| Sharpe, gross, returns clipped at ±30% | -0.27 | -0.21 |
| rank IC x 100 | 0.04 | -0.06 |
| IC t-stat | 0.64 | -0.91 |
| P&L t-stat, gross, unsmoothed | -0.92 | -0.70 |
| Sharpe, gross, best-net half-life | -0.40 | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 | -0.47 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.30 | **-0.17** | -0.07 | -0.04 | 0.04 |
| unsmoothed (h0) | -0.30 | -0.17 | -0.07 | -0.04 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.10 | -0.31 | -0.00 | 0.03 | -0.13 | -0.22 | -0.02 | -0.20 | 0.05 | 0.13 | 0.18 | 0.32 | 0.30 | -0.23 | 0.27 | -1.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | -0.30 | -1.69% | 0.91% | 7.2% |
| 2 | -0.84 | -0.31 | -1.47% | 0.67% | 5.3% |
| 5 | -0.87 | -0.39 | -1.52% | 0.58% | 4.6% |
| 10 | -0.89 | -0.45 | -1.56% | 0.52% | 4.2% |
| 20 | -0.85 | -0.45 | -1.52% | 0.47% | 3.7% |
| 40 | -0.78 | -0.42 | -1.43% | 0.41% | 3.3% |
| 60 | -0.73 | -0.40 | -1.39% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.05 | 0.05 | 0.06 | 0.05 | 0.03 | 0.01 | 0.03 | 0.03 | 0.03 | 0.04 | 0.04 | 0.05 | 0.04 | 0.03 | 0.03 | 0.04 | 0.05 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | -0.27 | -1.15 | -0.27 | -1.15 | -0.22 | -0.68 |
| 2013 | 0.24 | 1.03 | 0.01 | 1.03 | 0.01 | 0.10 | -0.37 |
| 2014 | -0.00 | -2.15 | -2.92 | -2.15 | -2.92 | -2.11 | -2.53 |
| 2015 | -0.12 | -0.60 | -1.38 | -0.60 | -1.38 | -0.91 | -1.31 |
| 2016 | -0.05 | 0.41 | -0.22 | 0.41 | -0.22 | -0.45 | -0.84 |
| 2017 | 0.07 | 0.25 | -0.48 | 0.25 | -0.48 | -0.28 | -0.74 |
| 2018 | 0.07 | -0.39 | -1.12 | -0.39 | -1.12 | -0.40 | -0.79 |
| 2019 | 0.04 | -0.60 | -1.25 | -0.60 | -1.25 | -0.61 | -0.94 |
| 2020 | -0.24 | -1.38 | -1.90 | -1.38 | -1.90 | -0.90 | -1.17 |
| 2021 | 0.28 | 0.66 | 0.22 | 0.66 | 0.22 | 0.80 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.30

- Top 1% of name-days: 26% of the gross P&L (18% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe -0.27 (return a year -0.46% against -0.53%).
- Against the market: long side -0.36% a year (Sharpe -0.26), short side -0.22% (Sharpe -0.14; positive = its names lagged the market); long share 61%. Raw: long 7.51%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | -0.13% | -0.12 | 0.33 |
| mid | 64% | -0.34% | -0.29 | 0.38 |
| high | 11% | -0.06% | -0.06 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.062% | -11.9% | 1574 |
| OSTK@2004-01-02 | OSTK | 0.061% | -11.6% | 2181 |
| ITMN@2004-01-02 |  | -0.060% | 11.5% | 691 |
| ICPT@2012-10-11 | ICPT | -0.049% | 9.4% | 2014 |
| ZONA@2004-01-02 | RPRX | -0.049% | 9.2% | 674 |
| SM@2004-01-02 | SM | 0.048% | -9.1% | 2307 |
| BLDP@2004-01-02 | BLDP | 0.047% | -8.9% | 525 |
| MAXR@2017-10-10 | MAXR | -0.044% | 8.4% | 756 |
| AERI@2013-10-25 | AERI | -0.044% | 8.4% | 1723 |
| AVII@2004-01-02 | SRPT | -0.044% | 8.3% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00270 | 170.8% | -0.4607% | 8.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00145 | 281.1% | -0.4068% | 7.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00234 | 172.2% | 0.4032% | -7.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00271 | 99.8% | 0.2706% | -5.2% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00313 | 78.7% | -0.2465% | 4.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00227 | 103.9% | 0.2356% | -4.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00236 | 95.9% | -0.2266% | 4.3% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00233 | 92.8% | -0.2158% | 4.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00231 | 92.5% | 0.2140% | -4.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00250 | 83.0% | 0.2075% | -4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.00 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **23,928**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
