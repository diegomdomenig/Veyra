# r2_lc11_passenger_rev__late

[D] moves of t-1 matched with articles known on t (the after-close and morning write-ups), own-news test t-2..t.

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.17** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.17 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.16 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 20% / 55% / -14% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.53 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0224 / -1.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.52 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.27 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -1.47 |
| annual return, net of 5 bps | -1.76% |
| daily turnover | 6.3% |
| cost-model cost a year | 2.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.25% / -0.42% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.17 | -0.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.17 | -0.06 |
| residual Sharpe after momentum and reversal | -0.17 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | -0.16 | -0.05 |
| rank IC x 100 | -0.14 | -0.18 |
| IC t-stat | -0.53 | -1.06 |
| P&L t-stat, gross, unsmoothed | -0.52 | -0.19 |
| Sharpe, gross, best-net half-life | -0.31 | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 | -0.52 |
| best-net half-life | 40 | 40 |
| style R² | 0.05 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.17 | **-0.17** | -0.04 | 0.03 | 0.00 |
| unsmoothed (h0) | -0.17 | -0.17 | -0.04 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.09 | -0.07 | 0.05 | 0.00 | -0.03 | -0.16 | -0.05 | 0.01 | -0.01 | 0.07 | 0.07 | 0.10 | 0.07 | -0.03 | 0.05 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.27 | -0.17 | -19.15% | 17.53% | 139.1% |
| 2 | -1.66 | -0.49 | -8.86% | 6.01% | 47.7% |
| 5 | -1.18 | -0.29 | -4.35% | 3.05% | 24.2% |
| 10 | -0.92 | -0.21 | -2.71% | 1.83% | 14.5% |
| 20 | -0.79 | -0.23 | -1.97% | 1.15% | 9.1% |
| 40 | -0.77 | -0.31 | -1.76% | 0.80% | 6.3% |
| 60 | -0.78 | -0.37 | -1.76% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | 0.03 | -0.07 | -0.05 | 0.04 | -0.30 | 0.65 | 0.42 | -0.09 | 0.20 | -0.12 | -0.35 | -0.32 | 0.19 | -0.02 | 0.05 | -0.59 | -0.14 | 0.20 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | -1.07 | -3.07 | -1.07 | -3.07 | 1.31 | 0.82 |
| 2013 | -0.54 | 1.42 | -0.26 | 1.42 | -0.26 | 0.31 | -0.30 |
| 2014 | 0.40 | 0.17 | -3.27 | 0.17 | -3.27 | -0.19 | -0.94 |
| 2015 | -1.65 | -0.83 | -3.17 | -0.83 | -3.17 | 0.52 | -0.11 |
| 2016 | -0.75 | -1.32 | -3.87 | -1.32 | -3.87 | -0.46 | -1.09 |
| 2017 | 1.32 | 3.14 | 0.65 | 3.14 | 0.65 | 1.08 | 0.53 |
| 2018 | 0.47 | -0.23 | -2.04 | -0.23 | -2.04 | -0.45 | -0.96 |
| 2019 | -0.05 | -1.95 | -4.01 | -1.95 | -4.01 | -0.44 | -0.91 |
| 2020 | -0.93 | 0.24 | -1.48 | 0.24 | -1.48 | -1.83 | -2.22 |
| 2021 | -0.04 | -1.53 | -3.38 | -1.53 | -3.38 | -1.12 | -1.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.17

- Top 1% of name-days: 20% of the gross P&L (55% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -1.32% against -1.42%).
- Against the market: long side -0.33% a year (Sharpe -0.05), short side -0.93% (Sharpe -0.13; positive = its names lagged the market); long share 26%. Raw: long 5.91%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | -1.25% | -0.32 | 0.20 |
| mid | 100% | -1.42% | -0.25 | 0.21 |
| high | -88% | 1.25% | 0.20 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| YELP@2012-03-02 | YELP | 0.841% | -59.2% | 1730 |
| URBN@2004-01-02 | URBN | -0.604% | 42.5% | 1970 |
| SNX@2004-01-02 | SNX | -0.591% | 41.6% | 1970 |
| NRG@2004-03-25 | NRG | 0.527% | -37.0% | 1970 |
| WYNN@2004-01-02 | WYNN | -0.477% | 33.5% | 1970 |
| KMRT@2004-01-02 | SHLD | 0.444% | -31.2% | 1278 |
| XON@2013-08-08 | XON | 0.428% | -30.1% | 1056 |
| GIII@2004-01-02 | GIII | -0.390% | 27.5% | 1970 |
| GPS@2004-01-02 | GPS | 0.364% | -25.6% | 1970 |
| ONNN@2004-01-02 | ON | -0.346% | 24.4% | 1970 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-05-02 | YELP@2012-03-02 | YELP | 0.31435 | 27.4% | 8.5980% | -60.5% |  |
| 2012-08-21 | URBN@2004-01-02 | URBN | -0.36734 | 18.2% | -6.6939% | 47.1% |  |
| 2017-07-12 | NRG@2004-03-25 | NRG | 0.17267 | 29.4% | 5.0741% | -35.7% |  |
| 2018-05-11 | XON@2013-08-08 | XON | -0.23377 | -19.6% | 4.5901% | -32.3% |  |
| 2019-01-11 | SNX@2004-01-02 | SNX | -0.32179 | 12.3% | -3.9469% | 27.8% |  |
| 2013-06-04 | GIII@2004-01-02 | GIII | -0.17759 | 21.2% | -3.7687% | 26.5% |  |
| 2020-04-17 | GPS@2004-01-02 | GPS | 0.34809 | 9.4% | 3.2847% | -23.1% |  |
| 2016-06-27 | ONNN@2004-01-02 | ON | 0.34670 | -9.4% | -3.2420% | 22.8% |  |
| 2018-01-22 | WYNN@2004-01-02 | WYNN | -0.36828 | 8.7% | -3.1961% | 22.5% |  |
| 2016-11-29 | KNDI@2008-03-18 | KNDI | -0.25692 | 11.9% | -3.0525% | 21.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.19 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **14,478**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
