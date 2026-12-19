# r2_sh77_short_constraint_index__c5_young

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; component 5 alone: -xz(young-stock flag, < 252 sessions since the first bar) (doubt test; rank: two groups).

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.12** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.22 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.12 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -279% / 52% / 37% |
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -0.63 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0025 / -0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.39 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 7.7% |
| cost-model cost a year | 6.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.47% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 36% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.16 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.13 | -0.16 |
| residual Sharpe after momentum and reversal | 0.22 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.17 |
| rank IC x 100 | -0.25 | -0.19 |
| IC t-stat | -0.63 | -0.72 |
| P&L t-stat, gross, unsmoothed | -0.39 | -0.51 |
| Sharpe, gross, best-net half-life | 0.12 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.07 |
| best-net half-life | 10 | 10 |
| style R² | 0.05 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.12 | **0.22** | -0.28 | -0.13 | 0.03 |
| unsmoothed (h0) | -0.13 | -0.09 | -0.11 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.06 | -0.09 | 0.03 | -0.01 | -0.09 | -0.16 | 0.05 | -0.09 | 0.01 | 0.02 | 0.06 | 0.07 | 0.05 | -0.08 | 0.05 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | -0.13 | -2.58% | 1.59% | 12.6% |
| 2 | -0.35 | -0.15 | -2.66% | 1.40% | 11.1% |
| 5 | -0.21 | -0.04 | -1.70% | 1.22% | 9.7% |
| 10 | -0.03 | 0.12 | -0.24% | 0.96% | 7.7% |
| 20 | -0.18 | -0.03 | -1.26% | 0.83% | 6.6% |
| 40 | -0.29 | -0.13 | -1.79% | 0.76% | 6.0% |
| 60 | -0.31 | -0.14 | -1.80% | 0.74% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.17 | 0.01 | 0.04 | -0.00 | 0.13 | 0.27 | 0.64 | 0.62 | 0.40 | 0.43 | 0.69 | 0.65 | 0.71 | 0.05 | 0.38 | 0.28 | 0.37 | 0.26 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.42 | 1.07 | 0.86 | -0.37 | -0.75 | 1.07 | 0.86 |
| 2013 | -0.96 | -0.71 | -0.86 | 1.13 | 0.82 | -0.71 | -0.86 |
| 2014 | -1.34 | 1.39 | 1.18 | 0.40 | 0.02 | 1.39 | 1.18 |
| 2015 | 0.01 | -0.43 | -0.60 | 1.03 | 0.79 | -0.43 | -0.60 |
| 2016 | 0.56 | 0.35 | 0.18 | -0.78 | -1.05 | 0.35 | 0.18 |
| 2017 | 1.50 | -0.47 | -0.66 | 0.30 | -0.15 | -0.47 | -0.66 |
| 2018 | -0.87 | 0.22 | 0.10 | -0.23 | -0.45 | 0.22 | 0.10 |
| 2019 | -1.06 | -0.32 | -0.47 | 0.18 | -0.06 | -0.32 | -0.47 |
| 2020 | 2.16 | -0.05 | -0.16 | -0.91 | -1.08 | -0.05 | -0.16 |
| 2021 | -1.44 | 0.38 | 0.28 | -0.94 | -1.08 | 0.38 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.12

- Top 1% of name-days: -279% of the gross P&L (52% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.95% against 0.95%).
- Against the market: long side 0.47% a year (Sharpe 0.15), short side 0.47% (Sharpe 0.05; positive = its names lagged the market); long share 50%. Raw: long 7.09%, short -6.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.15% | 0.03 | 0.25 |
| mid | 69% | 0.66% | 0.12 | 0.35 |
| high | 15% | 0.14% | 0.03 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MAXR@2017-10-10 | MAXR | 0.858% | 90.5% | 659 |
| FOXA@2019-03-19 | FOXA | 0.618% | 65.3% | 384 |
| NHTC@2015-02-17 | NHTC | -0.579% | -61.1% | 505 |
| AVXS@2016-02-11 |  | -0.544% | -57.4% | 307 |
| TERP@2014-07-18 | TERP | 0.466% | 49.2% | 1102 |
| SLCA@2012-02-01 | SLCA | -0.460% | -48.5% | 1539 |
| IPOC@2020-06-12 | CLOV | -0.456% | -48.1% | 128 |
| SDGR@2020-02-06 | SDGR | 0.444% | 46.9% | 214 |
| BEAM@2020-02-06 | BEAM | 0.441% | 46.6% | 214 |
| BILL@2019-12-12 | BILL | -0.434% | -45.8% | 242 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.08104 | 85.8% | -6.9548% | -73.5% |  |
| 2018-10-31 | MAXR@2017-10-10 | MAXR | -0.12078 | -44.9% | 5.4254% | 57.3% |  |
| 2013-02-26 | SLCA@2012-02-01 | SLCA | -0.24485 | 17.8% | -4.3633% | -46.1% |  |
| 2021-03-04 | SDGR@2020-02-06 | SDGR | -0.16117 | -26.8% | 4.3162% | 45.6% |  |
| 2018-03-20 | MULE@2017-03-17 | MULE | -0.11607 | 27.2% | -3.1522% | -33.3% |  |
| 2020-03-18 | FOXA@2019-03-19 | FOXA | -0.27055 | -11.1% | 3.0133% | 31.8% |  |
| 2021-01-06 | BILL@2019-12-12 | BILL | -0.39444 | -7.6% | 3.0009% | 31.7% |  |
| 2020-03-24 | FOXA@2019-03-19 | FOXA | -0.26130 | 10.3% | -2.7036% | -28.6% |  |
| 2020-03-27 | FOXA@2019-03-19 | FOXA | -0.27349 | -9.9% | 2.6943% | 28.5% |  |
| 2013-02-27 | SLCA@2012-02-01 | SLCA | -0.24730 | 10.9% | -2.6880% | -28.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.13

- Top 1% of name-days: 197% of the gross P&L (54% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.35% against -0.90%).
- Against the market: long side 0.54% a year (Sharpe 0.24), short side -1.44% (Sharpe -0.19; positive = its names lagged the market); long share -61%. Raw: long 1.88%, short -2.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -62% | 0.56% | 0.21 | 0.10 |
| mid | 116% | -1.04% | -0.20 | 0.14 |
| high | 46% | -0.42% | -0.09 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FOXA@2019-03-19 | FOXA | 1.034% | -114.6% | 154 |
| IPOC@2020-06-12 | CLOV | -0.969% | 107.3% | 67 |
| NHTC@2015-02-17 | NHTC | -0.784% | 86.9% | 193 |
| KNw@2014-02-14 | KN | 0.675% | -74.7% | 590 |
| BILL@2019-12-12 | BILL | -0.615% | 68.2% | 94 |
| ETRN@2018-11-13 | ETRN | 0.509% | -56.4% | 173 |
| VIR@2019-10-11 | VIR | -0.508% | 56.2% | 101 |
| CARG@2017-10-12 | CARG | 0.347% | -38.5% | 284 |
| RKUS@2012-11-16 | RKUS | 0.340% | -37.6% | 271 |
| ZS@2018-03-16 | ZS | -0.332% | 36.8% | 244 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.11583 | 85.8% | -9.9404% | 110.2% |  |
| 2015-02-13 | KNw@2014-02-14 | KN | -0.31069 | -14.1% | 4.3789% | -48.6% |  |
| 2020-10-05 | VIR@2019-10-11 | VIR | -0.21161 | 17.3% | -3.6696% | 40.7% |  |
| 2018-11-07 | SEND@2017-11-15 | SEND | -0.10241 | 35.5% | -3.6398% | 40.4% |  |
| 2020-03-18 | FOXA@2019-03-19 | FOXA | -0.31749 | -11.1% | 3.5361% | -39.2% |  |
| 2021-06-07 | IPOC@2020-06-12 | CLOV | -0.09421 | 32.4% | -3.0565% | 33.9% |  |
| 2020-05-07 | UBER@2019-05-10 | UBER | -0.26201 | 11.2% | -2.9290% | 32.5% |  |
| 2019-12-06 | MRNA@2018-12-07 | MRNA | -0.34811 | -8.2% | 2.8672% | -31.8% |  |
| 2020-03-16 | FOXA@2019-03-19 | FOXA | -0.34491 | -8.2% | 2.8226% | -31.3% |  |
| 2016-02-16 | NHTC@2015-02-17 | NHTC | -0.21845 | 12.6% | -2.7607% | 30.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.12 | -0.40 |

## Trials

Trials in this window, every evaluation counted: **75,882**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
