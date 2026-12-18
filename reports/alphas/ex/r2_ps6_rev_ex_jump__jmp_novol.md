# r2_ps6_rev_ex_jump__jmp_novol

Jump term alone without the volume condition (|z| > 3 on any volume), neutral elsewhere.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.20 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 130% / 18% / 40% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.26 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.09 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.08% / -0.11% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.28 |
| residual Sharpe after momentum and reversal | 0.70 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.22 |
| rank IC x 100 | -0.02 | -0.03 |
| IC t-stat | -0.26 | -0.29 |
| P&L t-stat, gross, unsmoothed | 0.72 | 0.80 |
| Sharpe, gross, best-net half-life | -0.02 | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.50 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.70** | 0.07 | -0.83 | 0.23 |
| unsmoothed (h0) | 0.26 | 0.70 | 0.07 | -0.83 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.32 | -0.31 | 0.05 | 0.10 | -0.03 | -0.21 | 0.46 | 0.36 | 0.08 | 0.24 | -0.21 | -0.29 | -0.25 | -0.24 | 0.05 | 0.50 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.09 | 0.26 | -7.10% | 8.56% | 68.0% |
| 2 | -0.96 | 0.08 | -4.29% | 4.38% | 34.8% |
| 5 | -0.89 | -0.07 | -3.02% | 2.52% | 20.0% |
| 10 | -0.87 | -0.23 | -2.41% | 1.54% | 12.2% |
| 20 | -0.75 | -0.26 | -1.85% | 0.96% | 7.6% |
| 40 | -0.49 | -0.11 | -1.16% | 0.66% | 5.2% |
| 60 | -0.37 | -0.02 | -0.87% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.03 | 0.02 | -0.02 | -0.07 | -0.05 | -0.05 | -0.09 | -0.00 | 0.05 | 0.05 | 0.07 | 0.10 | 0.06 | -0.04 | -0.13 | -0.12 | -0.15 | -0.10 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.36 | -1.21 | -3.16 | -1.21 | -3.16 | -0.44 | -0.91 |
| 2013 | 0.14 | 2.71 | 0.29 | 2.71 | 0.29 | 1.45 | 0.90 |
| 2014 | 0.23 | 1.75 | 0.07 | 1.75 | 0.07 | 0.74 | 0.33 |
| 2015 | 0.14 | 0.96 | -0.67 | 0.96 | -0.67 | 0.81 | 0.44 |
| 2016 | 0.07 | 0.45 | -0.85 | 0.45 | -0.85 | -1.60 | -2.08 |
| 2017 | -0.01 | 0.22 | -1.30 | 0.22 | -1.30 | 0.56 | 0.15 |
| 2018 | -0.32 | -1.30 | -3.10 | -1.30 | -3.10 | 0.74 | 0.33 |
| 2019 | 0.21 | -0.20 | -1.71 | -0.20 | -1.71 | -0.25 | -0.64 |
| 2020 | -0.31 | 0.37 | -0.43 | 0.37 | -0.43 | -1.10 | -1.29 |
| 2021 | 0.01 | -0.30 | -1.42 | -0.30 | -1.42 | 0.48 | 0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: 130% of the gross P&L (18% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 1.25% against 1.71%).
- Against the market: long side 0.29% a year (Sharpe 0.06), short side 1.43% (Sharpe 0.30; positive = its names lagged the market); long share 17%. Raw: long 8.37%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.02% | 0.01 | 0.34 |
| mid | 17% | 0.29% | 0.07 | 0.34 |
| high | 82% | 1.40% | 0.45 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.520% | 30.4% | 60 |
| CLDR@2017-04-28 | CLDR | 0.336% | 19.6% | 78 |
| PRVB@2018-07-24 | PRVB | -0.304% | -17.8% | 46 |
| CCXI@2012-02-08 | CCXI | -0.289% | -16.9% | 31 |
| GME@2004-01-02 | GME | 0.282% | 16.5% | 151 |
| CRON@2018-02-27 | CRON | -0.274% | -16.0% | 50 |
| CVT@2013-08-09 | CVT | 0.222% | 13.0% | 19 |
| RECN@2004-01-02 | RGP | -0.213% | -12.5% | 197 |
| CYRX@2015-07-24 | CYRX | 0.206% | 12.0% | 56 |
| TRIP@2011-12-21 | TRIP | 0.202% | 11.8% | 200 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-11 | CRON@2018-02-27 | CRON | 0.19793 | -15.4% | -3.0511% | -17.9% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.04173 | 57.0% | 2.3783% | 13.9% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.07984 | -28.7% | -2.2949% | -13.4% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.03026 | 73.9% | 2.2347% | 13.1% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.03404 | 65.4% | 2.2262% | 13.0% |  |
| 2020-05-26 | ATRA@2014-10-16 | ATRA | 0.08775 | -23.6% | -2.0678% | -12.1% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.05381 | -38.4% | -2.0657% | -12.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.01995 | 99.8% | -1.9912% | -11.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.02331 | 85.3% | 1.9887% | 11.6% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | -0.02958 | -63.6% | 1.8807% | 11.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.01 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **9,242**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
