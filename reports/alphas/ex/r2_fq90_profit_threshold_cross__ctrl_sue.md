# r2_fq90_profit_threshold_cross__ctrl_sue

Control: plain post-earnings drift, the latest release's eps_sue clipped at +-6, held until the next release.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.04 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.26 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -269% / 12% / 22% |
| rank IC (1 session ahead), mean | 0.0058 |
| IC information ratio, annualised | 2.21 |
| IC t-stat (Newey-West, 10 lags) | 6.67 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0059 / 6.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / -0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.28 | 0.23 |
| residual Sharpe after momentum and reversal | 0.04 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.24 |
| rank IC x 100 | 0.58 | 0.71 |
| IC t-stat | 6.67 | 6.56 |
| P&L t-stat, gross, unsmoothed | 0.90 | 0.70 |
| Sharpe, gross, best-net half-life | 0.28 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.13 |
| best-net half-life | 0 | 0 |
| style R² | 0.52 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.28 | **0.04** | 0.26 | -0.00 | 0.49 |
| unsmoothed (h0) | 0.28 | 0.04 | 0.26 | -0.00 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.23 | -0.05 | -0.01 | 0.02 | -0.11 | 0.60 | -0.01 | 0.11 | 0.27 | -0.21 | -0.23 | 0.00 | -0.08 | 0.25 | 0.52 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.28 | -0.32% | 0.55% | 4.3% |
| 2 | -0.31 | 0.10 | -0.53% | 0.45% | 3.6% |
| 5 | -0.34 | 0.05 | -0.59% | 0.42% | 3.3% |
| 10 | -0.33 | 0.04 | -0.58% | 0.39% | 3.1% |
| 20 | -0.28 | 0.07 | -0.49% | 0.36% | 2.9% |
| 40 | -0.24 | 0.09 | -0.43% | 0.33% | 2.6% |
| 60 | -0.21 | 0.10 | -0.38% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.58 | 0.51 | 0.49 | 0.49 | 0.46 | 0.47 | 0.46 | 0.46 | 0.45 | 0.42 | 0.43 | 0.43 | 0.43 | 0.41 | 0.41 | 0.41 | 0.41 | 0.40 | 0.39 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.86 | 1.27 | 0.69 | 1.27 | 0.69 | 1.27 | 0.69 |
| 2013 | 0.67 | 0.59 | -0.14 | 0.59 | -0.14 | 0.59 | -0.14 |
| 2014 | 0.60 | 0.88 | 0.05 | 0.88 | 0.05 | 0.88 | 0.05 |
| 2015 | 1.38 | 1.82 | 1.35 | 1.82 | 1.35 | 1.82 | 1.35 |
| 2016 | 0.49 | -0.15 | -0.68 | -0.15 | -0.68 | -0.15 | -0.68 |
| 2017 | 1.14 | 1.91 | 1.30 | 1.91 | 1.30 | 1.91 | 1.30 |
| 2018 | 0.13 | -1.08 | -1.75 | -1.08 | -1.75 | -1.08 | -1.75 |
| 2019 | -0.34 | -1.65 | -2.24 | -1.65 | -2.24 | -1.65 | -2.24 |
| 2020 | 0.01 | -1.01 | -1.29 | -1.01 | -1.29 | -1.01 | -1.29 |
| 2021 | 0.87 | 2.01 | 1.56 | 2.01 | 1.56 | 2.01 | 1.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.28

- Top 1% of name-days: -269% of the gross P&L (12% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.44% against 0.48%).
- Against the market: long side 0.69% a year (Sharpe 0.65), short side -0.21% (Sharpe -0.22; positive = its names lagged the market); long share 144%. Raw: long 8.56%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.15% | 0.18 | 0.32 |
| mid | 33% | 0.16% | 0.20 | 0.33 |
| high | 36% | 0.18% | 0.19 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.043% | -8.9% | 985 |
| WTW@2004-01-02 | WW | 0.037% | 7.7% | 2411 |
| LE@2014-04-07 | LE | 0.032% | 6.6% | 1657 |
| ATRO@2004-01-02 | ATRO | -0.032% | -6.5% | 1824 |
| AMC@2013-12-18 | AMC | 0.031% | 6.4% | 1471 |
| AA@2016-11-01 | AA | 0.030% | 6.2% | 933 |
| STRP@2013-08-01 |  | -0.027% | -5.6% | 565 |
| NFLX@2004-01-02 | NFLX | 0.027% | 5.5% | 2517 |
| UNFI@2004-01-02 | UNFI | 0.026% | 5.5% | 2149 |
| ABFS@2004-01-02 | ARCB | 0.026% | 5.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00131 | 199.7% | 0.2622% | 5.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00094 | 193.5% | 0.1813% | 3.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00047 | 295.4% | -0.1382% | -2.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00090 | 151.2% | -0.1364% | -2.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00142 | 92.5% | 0.1310% | 2.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00115 | 110.5% | 0.1276% | 2.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00101 | 124.5% | 0.1263% | 2.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00129 | 95.2% | 0.1232% | 2.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00043 | 281.1% | 0.1211% | 2.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00099 | 112.2% | -0.1112% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.50 | 0.79 |

## Trials

Trials in this window, every evaluation counted: **91,128**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
