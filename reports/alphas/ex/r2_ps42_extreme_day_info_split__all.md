# r2_ps42_extreme_day_info_split__all

Control for the main: every |z| > 3 day of t-1 .. t-5 followed (info = 1), carried 5 sessions; its negative is the plain fade of big moves.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.85 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.32 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 115% / 17% / 71% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.31 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.99 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.08 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | -1.10% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.11% / -0.14% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.41 |
| residual Sharpe after momentum and reversal | 0.85 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.35 |
| rank IC x 100 | -0.02 | -0.01 |
| IC t-stat | -0.31 | -0.14 |
| P&L t-stat, gross, unsmoothed | 0.99 | 1.15 |
| Sharpe, gross, best-net half-life | -0.11 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.50 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.85** | 0.07 | -0.89 | 0.24 |
| unsmoothed (h0) | 0.38 | 0.85 | 0.07 | -0.89 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.32 | -0.30 | 0.05 | 0.10 | -0.03 | -0.21 | 0.45 | 0.39 | 0.08 | 0.23 | -0.20 | -0.29 | -0.25 | -0.24 | 0.05 | 0.50 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | 0.38 | -7.34% | 9.65% | 76.6% |
| 2 | -0.93 | 0.12 | -4.26% | 4.58% | 36.3% |
| 5 | -0.89 | -0.08 | -3.12% | 2.57% | 20.4% |
| 10 | -0.90 | -0.27 | -2.57% | 1.55% | 12.3% |
| 20 | -0.79 | -0.31 | -2.01% | 0.97% | 7.7% |
| 40 | -0.56 | -0.18 | -1.36% | 0.68% | 5.4% |
| 60 | -0.45 | -0.11 | -1.10% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.01 | -0.02 | -0.05 | -0.03 | -0.03 | 0.00 | -0.09 | -0.02 | 0.02 | -0.02 | 0.01 | 0.04 | 0.11 | 0.04 | -0.06 | -0.12 | -0.13 | -0.08 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.49 | -1.64 | -3.80 | -1.64 | -3.80 | -0.69 | -1.17 |
| 2013 | 0.12 | 2.42 | -0.22 | 2.42 | -0.22 | 1.40 | 0.83 |
| 2014 | 0.17 | 2.25 | 0.49 | 2.25 | 0.49 | 0.90 | 0.48 |
| 2015 | 0.24 | 0.65 | -1.03 | 0.65 | -1.03 | 0.59 | 0.20 |
| 2016 | 0.11 | 0.20 | -1.32 | 0.20 | -1.32 | -1.43 | -1.91 |
| 2017 | 0.09 | 0.12 | -1.53 | 0.12 | -1.53 | 0.77 | 0.35 |
| 2018 | -0.22 | -1.30 | -3.31 | -1.30 | -3.31 | 0.87 | 0.45 |
| 2019 | 0.05 | 0.16 | -1.50 | 0.16 | -1.50 | -0.57 | -0.98 |
| 2020 | -0.28 | 0.44 | -0.34 | 0.44 | -0.34 | -1.20 | -1.39 |
| 2021 | -0.04 | 0.66 | -0.55 | 0.66 | -0.55 | 0.08 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: 115% of the gross P&L (17% of the absolute contributions); top 10 names: 71%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 2.05% against 2.55%).
- Against the market: long side 0.76% a year (Sharpe 0.15), short side 1.79% (Sharpe 0.39; positive = its names lagged the market); long share 30%. Raw: long 8.40%, short -5.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.25% | 0.07 | 0.34 |
| mid | -0% | -0.01% | -0.00 | 0.33 |
| high | 91% | 2.31% | 0.71 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.467% | 18.3% | 59 |
| CYRX@2015-07-24 | CYRX | 0.325% | 12.8% | 50 |
| GME@2004-01-02 | GME | 0.259% | 10.1% | 151 |
| KRNT@2015-04-02 | KRNT | 0.243% | 9.5% | 48 |
| WVE@2015-11-11 | WVE | 0.237% | 9.3% | 72 |
| AVII@2004-01-02 | SRPT | 0.230% | 9.0% | 203 |
| AVN@2004-01-02 | AVNR | 0.218% | 8.5% | 15 |
| JOYG@2004-01-02 | JOY | 0.196% | 7.7% | 105 |
| RECN@2004-01-02 | RGP | -0.196% | -7.7% | 197 |
| IMMU@2004-01-02 | IMMU | -0.182% | -7.2% | 82 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.03813 | 73.9% | 2.8162% | 11.1% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | 0.07898 | 33.8% | 2.6697% | 10.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.02511 | 92.7% | 2.3280% | 9.1% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.05727 | -38.4% | -2.1985% | -8.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.02201 | 99.8% | -2.1965% | -8.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.02505 | 85.3% | 2.1371% | 8.4% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | 0.07254 | 27.9% | 2.0270% | 8.0% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.03530 | 57.0% | 2.0117% | 7.9% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.05889 | -28.7% | -1.6927% | -6.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.01281 | 121.7% | -1.5582% | -6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.03 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **36,304**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
