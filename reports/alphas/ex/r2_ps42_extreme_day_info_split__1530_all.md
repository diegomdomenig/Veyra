# r2_ps42_extreme_day_info_split__1530_all

Control for __1530: every |z| > 3 day followed (info = 1) at the same timing.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.18 / 1.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.67 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 17% / 16% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.15 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.68 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / -0.15% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.50.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.94 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.94 |
| residual Sharpe after momentum and reversal | 1.18 | 1.45 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.91 |
| rank IC x 100 | 0.01 | 0.02 |
| IC t-stat | 0.15 | 0.25 |
| P&L t-stat, gross, unsmoothed | 2.10 | 2.86 |
| Sharpe, gross, best-net half-life | -0.08 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.17 |
| best-net half-life | 60 | 2 |
| style R² | 0.53 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **1.18** | 0.01 | -0.88 | 0.19 |
| unsmoothed (h0) | 0.72 | 1.18 | 0.01 | -0.88 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.33 | -0.30 | 0.04 | 0.10 | -0.04 | -0.21 | 0.42 | 0.46 | 0.07 | 0.22 | -0.19 | -0.28 | -0.25 | -0.23 | 0.03 | 0.53 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.72 | -5.09% | 10.18% | 80.8% |
| 2 | -0.45 | 0.53 | -2.25% | 4.68% | 37.1% |
| 5 | -0.57 | 0.18 | -2.15% | 2.60% | 20.7% |
| 10 | -0.66 | -0.07 | -2.04% | 1.56% | 12.4% |
| 20 | -0.64 | -0.20 | -1.76% | 0.97% | 7.7% |
| 40 | -0.48 | -0.13 | -1.27% | 0.68% | 5.4% |
| 60 | -0.40 | -0.08 | -1.04% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.00 | -0.04 | -0.01 | -0.03 | -0.02 | -0.02 | 0.01 | -0.09 | 0.05 | 0.04 | 0.02 | 0.02 | 0.07 | 0.07 | 0.03 | -0.09 | -0.11 | -0.13 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 0.61 | -1.28 | 0.61 | -1.28 | -0.48 | -0.96 |
| 2013 | 0.24 | 3.40 | 1.12 | 3.40 | 1.12 | 1.37 | 0.81 |
| 2014 | 0.02 | 1.78 | 0.07 | 1.78 | 0.07 | 1.09 | 0.68 |
| 2015 | 0.08 | 1.06 | -0.60 | 1.06 | -0.60 | 0.65 | 0.28 |
| 2016 | 0.19 | 0.10 | -1.41 | 0.10 | -1.41 | -1.30 | -1.76 |
| 2017 | 0.03 | 0.69 | -0.77 | 0.69 | -0.77 | 0.82 | 0.41 |
| 2018 | -0.37 | -2.43 | -4.30 | -2.43 | -4.30 | 0.49 | 0.07 |
| 2019 | -0.11 | 1.14 | -0.53 | 1.14 | -0.53 | -0.31 | -0.71 |
| 2020 | -0.10 | 0.19 | -0.62 | 0.19 | -0.62 | -1.14 | -1.30 |
| 2021 | 0.21 | 1.49 | 0.46 | 1.49 | 0.46 | 0.09 | -0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: 73% of the gross P&L (17% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 4.63% against 5.34%).
- Against the market: long side -0.92% a year (Sharpe -0.16), short side 6.27% (Sharpe 1.23; positive = its names lagged the market); long share -17%. Raw: long 6.45%, short -1.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.98% | 0.23 | 0.34 |
| mid | 18% | 0.95% | 0.22 | 0.33 |
| high | 64% | 3.41% | 0.96 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.586% | 11.0% | 59 |
| GME@2004-01-02 | GME | 0.523% | 9.8% | 148 |
| WVE@2015-11-11 | WVE | 0.362% | 6.8% | 74 |
| AUPH@2014-09-02 | AUPH | -0.219% | -4.1% | 63 |
| IMMU@2004-01-02 | IMMU | -0.216% | -4.0% | 80 |
| AERI@2013-10-25 | AERI | 0.200% | 3.8% | 137 |
| RAD@2004-01-02 | RAD | 0.194% | 3.6% | 114 |
| ANAC@2010-11-24 | ANAC | -0.191% | -3.6% | 36 |
| DLTH@2015-11-20 | DLTH | -0.188% | -3.5% | 62 |
| MVIS@2004-01-02 | MVIS | -0.187% | -3.5% | 14 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.02986 | 134.8% | 4.0259% | 7.6% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.06566 | -38.4% | -2.5208% | -4.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.02417 | 99.8% | -2.4115% | -4.5% |  |
| 2017-12-28 | WATT@2014-03-28 | WATT | 0.06347 | 33.2% | 2.1077% | 4.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.02236 | 85.3% | 1.9074% | 3.6% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.03183 | 57.0% | 1.8140% | 3.4% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.02206 | 74.1% | -1.6357% | -3.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.01812 | 85.8% | 1.5554% | 2.9% |  |
| 2021-05-20 | LBIO@2015-02-26 | IOVA | -0.10473 | 14.8% | -1.5520% | -2.9% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.01926 | 73.9% | 1.4221% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.01 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **36,486**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
