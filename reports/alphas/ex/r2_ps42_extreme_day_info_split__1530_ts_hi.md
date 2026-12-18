# r2_ps42_extreme_day_info_split__1530_ts_hi

Contrast for __1530_ts: every big move followed at age 0, the high-info ones (info >= 0.25) faded at ages 1 .. 5.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -28% / 17% / 42% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.83 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.45 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -1.13 |
| annual return, net of 5 bps | -1.09% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.04% / -0.27% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.46 |
| residual Sharpe after momentum and reversal | 0.35 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.45 |
| rank IC x 100 | 0.05 | 0.05 |
| IC t-stat | 0.83 | 0.71 |
| P&L t-stat, gross, unsmoothed | 1.15 | 1.35 |
| Sharpe, gross, best-net half-life | -0.10 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.48 |
| best-net half-life | 60 | 20 |
| style R² | 0.39 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.39 | **0.35** | -0.13 | 0.18 | 0.02 |
| unsmoothed (h0) | 0.39 | 0.35 | -0.13 | 0.18 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.12 | -0.09 | 0.01 | -0.03 | 0.07 | -0.53 | 0.20 | -0.19 | -0.18 | 0.23 | 0.19 | 0.12 | 0.17 | -0.14 | 0.39 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.45 | 0.39 | -10.03% | 12.48% | 99.1% |
| 2 | -1.05 | 0.36 | -4.61% | 5.95% | 47.2% |
| 5 | -0.88 | 0.23 | -2.78% | 3.27% | 25.9% |
| 10 | -0.70 | 0.20 | -1.69% | 1.92% | 15.2% |
| 20 | -0.58 | 0.10 | -1.20% | 1.15% | 9.1% |
| 40 | -0.55 | -0.04 | -1.10% | 0.76% | 6.0% |
| 60 | -0.54 | -0.10 | -1.09% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | -0.01 | -0.07 | -0.01 | -0.01 | -0.02 | -0.01 | -0.02 | -0.03 | -0.03 | 0.04 | -0.01 | -0.07 | -0.08 | 0.06 | 0.11 | 0.12 | 0.14 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 2.03 | -0.75 | 2.03 | -0.75 | 0.28 | -0.27 |
| 2013 | 0.07 | 0.49 | -2.51 | 0.49 | -2.51 | -0.89 | -1.51 |
| 2014 | -0.14 | -0.33 | -2.64 | -0.33 | -2.64 | -0.20 | -0.72 |
| 2015 | -0.09 | 0.84 | -1.58 | 0.84 | -1.58 | -0.73 | -1.19 |
| 2016 | 0.11 | -0.63 | -2.49 | -0.63 | -2.49 | 1.45 | 0.93 |
| 2017 | 0.11 | 0.22 | -2.01 | 0.22 | -2.01 | -0.95 | -1.42 |
| 2018 | 0.06 | 0.62 | -1.62 | 0.62 | -1.62 | -0.99 | -1.46 |
| 2019 | -0.04 | 1.37 | -0.82 | 1.37 | -0.82 | 1.04 | 0.59 |
| 2020 | 0.15 | -0.05 | -1.02 | -0.05 | -1.02 | 0.53 | 0.21 |
| 2021 | -0.17 | 0.52 | -0.89 | 0.52 | -0.89 | -0.76 | -1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.39

- Top 1% of name-days: -28% of the gross P&L (17% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 2.33% against 2.70%).
- Against the market: long side -1.03% a year (Sharpe -0.19), short side 3.73% (Sharpe 0.69; positive = its names lagged the market); long share -38%. Raw: long 6.83%, short -4.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.99% | 0.25 | 0.32 |
| mid | 43% | 1.15% | 0.24 | 0.34 |
| high | 21% | 0.56% | 0.17 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 | IMMU | 0.439% | 16.3% | 78 |
| GME@2004-01-02 | GME | 0.372% | 13.8% | 170 |
| RETA@2016-05-26 | RETA | -0.302% | -11.2% | 64 |
| AVII@2004-01-02 | SRPT | -0.295% | -10.9% | 223 |
| ESPR@2013-06-26 | ESPR | -0.290% | -10.8% | 176 |
| CCXI@2012-02-08 | CCXI | 0.269% | 10.0% | 25 |
| PRVB@2018-07-24 | PRVB | 0.263% | 9.8% | 32 |
| ASPS@2009-08-10 | ASPS | 0.242% | 9.0% | 195 |
| IPOC@2020-06-12 | CLOV | 0.222% | 8.2% | 3 |
| LJPC@2004-01-02 | LJPC | 0.209% | 7.8% | 47 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.06038 | 99.8% | 6.0247% | 22.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.03350 | 85.8% | 2.8748% | 10.7% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | -0.08929 | -28.7% | 2.5668% | 9.5% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.03078 | 73.9% | -2.2733% | -8.4% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | -0.05418 | -38.4% | 2.0799% | 7.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.01407 | 134.8% | 1.8965% | 7.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.02152 | 85.3% | -1.8360% | -6.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.01725 | 96.0% | 1.6553% | 6.1% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.02840 | 57.0% | -1.6187% | -6.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.02146 | 74.1% | -1.5915% | -5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.02 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **38,782**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
