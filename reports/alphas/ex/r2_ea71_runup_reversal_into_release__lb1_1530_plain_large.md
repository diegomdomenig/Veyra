# r2_ea71_runup_reversal_into_release__lb1_1530_plain_large

EA71: minus the industry-relative move from the close of t-1 to 15:30 of t over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); W(2), all reporters, no JR weight, more liquid half (63-session dollar volume rank through t-1); ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.57 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -12% / 25% / 47% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 2.04 |
| IC t-stat (Newey-West, 10 lags) | 4.64 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0218 / 5.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.90 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.88 |
| Sharpe, net of the cost model ($100M) | -1.77 |
| annual return, net of 5 bps | -1.40% |
| daily turnover | 22.4% |
| cost-model cost a year | 7.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 1.27% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.60 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | 0.58 | 0.22 |
| residual Sharpe after momentum and reversal | 0.57 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.61 |
| rank IC x 100 | 0.32 | 0.32 |
| IC t-stat | 4.64 | 4.12 |
| P&L t-stat, gross, unsmoothed | 1.90 | 0.69 |
| Sharpe, gross, best-net half-life | 0.45 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.09 |
| best-net half-life | 5 | 5 |
| style R² | 0.09 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.57** | 0.04 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.58 | 0.57 | 0.04 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.14 | 0.03 | -0.04 | 0.03 | 0.08 | -0.04 | -0.28 | 0.04 | -0.10 | 0.03 | 0.07 | 0.02 | 0.06 | 0.00 | 0.09 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.58 | -4.03% | 8.82% | 70.0% |
| 2 | -0.66 | 0.14 | -3.62% | 4.25% | 33.7% |
| 5 | -0.39 | 0.45 | -1.40% | 2.82% | 22.4% |
| 10 | -0.42 | 0.40 | -1.15% | 2.02% | 16.0% |
| 20 | -0.50 | 0.06 | -1.03% | 0.92% | 7.3% |
| 40 | -0.65 | -0.19 | -1.29% | 0.69% | 5.5% |
| 60 | -0.75 | -0.33 | -1.48% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.12 | -0.01 | 0.08 | -0.03 | -0.09 | -0.02 | -0.01 | -0.08 | 0.03 | 0.15 | 0.07 | 0.06 | 0.01 | -0.00 | -0.06 | 0.07 | -0.12 | 0.04 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.27 | 0.52 | -0.49 | 0.52 | -0.49 | -0.79 | -1.64 |
| 2014 | 0.88 | 2.44 | 0.65 | 2.44 | 0.65 | 0.47 | -0.65 |
| 2015 | 0.46 | 1.06 | -0.49 | 1.06 | -0.49 | 0.28 | -0.72 |
| 2016 | 0.42 | 0.85 | -0.20 | 0.85 | -0.20 | 2.15 | 1.26 |
| 2017 | 0.31 | 0.01 | -1.10 | 0.01 | -1.10 | 1.84 | 0.44 |
| 2018 | 0.09 | 0.95 | -0.27 | 0.95 | -0.27 | -0.46 | -1.43 |
| 2019 | 0.11 | -0.41 | -1.39 | -0.41 | -1.39 | 0.45 | -0.55 |
| 2020 | 0.00 | 0.37 | -0.46 | 0.37 | -0.46 | 1.27 | 0.64 |
| 2021 | 0.43 | 1.00 | -0.39 | 1.00 | -0.39 | -0.84 | -1.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: -12% of the gross P&L (25% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 5.18% against 4.90%).
- Against the market: long side -0.17% a year (Sharpe -0.02), short side 5.06% (Sharpe 0.72; positive = its names lagged the market); long share -3%. Raw: long 3.88%, short 1.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 11% | 0.52% | 0.09 | 0.14 |
| high | 89% | 4.38% | 0.62 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZS@2018-03-16 | ZS | 0.804% | 16.4% | 19 |
| MDLA@2019-07-19 | MDLA | 0.665% | 13.6% | 8 |
| SFIX@2017-11-17 | SFIX | -0.604% | -12.3% | 8 |
| BURL@2013-10-02 | BURL | 0.509% | 10.4% | 58 |
| GWRE@2012-01-25 | GWRE | 0.484% | 9.9% | 46 |
| NVAX@2004-01-02 | NVAX | -0.483% | -9.9% | 58 |
| SIG@2004-11-16 | SIG | 0.466% | 9.5% | 60 |
| ESTC@2018-10-05 | ESTC | 0.442% | 9.0% | 26 |
| NTNX@2016-09-30 | NTNX | 0.440% | 9.0% | 46 |
| GES@2004-01-02 | GES | -0.415% | -8.5% | 19 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.08473 | 62.5% | -5.2984% | -10.8% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | -0.11408 | 39.2% | -4.4766% | -9.1% |  |
| 2016-08-16 | HAIN@2004-01-02 | HAIN | 0.15962 | -26.3% | -4.1996% | -8.6% |  |
| 2020-05-29 | ZS@2018-03-16 | ZS | 0.13420 | 29.4% | 3.9462% | 8.1% |  |
| 2020-09-03 | PD@2019-04-11 | PD | 0.15236 | -25.8% | -3.9276% | -8.0% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.05457 | -64.0% | 3.4931% | 7.1% |  |
| 2019-06-05 | GME@2004-01-02 | GME | -0.09797 | -35.5% | 3.4829% | 7.1% |  |
| 2018-12-06 | HQY@2014-07-31 | HQY | 0.30066 | -11.4% | -3.4417% | -7.0% |  |
| 2019-08-29 | GES@2004-01-02 | GES | -0.14957 | 20.5% | -3.0631% | -6.3% |  |
| 2019-05-31 | ZUO@2018-04-12 | ZUO | 0.09593 | -29.7% | -2.8491% | -5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.24 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **70,100**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
