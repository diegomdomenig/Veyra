# r2_xs11_unfiled_news_move__pre5

As (ii) with no 8-K from k-5 through k+4.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.91 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.87 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 30% / 10% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 2.12 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0084 / 2.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.80 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 3.24% |
| daily turnover | 9.9% |
| cost-model cost a year | 5.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / 4.86% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.84 |
| best-gross half-life | 2 | 10 |
| Sharpe, gross, unsmoothed | 0.54 | 0.47 |
| residual Sharpe after momentum and reversal | 0.91 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.77 |
| rank IC x 100 | 0.10 | 0.10 |
| IC t-stat | 2.12 | 1.87 |
| P&L t-stat, gross, unsmoothed | 1.80 | 1.57 |
| Sharpe, gross, best-net half-life | 0.84 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.62 |
| best-net half-life | 10 | 10 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.95 | **0.91** | -0.05 | 0.13 | 0.00 |
| unsmoothed (h0) | 0.54 | 0.50 | -0.03 | 0.14 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.06 | 0.07 | -0.08 | 0.03 | 0.01 | -0.05 | -0.05 | -0.04 | -0.05 | 0.05 | 0.05 | 0.03 | 0.04 | 0.02 | 0.02 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.54 | -0.75% | 5.07% | 40.3% |
| 2 | 0.55 | 0.95 | 4.23% | 2.85% | 22.6% |
| 5 | 0.44 | 0.76 | 2.97% | 1.95% | 15.4% |
| 10 | 0.58 | 0.84 | 3.24% | 1.25% | 9.9% |
| 20 | 0.39 | 0.62 | 1.73% | 0.82% | 6.5% |
| 40 | 0.09 | 0.31 | 0.34% | 0.58% | 4.6% |
| 60 | 0.03 | 0.25 | 0.12% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.12 | 0.10 | 0.11 | 0.06 | 0.09 | 0.06 | 0.08 | 0.07 | 0.04 | 0.07 | 0.08 | 0.01 | 0.04 | 0.10 | 0.06 | 0.02 | 0.01 | 0.03 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | -0.13 | -0.61 | -0.45 | -1.21 | -0.02 | -0.33 |
| 2013 | -0.15 | -0.31 | -0.91 | -0.98 | -1.97 | -0.27 | -0.67 |
| 2014 | 0.32 | 1.68 | 1.13 | 2.74 | 1.82 | 1.40 | 1.02 |
| 2015 | 0.23 | 0.62 | 0.14 | 0.55 | -0.19 | 0.49 | 0.14 |
| 2016 | 0.22 | 1.61 | 1.30 | 0.78 | 0.34 | 2.26 | 2.04 |
| 2017 | -0.09 | -0.88 | -1.31 | -2.07 | -2.87 | -0.11 | -0.35 |
| 2018 | 0.15 | 0.54 | 0.15 | -0.23 | -0.86 | 1.37 | 1.11 |
| 2019 | 0.24 | 1.97 | 1.68 | 2.73 | 2.17 | 1.40 | 1.20 |
| 2020 | 0.33 | 2.87 | 2.63 | 1.88 | 1.53 | 0.93 | 0.75 |
| 2021 | 0.13 | 0.90 | 0.52 | 0.66 | 0.03 | 0.24 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.95

- Top 1% of name-days: 80% of the gross P&L (30% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 6.50% against 7.27%).
- Against the market: long side 1.34% a year (Sharpe 0.21), short side 5.93% (Sharpe 0.97; positive = its names lagged the market); long share 18%. Raw: long 7.25%, short 0.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 3.32% | 0.73 | 0.14 |
| mid | -17% | -1.24% | -0.25 | 0.24 |
| high | 71% | 5.19% | 1.10 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ISIS@2004-01-02 | IONS | 0.467% | 6.4% | 361 |
| RTN@2004-01-02 |  | -0.456% | -6.3% | 684 |
| RIMM@2004-01-02 | BB | -0.452% | -6.2% | 952 |
| SNCR@2006-06-15 | SNCR | 0.441% | 6.1% | 267 |
| EBIX@2004-01-02 | EBIX | 0.432% | 5.9% | 446 |
| MRNA@2018-12-07 | MRNA | -0.377% | -5.2% | 212 |
| CRBP@2015-04-16 | CRBP | 0.351% | 4.8% | 74 |
| AUPH@2014-09-02 | AUPH | 0.350% | 4.8% | 232 |
| DRNA@2014-01-30 | DRNA | -0.344% | -4.7% | 39 |
| SRNE@2013-10-25 | SRNE | 0.342% | 4.7% | 191 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.08412 | 51.3% | 4.3141% | 5.9% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.07086 | 43.1% | 3.0519% | 4.2% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | -0.07249 | -39.9% | 2.8914% | 4.0% |  |
| 2019-10-08 | PBYI@2012-10-19 | PBYI | 0.13045 | -21.9% | -2.8629% | -3.9% |  |
| 2017-10-06 | SNCR@2006-06-15 | SNCR | 0.08600 | 32.0% | 2.7516% | 3.8% |  |
| 2016-11-02 | XENT@2014-07-24 | XENT | -0.06194 | -43.2% | 2.6755% | 3.7% |  |
| 2016-11-03 | PTCT@2013-06-20 | PTCT | 0.07485 | -33.0% | -2.4671% | -3.4% |  |
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.05647 | 40.9% | 2.3067% | 3.2% |  |
| 2020-09-23 | ACB@2018-10-23 | ACB | 0.07822 | -29.4% | -2.2973% | -3.2% |  |
| 2016-03-08 | TK@2004-01-02 | TK | 0.11112 | -19.2% | -2.1305% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: 46% of the gross P&L (13% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 3.88% against 4.50%).
- Against the market: long side 0.14% a year (Sharpe 0.02), short side 4.29% (Sharpe 0.66; positive = its names lagged the market); long share 3%. Raw: long 5.35%, short -0.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 2.40% | 0.50 | 0.12 |
| mid | -44% | -1.99% | -0.38 | 0.20 |
| high | 91% | 4.08% | 0.77 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGTX@2013-05-30 | TGTX | 0.645% | 14.3% | 44 |
| SNCR@2006-06-15 | SNCR | 0.573% | 12.8% | 29 |
| DB@2004-01-02 | DB | -0.561% | -12.5% | 219 |
| PTCT@2013-06-20 | PTCT | -0.514% | -11.4% | 66 |
| MNK@2013-07-01 | MNK | -0.509% | -11.3% | 80 |
| IPXL@2004-01-02 | IPXL | 0.482% | 10.7% | 40 |
| CRBP@2015-04-16 | CRBP | 0.424% | 9.4% | 10 |
| SRNE@2013-10-25 | SRNE | 0.408% | 9.1% | 48 |
| ISIS@2004-01-02 | IONS | 0.404% | 9.0% | 78 |
| IMMU@2004-01-02 | IMMU | 0.392% | 8.7% | 11 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-02 | XENT@2014-07-24 | XENT | -0.10680 | -43.2% | 4.6133% | 10.3% |  |
| 2016-09-30 | DB@2004-01-02 | DB | -0.29667 | 14.0% | -4.1606% | -9.3% |  |
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.09967 | 40.9% | 4.0714% | 9.1% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.15067 | 26.3% | -3.9607% | -8.8% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.07114 | 51.3% | 3.6483% | 8.1% |  |
| 2016-11-03 | PTCT@2013-06-20 | PTCT | 0.10261 | -33.0% | -3.3822% | -7.5% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.06369 | 43.1% | 2.7430% | 6.1% |  |
| 2017-10-06 | SNCR@2006-06-15 | SNCR | 0.08096 | 32.0% | 2.5906% | 5.8% |  |
| 2020-12-15 | TGTX@2013-05-30 | TGTX | 0.15143 | 17.0% | 2.5682% | 5.7% |  |
| 2016-03-08 | TK@2004-01-02 | TK | 0.12243 | -19.2% | -2.3474% | -5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.04 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **17,110**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
