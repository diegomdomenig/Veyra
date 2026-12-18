# r2_in25_sell_abnormal_breadth__past_w21_exc

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending every 21 from 21 to 756 sessions before that the issuer's Form 4 history covers (at least two); the excess side only: -max(NS - b, 0) / sqrt(b + 1); W = 21 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.19 / 1.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.83 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -87% / 17% / -21% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 2.08 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | 0.0017 / 0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.44 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.54 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / -0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.74 |
| residual Sharpe after momentum and reversal | 1.19 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.71 |
| rank IC x 100 | 0.24 | 0.05 |
| IC t-stat | 2.08 | 0.50 |
| P&L t-stat, gross, unsmoothed | 2.44 | 2.20 |
| Sharpe, gross, best-net half-life | 0.12 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.15 |
| best-net half-life | 20 | 20 |
| style R² | 0.51 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **1.19** | -0.16 | 0.02 | 0.28 |
| unsmoothed (h0) | 0.84 | 1.19 | -0.16 | 0.02 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.10 | -0.12 | -0.04 | 0.03 | 0.06 | -0.66 | -0.03 | -0.36 | -0.14 | 0.31 | 0.32 | 0.21 | 0.26 | -0.23 | 0.51 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.84 | -0.74% | 1.63% | 12.9% |
| 2 | -0.51 | 0.53 | -0.69% | 1.15% | 9.2% |
| 5 | -0.46 | 0.40 | -0.63% | 0.92% | 7.3% |
| 10 | -0.45 | 0.26 | -0.61% | 0.72% | 5.7% |
| 20 | -0.43 | 0.12 | -0.63% | 0.55% | 4.4% |
| 40 | -0.45 | -0.02 | -0.72% | 0.43% | 3.4% |
| 60 | -0.47 | -0.09 | -0.78% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.16 | 0.12 | 0.11 | 0.14 | 0.08 | 0.03 | 0.06 | 0.10 | 0.04 | 0.03 | 0.04 | 0.03 | 0.05 | 0.05 | 0.03 | 0.03 | 0.04 | 0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.86 | 1.92 | 0.33 | 1.92 | 0.33 | 1.44 | 0.78 |
| 2013 | 0.27 | -0.77 | -3.07 | -0.77 | -3.07 | 0.43 | -0.44 |
| 2014 | 0.42 | -0.05 | -2.00 | -0.05 | -2.00 | -0.56 | -1.38 |
| 2015 | 0.48 | 0.13 | -1.22 | 0.13 | -1.22 | -0.93 | -1.48 |
| 2016 | -0.10 | 2.22 | 0.54 | 2.22 | 0.54 | 1.73 | 1.11 |
| 2017 | -0.14 | 0.35 | -1.39 | 0.35 | -1.39 | -0.24 | -0.92 |
| 2018 | -0.11 | -0.22 | -1.88 | -0.22 | -1.88 | -0.23 | -0.84 |
| 2019 | 0.66 | 3.04 | 1.65 | 3.04 | 1.65 | 1.45 | 0.91 |
| 2020 | 0.30 | 1.13 | 0.30 | 1.13 | 0.30 | -0.82 | -1.16 |
| 2021 | -0.22 | 0.19 | -1.03 | 0.19 | -1.03 | -0.09 | -0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: -87% of the gross P&L (17% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.09% against 1.14%).
- Against the market: long side 0.46% a year (Sharpe 0.47), short side 0.70% (Sharpe 0.41; positive = its names lagged the market); long share 40%. Raw: long 8.32%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 0.76% | 1.00 | 0.30 |
| mid | 10% | 0.11% | 0.12 | 0.32 |
| high | 24% | 0.27% | 0.34 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.076% | -6.7% | 2285 |
| SNAP@2017-03-02 | SNAP | -0.062% | -5.4% | 694 |
| SMP@2004-01-02 | SMP | -0.052% | -4.5% | 2412 |
| EWBC@2004-01-02 | EWBC | -0.050% | -4.4% | 2517 |
| RUN@2015-08-05 | RUN | -0.049% | -4.3% | 1090 |
| NFX@2004-01-02 |  | 0.048% | 4.2% | 1801 |
| AMBA@2012-10-10 | AMBA | 0.046% | 4.0% | 1797 |
| TRXC@2014-04-15 | TRXC | 0.045% | 3.9% | 65 |
| ADXS@2013-10-17 | ADXS | -0.044% | -3.9% | 653 |
| RETA@2016-05-26 | RETA | -0.042% | -3.7% | 838 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00369 | 134.8% | -0.4972% | -4.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00187 | 199.7% | -0.3732% | -3.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00356 | 92.7% | -0.3300% | -2.9% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00407 | -75.5% | 0.3074% | 2.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00309 | -87.3% | 0.2695% | 2.4% | yes |
| 2020-04-22 | SNAP@2017-03-02 | SNAP | -0.00719 | 36.7% | -0.2641% | -2.3% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | -0.00677 | 37.7% | -0.2551% | -2.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00376 | 67.9% | -0.2549% | -2.2% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00402 | -60.0% | 0.2411% | 2.1% |  |
| 2020-02-04 | PBYI@2012-10-19 | PBYI | -0.00700 | 31.6% | -0.2211% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.11 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **54,658**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
