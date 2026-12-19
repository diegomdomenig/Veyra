# r2_an34_pt_against_price__mkt_h10

As mkt, DECAY over 10 sessions.

Family AN, catalogue idea AN34; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.27 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -75% / 12% / -51% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 1.98 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0142 / 1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.14 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -2.53 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 10.8% |
| cost-model cost a year | 15.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.57% / 2.34% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 19% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.83.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.33 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.34 | 0.33 |
| residual Sharpe after momentum and reversal | 0.27 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.40 |
| rank IC x 100 | 0.21 | 0.23 |
| IC t-stat | 1.98 | 1.98 |
| P&L t-stat, gross, unsmoothed | 1.14 | 1.20 |
| Sharpe, gross, best-net half-life | 0.34 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.11 |
| best-net half-life | 0 | 0 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.34 | **0.27** | 0.11 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.34 | 0.27 | 0.11 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.02 | 0.09 | 0.05 | -0.04 | 0.07 | 0.12 | -0.01 | 0.14 | -0.05 | -0.06 | -0.06 | -0.09 | -0.06 | 0.09 | 0.04 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.34 | 0.32% | 1.36% | 10.8% |
| 2 | -0.13 | 0.05 | -0.63% | 0.82% | 6.5% |
| 5 | -0.06 | 0.09 | -0.26% | 0.60% | 4.7% |
| 10 | -0.17 | -0.03 | -0.63% | 0.44% | 3.5% |
| 20 | -0.18 | -0.06 | -0.58% | 0.30% | 2.4% |
| 40 | -0.25 | -0.15 | -0.92% | 0.26% | 2.0% |
| 60 | -0.21 | -0.12 | -0.81% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.20 | 0.19 | 0.21 | 0.17 | 0.07 | -0.01 | -0.11 | 0.01 | 0.03 | 0.01 | 0.04 | 0.15 | 0.00 | 0.11 | 0.06 | 0.05 | 0.04 | 0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.47 | -0.42 | -0.64 | -0.42 | -0.64 | -0.42 | -0.64 |
| 2013 | 0.16 | 0.10 | -0.33 | 0.10 | -0.33 | 0.10 | -0.33 |
| 2014 | 0.18 | -1.00 | -1.11 | -1.00 | -1.11 | -1.00 | -1.11 |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2019 | 0.93 | 1.93 | 1.62 | 1.93 | 1.62 | 1.93 | 1.62 |
| 2020 | 0.28 | 1.38 | 0.83 | 1.38 | 0.83 | 1.38 | 0.83 |
| 2021 | 0.02 | -0.27 | -0.71 | -0.27 | -0.71 | -0.27 | -0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.34

- Top 1% of name-days: -75% of the gross P&L (12% of the absolute contributions); top 10 names: -51%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 2.23% against 1.73%).
- Against the market: long side -0.57% a year (Sharpe -0.13), short side 2.34% (Sharpe 0.67; positive = its names lagged the market); long share -32%. Raw: long 3.72%, short -1.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.60% | 0.28 | 0.03 |
| mid | 65% | 1.12% | 0.29 | 0.06 |
| high | 0% | 0.00% | 0.00 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RLGY@2012-10-11 | RLGY | -0.418% | -24.2% | 10 |
| TWOU@2014-03-28 | TWOU | -0.418% | -24.2% | 10 |
| ALLK@2018-07-19 | ALLK | -0.386% | -22.3% | 10 |
| WEN@2004-01-02 | WEN | -0.341% | -19.7% | 30 |
| TLRY@2018-07-19 | TLRY | 0.329% | 19.1% | 27 |
| PANW@2012-07-20 | PANW | 0.325% | 18.8% | 39 |
| NTNX@2016-09-30 | NTNX | 0.321% | 18.6% | 60 |
| FGEN@2014-11-14 | FGEN | -0.282% | -16.3% | 19 |
| EXPE@2005-08-09 | EXPE | -0.273% | -15.8% | 29 |
| CNST@2018-07-19 | CNST | 0.258% | 15.0% | 20 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.06275 | -89.9% | -5.6395% | -32.7% | yes |
| 2021-04-07 | FGEN@2014-11-14 | FGEN | 0.07395 | -43.0% | -3.1811% | -18.4% |  |
| 2020-03-16 | BHVN@2017-05-04 | BHVN | 0.12096 | -22.7% | -2.7409% | -15.9% |  |
| 2013-08-06 | FOSL@2004-01-02 | FOSL | -0.09771 | 17.8% | -1.7400% | -10.1% |  |
| 2020-03-16 | TWOU@2014-03-28 | TWOU | 0.08095 | -20.7% | -1.6768% | -9.7% |  |
| 2020-03-16 | RLGY@2012-10-11 | RLGY | 0.05868 | -28.1% | -1.6508% | -9.6% |  |
| 2020-03-13 | TLRY@2018-07-19 | TLRY | -0.04502 | -32.4% | 1.4565% | 8.4% |  |
| 2020-03-24 | TRGP@2010-12-07 | TRGP | 0.11231 | 13.0% | 1.4552% | 8.4% |  |
| 2020-07-15 | NCLH@2013-01-18 | NCLH | -0.07037 | 20.7% | -1.4551% | -8.4% |  |
| 2020-06-17 | CNST@2018-07-19 | CNST | -0.13076 | -11.1% | 1.4452% | 8.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.36 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **92,213**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
