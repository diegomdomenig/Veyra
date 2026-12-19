# r2_an52_pt_batch_relative__u_mkt

As u, market + style neutralisation.

Family AN, catalogue idea AN52; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.79 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.00 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 17% / 11% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.98 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 3.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.71 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.49 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 2.04% |
| daily turnover | 11.8% |
| cost-model cost a year | 5.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.98% / 1.80% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.89.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.96 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.91 | 0.96 |
| residual Sharpe after momentum and reversal | 0.79 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 1.03 |
| rank IC x 100 | 0.13 | 0.14 |
| IC t-stat | 2.98 | 3.06 |
| P&L t-stat, gross, unsmoothed | 2.71 | 2.87 |
| Sharpe, gross, best-net half-life | 0.91 | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.61 |
| best-net half-life | 0 | 0 |
| style R² | 0.04 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.79** | 0.06 | 0.10 | 0.02 |
| unsmoothed (h0) | 0.91 | 0.79 | 0.06 | 0.10 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | 0.04 | -0.06 | 0.04 | 0.05 | 0.06 | -0.16 | 0.06 | -0.04 | -0.08 | -0.03 | -0.04 | -0.05 | 0.07 | 0.04 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.49 | 0.91 | 2.04% | 1.48% | 11.8% |
| 2 | 0.38 | 0.72 | 1.49% | 1.12% | 8.9% |
| 5 | 0.28 | 0.60 | 1.01% | 0.92% | 7.3% |
| 10 | 0.21 | 0.52 | 0.68% | 0.74% | 5.9% |
| 20 | 0.22 | 0.52 | 0.61% | 0.56% | 4.4% |
| 40 | 0.21 | 0.50 | 0.49% | 0.43% | 3.4% |
| 60 | 0.19 | 0.47 | 0.41% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.12 | 0.12 | 0.11 | 0.12 | 0.12 | 0.11 | 0.09 | 0.10 | 0.11 | 0.13 | 0.10 | 0.08 | 0.11 | 0.11 | 0.10 | 0.10 | 0.09 | 0.09 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 0.50 | 0.07 | 0.50 | 0.07 | 0.50 | 0.07 |
| 2013 | 0.00 | 0.47 | -0.21 | 0.47 | -0.21 | 0.47 | -0.21 |
| 2014 | 0.11 | 0.85 | 0.33 | 0.85 | 0.33 | 0.85 | 0.33 |
| 2015 | 0.15 | 1.98 | 1.60 | 1.98 | 1.60 | 1.98 | 1.60 |
| 2016 | 0.11 | 0.21 | -0.14 | 0.21 | -0.14 | 0.21 | -0.14 |
| 2017 | 0.15 | 0.94 | 0.70 | 0.94 | 0.70 | 0.94 | 0.70 |
| 2018 | -0.36 | -0.29 | -0.96 | -0.29 | -0.96 | -0.29 | -0.96 |
| 2019 | 0.24 | 1.75 | 1.13 | 1.75 | 1.13 | 1.75 | 1.13 |
| 2020 | 0.55 | 1.58 | 1.14 | 1.58 | 1.14 | 1.58 | 1.14 |
| 2021 | 0.13 | 1.54 | 0.91 | 1.54 | 0.91 | 1.54 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: 55% of the gross P&L (17% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 3.53% against 3.77%).
- Against the market: long side 1.98% a year (Sharpe 0.47), short side 1.80% (Sharpe 0.46; positive = its names lagged the market); long share 52%. Raw: long 9.86%, short -6.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 1.41% | 0.58 | 0.09 |
| mid | 42% | 1.57% | 0.67 | 0.26 |
| high | 21% | 0.79% | 0.28 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.729% | 19.3% | 361 |
| WLL@2004-01-02 | WLL | -0.451% | -11.9% | 1100 |
| VRX@2004-01-02 | BHC | 0.360% | 9.5% | 599 |
| LPI@2011-12-15 | LPI | 0.241% | 6.4% | 472 |
| KMRT@2004-01-02 | SHLD | -0.236% | -6.2% | 42 |
| BLUE@2013-06-19 | BLUE | -0.225% | -5.9% | 591 |
| AMLN@2004-01-02 | AMLN | -0.217% | -5.8% | 81 |
| HPQ@2004-01-02 | HPQ | 0.206% | 5.5% | 715 |
| VVUS@2004-01-02 | VVUS | -0.202% | -5.3% | 190 |
| RIG@2004-01-02 | RIG | 0.194% | 5.1% | 784 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.05121 | 119.6% | 6.1254% | 16.2% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02489 | 77.5% | -1.9297% | -5.1% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | -0.03774 | -48.7% | 1.8380% | 4.9% |  |
| 2015-12-07 | BLUE@2013-06-19 | BLUE | 0.03621 | -37.5% | -1.3596% | -3.6% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.02030 | 54.5% | -1.1052% | -2.9% |  |
| 2015-10-23 | HZNP@2011-07-28 | HZNP | 0.03469 | 30.0% | 1.0418% | 2.8% |  |
| 2017-05-02 | THC@2004-01-02 | THC | 0.04386 | 21.6% | 0.9458% | 2.5% |  |
| 2015-11-06 | HZNP@2011-07-28 | HZNP | 0.04165 | 21.7% | 0.9026% | 2.4% |  |
| 2012-02-08 | ONE@2010-06-17 | ONE | 0.05575 | -15.5% | -0.8631% | -2.3% |  |
| 2016-08-08 | SN@2011-12-14 | SN | 0.04851 | 17.1% | 0.8293% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.18 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **93,235**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
