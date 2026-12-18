# r2_fq2_cbop_true__sbc

As the main score minus stock pay (TTM) in the numerator (variant c).

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -113% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0055 |
| IC information ratio, annualised | 1.80 |
| IC t-stat (Newey-West, 10 lags) | 5.21 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0055 / 5.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.19 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.42 | 0.05 |
| residual Sharpe after momentum and reversal | 0.47 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.18 |
| rank IC x 100 | 0.55 | 0.84 |
| IC t-stat | 5.21 | 4.74 |
| P&L t-stat, gross, unsmoothed | 1.19 | 0.13 |
| Sharpe, gross, best-net half-life | 0.42 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | -0.10 |
| best-net half-life | 0 | 0 |
| style R² | 0.39 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.42 | **0.47** | -0.04 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.42 | 0.47 | -0.04 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | -0.40 | 0.07 | 0.06 | -0.23 | -0.10 | 0.02 | -0.12 | 0.16 | 0.19 | 0.08 | 0.54 | 0.11 | -0.17 | 0.39 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.42 | 0.26% | 0.37% | 2.9% |
| 2 | 0.07 | 0.34 | 0.16% | 0.31% | 2.5% |
| 5 | 0.03 | 0.29 | 0.07% | 0.30% | 2.4% |
| 10 | -0.01 | 0.25 | -0.02% | 0.29% | 2.3% |
| 20 | -0.03 | 0.23 | -0.05% | 0.28% | 2.2% |
| 40 | 0.02 | 0.28 | 0.04% | 0.27% | 2.2% |
| 60 | 0.07 | 0.33 | 0.13% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.55 | 0.54 | 0.52 | 0.51 | 0.50 | 0.49 | 0.49 | 0.49 | 0.49 | 0.47 | 0.47 | 0.47 | 0.46 | 0.45 | 0.45 | 0.46 | 0.46 | 0.45 | 0.45 | 0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | -0.34 | -0.70 | -0.34 | -0.70 | -0.34 | -0.70 |
| 2013 | 0.06 | -0.99 | -1.40 | -0.99 | -1.40 | -0.99 | -1.40 |
| 2014 | 0.78 | 0.11 | -0.24 | 0.11 | -0.24 | 0.11 | -0.24 |
| 2015 | 0.59 | 1.32 | 0.95 | 1.32 | 0.95 | 1.32 | 0.95 |
| 2016 | 0.63 | 1.66 | 1.31 | 1.66 | 1.31 | 1.66 | 1.31 |
| 2017 | 0.73 | -0.14 | -0.50 | -0.14 | -0.50 | -0.14 | -0.50 |
| 2018 | 0.67 | 0.83 | 0.51 | 0.83 | 0.51 | 0.83 | 0.51 |
| 2019 | 0.05 | -0.36 | -0.70 | -0.36 | -0.70 | -0.36 | -0.70 |
| 2020 | -0.14 | -1.02 | -1.25 | -1.02 | -1.25 | -1.02 | -1.25 |
| 2021 | 1.74 | 2.51 | 2.30 | 2.51 | 2.30 | 2.51 | 2.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.42

- Top 1% of name-days: -113% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.16% against 0.88%).
- Against the market: long side 0.73% a year (Sharpe 0.46), short side 0.11% (Sharpe 0.05; positive = its names lagged the market); long share 87%. Raw: long 8.61%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.50% | 0.44 | 0.32 |
| mid | 30% | 0.26% | 0.23 | 0.34 |
| high | 13% | 0.11% | 0.12 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.065% | -7.4% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.062% | 7.1% | 2358 |
| MED@2004-01-02 | MED | 0.061% | 7.0% | 2465 |
| GME@2004-01-02 | GME | -0.056% | -6.4% | 2285 |
| AMZN@2004-01-02 | AMZN | -0.055% | -6.3% | 2517 |
| STMP@2004-01-02 |  | 0.054% | 6.2% | 2424 |
| MANH@2004-01-02 | MANH | 0.054% | 6.1% | 2480 |
| UBNT@2011-10-14 | UI | 0.053% | 6.0% | 2300 |
| TSLA@2010-06-29 | TSLA | -0.049% | -5.6% | 2456 |
| CVNA@2017-04-28 | CVNA | -0.049% | -5.6% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00229 | 146.0% | 0.3337% | 3.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00235 | 130.4% | 0.3065% | 3.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00099 | 295.4% | -0.2913% | -3.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00164 | 168.1% | -0.2754% | -3.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00137 | 199.7% | 0.2740% | 3.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00122 | 171.6% | -0.2092% | -2.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00206 | 99.8% | 0.2056% | 2.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00103 | 170.8% | -0.1759% | -2.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00154 | 114.4% | -0.1756% | -2.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00241 | 70.5% | 0.1700% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.45 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **54,630**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
