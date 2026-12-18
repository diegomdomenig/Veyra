# r2_xs23_ea_surprise_x_cgo__p22

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; CGO against the close of a-22 (without the pre-release month); decayed over 60 sessions from a+1, truncated at a+50 (decision 12).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.48 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.65 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -76% / 16% / 18% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.55 |
| IC t-stat (Newey-West, 10 lags) | 4.55 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0050 / 4.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 1.22% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.37% / 0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.38 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.19 | 0.09 |
| residual Sharpe after momentum and reversal | 0.48 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.46 |
| rank IC x 100 | 0.39 | 0.58 |
| IC t-stat | 4.55 | 5.20 |
| P&L t-stat, gross, unsmoothed | 0.59 | 0.26 |
| Sharpe, gross, best-net half-life | 0.58 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.71 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.58 | **0.48** | 0.57 | -0.00 | 0.68 |
| unsmoothed (h0) | 0.19 | -0.14 | 0.47 | -0.01 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.17 | 0.12 | 0.04 | -0.04 | -0.00 | 0.77 | -0.01 | 0.47 | 0.14 | -0.40 | -0.38 | -0.24 | -0.28 | 0.36 | 0.71 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.19 | -1.24% | 1.52% | 12.1% |
| 2 | -0.22 | 0.24 | -0.59% | 1.00% | 7.9% |
| 5 | -0.02 | 0.33 | -0.07% | 0.72% | 5.7% |
| 10 | 0.09 | 0.37 | 0.26% | 0.55% | 4.3% |
| 20 | 0.21 | 0.43 | 0.61% | 0.44% | 3.5% |
| 40 | 0.33 | 0.53 | 1.01% | 0.37% | 2.9% |
| 60 | 0.39 | 0.58 | 1.22% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.40 | 0.38 | 0.36 | 0.39 | 0.39 | 0.39 | 0.37 | 0.37 | 0.35 | 0.34 | 0.31 | 0.30 | 0.30 | 0.30 | 0.31 | 0.32 | 0.33 | 0.32 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | -0.39 | -0.59 | -1.11 | -1.57 | -0.39 | -0.59 |
| 2013 | 0.27 | 0.64 | 0.30 | 0.88 | -0.16 | 0.64 | 0.30 |
| 2014 | 0.19 | 1.98 | 1.63 | 0.94 | -0.27 | 1.98 | 1.63 |
| 2015 | 0.77 | 2.05 | 1.87 | 1.81 | 1.16 | 2.05 | 1.87 |
| 2016 | 0.14 | -2.07 | -2.26 | -2.61 | -3.39 | -2.07 | -2.26 |
| 2017 | 0.66 | 2.05 | 1.83 | 0.65 | -0.19 | 2.05 | 1.83 |
| 2018 | 0.49 | 1.29 | 1.08 | 0.96 | 0.14 | 1.29 | 1.08 |
| 2019 | 0.03 | -0.43 | -0.62 | -0.67 | -1.30 | -0.43 | -0.62 |
| 2020 | 0.41 | 0.53 | 0.40 | 0.33 | -0.08 | 0.53 | 0.40 |
| 2021 | 0.89 | 1.30 | 1.12 | 1.01 | 0.37 | 1.30 | 1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.58

- Top 1% of name-days: -76% of the gross P&L (16% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 2.00% against 1.81%).
- Against the market: long side 1.37% a year (Sharpe 0.72), short side 0.42% (Sharpe 0.26; positive = its names lagged the market); long share 77%. Raw: long 9.07%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.48% | 0.40 | 0.31 |
| mid | 50% | 0.91% | 0.63 | 0.32 |
| high | 23% | 0.42% | 0.26 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.079% | -4.4% | 2126 |
| SHOP@2015-05-21 | SHOP | 0.070% | 3.9% | 1407 |
| FIVN@2014-04-04 | FIVN | 0.069% | 3.8% | 1298 |
| HUBS@2014-10-09 | HUBS | 0.063% | 3.5% | 1574 |
| STMP@2004-01-02 |  | 0.062% | 3.4% | 2331 |
| CYBX@2004-01-02 | LIVN | 0.053% | 2.9% | 2408 |
| VEEV@2013-10-16 | VEEV | 0.048% | 2.7% | 1826 |
| SGMS@2004-01-02 | SGMS | -0.048% | -2.7% | 2365 |
| BTE@2006-03-27 | BTE | 0.048% | 2.6% | 431 |
| DXCM@2005-04-14 | DXCM | 0.047% | 2.6% | 2365 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04365 | -15.2% | 0.6625% | 3.7% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.05147 | 11.0% | -0.5659% | -3.1% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.06083 | 7.6% | -0.4634% | -2.6% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.06023 | 7.3% | -0.4413% | -2.4% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.05996 | -6.8% | 0.4078% | 2.3% |  |
| 2012-07-27 | OCZ@2010-04-23 | OCZ | -0.01347 | 30.1% | -0.4060% | -2.2% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.06527 | 5.6% | 0.3638% | 2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00208 | 171.6% | -0.3569% | -2.0% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.01450 | 23.0% | -0.3339% | -1.9% |  |
| 2012-06-25 | NAV@2004-01-02 | NAV | -0.05526 | -6.0% | 0.3333% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: -492% of the gross P&L (17% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.77% against 0.52%).
- Against the market: long side 0.99% a year (Sharpe 0.54), short side -0.49% (Sharpe -0.28; positive = its names lagged the market); long share 199%. Raw: long 8.69%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.07% | -0.06 | 0.30 |
| mid | 73% | 0.38% | 0.28 | 0.31 |
| high | 40% | 0.21% | 0.14 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.119% | -23.0% | 1628 |
| OCZ@2010-04-23 | OCZ | -0.080% | -15.5% | 50 |
| AVII@2004-01-02 | SRPT | -0.059% | -11.5% | 1762 |
| TDSC@2004-01-02 | DDD | 0.058% | 11.3% | 1760 |
| BTE@2006-03-27 | BTE | 0.054% | 10.4% | 306 |
| ONCE@2015-01-30 | ONCE | -0.053% | -10.3% | 688 |
| TITN@2007-12-06 | TITN | 0.051% | 9.8% | 740 |
| ACAT@2004-01-02 | ACAT | -0.048% | -9.2% | 892 |
| SHOP@2015-05-21 | SHOP | 0.046% | 8.9% | 1123 |
| LEAP@2005-06-29 | LEAP | -0.045% | -8.7% | 298 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.07695 | 7.3% | -0.5638% | -10.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00412 | 134.8% | -0.5559% | -10.7% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.02370 | 23.0% | -0.5457% | -10.5% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.06139 | 7.6% | -0.4677% | -9.0% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03026 | -15.2% | 0.4592% | 8.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00377 | 120.1% | -0.4526% | -8.7% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.04044 | 11.0% | -0.4446% | -8.6% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.07656 | -5.5% | 0.4235% | 8.2% |  |
| 2012-06-18 | FNSR@2004-01-02 | FNSR | -0.06639 | 5.7% | -0.3780% | -7.3% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.05106 | 7.3% | 0.3734% | 7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.58 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **57,808**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
