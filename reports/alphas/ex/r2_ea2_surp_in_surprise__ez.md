# r2_ea2_surp_in_surprise__ez

EA2 control: the firm's usual surprise itself (median of the previous 8 surprises over EA1's scale), from the release; linear decay over 42 sessions. EA1's scaled surprise is about the main score plus this.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.80 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.97 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -36% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 2.26 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.59 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.08 | 0.02 |
| residual Sharpe after momentum and reversal | 0.80 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.69 |
| rank IC x 100 | 0.13 | 0.22 |
| IC t-stat | 2.26 | 2.91 |
| P&L t-stat, gross, unsmoothed | 0.23 | 0.05 |
| Sharpe, gross, best-net half-life | 0.87 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.87 | **0.80** | 0.08 | -0.00 | 0.09 |
| unsmoothed (h0) | 0.08 | -0.03 | 0.10 | -0.01 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | -0.04 | 0.11 | -0.02 | 0.02 | 0.28 | 0.01 | 0.34 | 0.03 | -0.21 | -0.22 | -0.00 | -0.19 | 0.16 | 0.21 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.54 | 0.08 | -2.33% | 2.20% | 17.5% |
| 2 | -0.79 | 0.39 | -1.09% | 1.39% | 11.0% |
| 5 | -0.26 | 0.65 | -0.33% | 0.92% | 7.3% |
| 10 | 0.11 | 0.80 | 0.14% | 0.60% | 4.8% |
| 20 | 0.29 | 0.82 | 0.36% | 0.42% | 3.3% |
| 40 | 0.38 | 0.84 | 0.48% | 0.33% | 2.6% |
| 60 | 0.43 | 0.87 | 0.54% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.15 | 0.17 | 0.18 | 0.18 | 0.17 | 0.18 | 0.18 | 0.18 | 0.19 | 0.21 | 0.19 | 0.17 | 0.18 | 0.22 | 0.21 | 0.21 | 0.21 | 0.24 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 0.19 | -0.36 | 2.09 | 0.36 | 0.19 | -0.36 |
| 2013 | 0.05 | 0.62 | -0.09 | 0.49 | -2.74 | 0.62 | -0.09 |
| 2014 | 0.15 | 1.65 | 1.16 | 1.44 | -0.36 | 1.65 | 1.16 |
| 2015 | 0.41 | 2.72 | 2.28 | 1.65 | 0.14 | 2.72 | 2.28 |
| 2016 | -0.40 | -0.65 | -1.01 | -2.48 | -3.89 | -0.65 | -1.01 |
| 2017 | 0.20 | 1.35 | 0.94 | -0.11 | -1.75 | 1.35 | 0.94 |
| 2018 | 0.39 | 2.22 | 1.82 | 0.21 | -1.68 | 2.22 | 1.82 |
| 2019 | 0.15 | -0.14 | -0.58 | -0.40 | -2.04 | -0.14 | -0.58 |
| 2020 | 0.08 | -0.42 | -0.84 | -0.86 | -2.09 | -0.42 | -0.84 |
| 2021 | 0.20 | 1.74 | 1.38 | 0.07 | -1.26 | 1.74 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.87

- Top 1% of name-days: -36% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.18% against 1.09%).
- Against the market: long side 0.70% a year (Sharpe 0.90), short side 0.39% (Sharpe 0.51; positive = its names lagged the market); long share 64%. Raw: long 7.99%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.53% | 0.65 | 0.33 |
| mid | 41% | 0.45% | 0.53 | 0.33 |
| high | 10% | 0.11% | 0.17 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.074% | -6.8% | 2187 |
| STMP@2004-01-02 |  | 0.047% | 4.3% | 2332 |
| FOSL@2004-01-02 | FOSL | -0.044% | -4.1% | 1969 |
| TSLA@2010-06-29 | TSLA | -0.043% | -3.9% | 2374 |
| AVII@2004-01-02 | SRPT | 0.039% | 3.6% | 2328 |
| NVAX@2004-01-02 | NVAX | -0.039% | -3.6% | 973 |
| NVDA@2004-01-02 | NVDA | 0.038% | 3.5% | 2426 |
| ICPT@2012-10-11 | ICPT | 0.037% | 3.4% | 2014 |
| IMMU@2004-01-02 |  | -0.035% | -3.2% | 926 |
| HZNP@2011-07-28 | HZNP | 0.033% | 3.0% | 1982 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00091 | 281.1% | 0.2556% | 2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00145 | 168.1% | -0.2445% | -2.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00149 | 134.8% | -0.2006% | -1.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00116 | 172.2% | 0.1994% | 1.8% |  |
| 2012-05-08 | FOSL@2004-01-02 | FOSL | 0.00508 | -37.6% | -0.1909% | -1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00088 | 171.6% | -0.1504% | -1.4% |  |
| 2012-05-04 | DGI@2009-05-14 | DGI | 0.00662 | 21.6% | 0.1431% | 1.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00147 | 92.7% | -0.1361% | -1.2% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00171 | 78.6% | 0.1345% | 1.2% |  |
| 2012-05-07 | BSFT@2010-06-16 | BSFT | 0.00702 | -18.9% | -0.1328% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: -184% of the gross P&L (14% of the absolute contributions); top 10 names: -82%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.29% against 0.11%).
- Against the market: long side 0.86% a year (Sharpe 0.61), short side -0.76% (Sharpe -0.56; positive = its names lagged the market); long share 792%. Raw: long 8.16%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 138% | 0.16% | 0.17 | 0.32 |
| mid | 21% | 0.02% | 0.03 | 0.32 |
| high | -59% | -0.07% | -0.08 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.234% | -205.2% | 1459 |
| THO@2004-01-02 | THO | -0.072% | -63.2% | 1611 |
| ICPT@2012-10-11 | ICPT | 0.058% | 50.9% | 1347 |
| CSIQ@2006-11-09 | CSIQ | 0.055% | 48.0% | 1433 |
| SFIX@2017-11-17 | SFIX | 0.052% | 45.8% | 540 |
| AVII@2004-01-02 | SRPT | 0.049% | 43.1% | 1555 |
| IMMU@2004-01-02 | IMMU | -0.046% | -39.9% | 618 |
| ZGNX@2010-11-23 | ZGNX | 0.045% | 39.1% | 1049 |
| FOSL@2004-01-02 | FOSL | -0.043% | -37.9% | 1304 |
| CVM@2004-01-02 | CVM | 0.043% | 37.4% | 357 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00499 | 134.8% | -0.6726% | -59.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00632 | 92.7% | -0.5859% | -51.5% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00886 | 57.4% | -0.5086% | -44.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00132 | 281.1% | 0.3714% | 32.6% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00697 | 51.1% | -0.3558% | -31.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00206 | 172.2% | 0.3556% | 31.2% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00460 | 72.5% | 0.3335% | 29.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00164 | 168.1% | -0.2761% | -24.3% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00547 | 48.1% | 0.2631% | 23.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00293 | 89.7% | 0.2631% | 23.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.10 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **21,506**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
