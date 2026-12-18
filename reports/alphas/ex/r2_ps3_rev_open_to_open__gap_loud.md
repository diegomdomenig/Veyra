# r2_ps3_rev_open_to_open__gap_loud

Minus z_on(t) where 09:30-15:30 dollar volume of t is at or above the median of its own norm (mirror of __gap_quiet).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -53% / 13% / -7% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 4.12 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 3.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.54 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -1.25 |
| annual return, net of 5 bps | -1.43% |
| daily turnover | 10.3% |
| cost-model cost a year | 3.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / 0.17% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.20 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.41 | 0.19 |
| residual Sharpe after momentum and reversal | 0.37 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.25 |
| rank IC x 100 | 0.32 | 0.34 |
| IC t-stat | 4.12 | 3.30 |
| P&L t-stat, gross, unsmoothed | 1.17 | 0.67 |
| Sharpe, gross, best-net half-life | 0.05 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 | -0.47 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.37** | -0.03 | 0.05 | 0.01 |
| unsmoothed (h0) | 0.41 | 0.37 | -0.03 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.15 | -0.20 | 0.01 | 0.01 | -0.06 | -0.73 | -0.08 | -0.34 | -0.17 | 0.33 | 0.34 | 0.28 | 0.28 | -0.28 | 0.62 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.54 | 0.41 | -18.42% | 19.17% | 152.2% |
| 2 | -4.14 | 0.25 | -8.56% | 8.83% | 70.1% |
| 5 | -2.68 | 0.12 | -5.37% | 5.37% | 42.6% |
| 10 | -1.75 | 0.14 | -3.57% | 3.61% | 28.6% |
| 20 | -1.09 | 0.12 | -2.40% | 2.41% | 19.1% |
| 40 | -0.70 | 0.07 | -1.70% | 1.61% | 12.8% |
| 60 | -0.57 | 0.05 | -1.43% | 1.29% | 10.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.05 | 0.03 | 0.03 | -0.12 | -0.08 | -0.16 | -0.06 | -0.00 | 0.04 | -0.05 | -0.09 | 0.12 | 0.11 | -0.12 | -0.09 | -0.09 | 0.02 | 0.09 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | -1.78 | -14.40 | -1.78 | -14.40 | 0.82 | -0.23 |
| 2013 | 0.20 | -1.43 | -14.51 | -1.43 | -14.51 | -0.30 | -1.34 |
| 2014 | 0.68 | 0.23 | -10.99 | 0.23 | -10.99 | 0.39 | -0.42 |
| 2015 | 0.45 | -0.02 | -8.69 | -0.02 | -8.69 | -1.11 | -1.59 |
| 2016 | 0.47 | 1.66 | -6.42 | 1.66 | -6.42 | 2.14 | 1.42 |
| 2017 | 0.39 | 0.81 | -9.63 | 0.81 | -9.63 | -0.47 | -1.25 |
| 2018 | 0.43 | 1.16 | -9.11 | 1.16 | -9.11 | 1.98 | 1.06 |
| 2019 | 0.03 | 0.51 | -9.02 | 0.51 | -9.02 | 0.73 | -0.09 |
| 2020 | 0.50 | 0.83 | -3.55 | 0.83 | -3.55 | -0.50 | -0.86 |
| 2021 | 0.17 | 0.61 | -5.51 | 0.61 | -5.51 | -1.07 | -1.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: -53% of the gross P&L (13% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.11% against 1.00%).
- Against the market: long side 0.28% a year (Sharpe 0.17), short side 0.72% (Sharpe 0.39; positive = its names lagged the market); long share 28%. Raw: long 8.17%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.13% | -0.11 | 0.32 |
| mid | 84% | 0.84% | 0.64 | 0.34 |
| high | 29% | 0.29% | 0.21 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.059% | 5.9% | 242 |
| GME@2004-01-02 | GME | 0.057% | 5.7% | 1009 |
| LCC@2005-09-27 | AAL | -0.051% | -5.1% | 1288 |
| AMC@2013-12-18 | AMC | -0.047% | -4.7% | 703 |
| JBLU@2004-01-02 | JBLU | -0.047% | -4.7% | 1217 |
| NVAX@2004-01-02 | NVAX | 0.046% | 4.6% | 490 |
| ITCI@2014-01-31 | ITCI | -0.045% | -4.5% | 707 |
| SKYW@2004-01-02 | SKYW | 0.041% | 4.2% | 1299 |
| Z@2011-07-20 | Z | -0.041% | -4.1% | 1205 |
| TSLA@2010-06-29 | TSLA | -0.040% | -4.0% | 1349 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00208 | 193.5% | -0.4022% | -4.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00420 | 95.2% | -0.4003% | -4.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00276 | 134.8% | -0.3726% | -3.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00197 | 170.8% | -0.3372% | -3.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00248 | 99.8% | 0.2474% | 2.5% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00413 | 57.0% | 0.2353% | 2.4% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00398 | 55.7% | -0.2214% | -2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00125 | 168.1% | 0.2103% | 2.1% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00299 | 69.1% | -0.2063% | -2.1% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00282 | 72.4% | -0.2041% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.30 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **6,708**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
