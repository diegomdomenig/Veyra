# r2_fq66_value_remeasured_composite__ctrl_npy

Control (FQ66 component, FQ58a): within-industry rank of (dividends + buybacks capped at free cash flow after stock pay - equity issued) / market cap; ex-financials.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.03** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.30 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.06 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -67% / 12% / -246% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.34 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.10 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / -0.48% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | -0.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.03 | -0.00 |
| residual Sharpe after momentum and reversal | 0.30 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | 0.09 |
| rank IC x 100 | 0.17 | 0.59 |
| IC t-stat | 1.34 | 3.15 |
| P&L t-stat, gross, unsmoothed | 0.10 | -0.01 |
| Sharpe, gross, best-net half-life | 0.03 | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.17 |
| best-net half-life | 0 | 0 |
| style R² | 0.70 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.03 | **0.30** | -0.35 | 0.01 | 0.36 |
| unsmoothed (h0) | 0.03 | 0.30 | -0.35 | 0.01 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.09 | -0.40 | -0.03 | 0.05 | -0.14 | -0.56 | 0.01 | -0.48 | 0.04 | 0.51 | 0.40 | 0.55 | 0.39 | -0.40 | 0.70 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.03 | -0.66% | 0.49% | 3.9% |
| 2 | -0.27 | -0.05 | -0.73% | 0.36% | 2.8% |
| 5 | -0.30 | -0.09 | -0.81% | 0.32% | 2.5% |
| 10 | -0.32 | -0.11 | -0.85% | 0.30% | 2.4% |
| 20 | -0.34 | -0.14 | -0.90% | 0.28% | 2.2% |
| 40 | -0.36 | -0.16 | -0.95% | 0.27% | 2.2% |
| 60 | -0.35 | -0.15 | -0.92% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.15 | 0.14 | 0.13 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 0.22 | -0.36 | 0.22 | -0.36 | 0.22 | -0.36 |
| 2013 | 0.32 | -0.12 | -0.69 | -0.12 | -0.69 | -0.12 | -0.69 |
| 2014 | 0.50 | 0.11 | -0.34 | 0.11 | -0.34 | 0.11 | -0.34 |
| 2015 | 0.14 | -0.22 | -0.56 | -0.22 | -0.56 | -0.22 | -0.56 |
| 2016 | 1.08 | 2.76 | 2.47 | 2.76 | 2.47 | 2.76 | 2.47 |
| 2017 | -0.05 | -0.74 | -1.09 | -0.74 | -1.09 | -0.74 | -1.09 |
| 2018 | -0.18 | -0.08 | -0.42 | -0.08 | -0.42 | -0.08 | -0.42 |
| 2019 | -0.36 | -0.42 | -0.70 | -0.42 | -0.70 | -0.42 | -0.70 |
| 2020 | -0.99 | -1.49 | -1.66 | -1.49 | -1.66 | -1.49 | -1.66 |
| 2021 | 0.82 | 1.30 | 1.07 | 1.30 | 1.07 | 1.30 | 1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.03

- Top 1% of name-days: -67% of the gross P&L (12% of the absolute contributions); top 10 names: -246%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.16% against 0.08%).
- Against the market: long side 0.57% a year (Sharpe 0.35), short side -0.48% (Sharpe -0.33; positive = its names lagged the market); long share 651%. Raw: long 8.45%, short -8.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 233% | 0.20% | 0.22 | 0.31 |
| mid | -312% | -0.26% | -0.22 | 0.33 |
| high | 179% | 0.15% | 0.13 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.074% | -86.8% | 2478 |
| DXCM@2005-04-14 | DXCM | -0.057% | -67.1% | 2479 |
| DDS@2004-01-02 | DDS | 0.056% | 65.9% | 2517 |
| AMZN@2004-01-02 | AMZN | -0.053% | -62.4% | 2517 |
| HEES@2006-01-31 | HEES | 0.046% | 53.8% | 2412 |
| REGN@2004-01-02 | REGN | -0.045% | -53.5% | 2516 |
| LSCC@2004-01-02 | LSCC | -0.043% | -50.4% | 1884 |
| RRGB@2004-01-02 | RRGB | 0.042% | 49.4% | 2480 |
| NFLX@2004-01-02 | NFLX | -0.041% | -48.8% | 2517 |
| NBIX@2004-01-02 | NBIX | -0.039% | -46.0% | 2454 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00110 | 281.1% | -0.3080% | -36.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00109 | 230.9% | -0.2517% | -29.7% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00227 | 75.0% | 0.1705% | 20.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00048 | 295.4% | -0.1430% | -16.9% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00180 | 76.6% | 0.1376% | 16.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00105 | 130.0% | -0.1370% | -16.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00110 | 121.7% | -0.1337% | -15.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00157 | 83.0% | 0.1304% | 15.4% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | 0.00238 | 50.6% | 0.1205% | 14.2% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00186 | 62.4% | 0.1162% | 13.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | -0.01 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **76,540**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
