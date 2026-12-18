# r2_xs23_ea_surprise_x_cgo

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; SURP (0.5 + m (1 + 2 |rk CGO|)); decayed over 60 sessions from a+1, truncated at a+50 (decision 12) (catalogue a).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.47 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.63 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -85% / 16% / 19% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.62 |
| IC t-stat (Newey-West, 10 lags) | 4.71 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0050 / 4.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 1.21% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.37% / 0.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.37 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.14 | 0.03 |
| residual Sharpe after momentum and reversal | 0.47 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.44 |
| rank IC x 100 | 0.41 | 0.57 |
| IC t-stat | 4.71 | 5.10 |
| P&L t-stat, gross, unsmoothed | 0.42 | 0.08 |
| Sharpe, gross, best-net half-life | 0.56 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.47** | 0.59 | -0.01 | 0.70 |
| unsmoothed (h0) | 0.14 | -0.22 | 0.48 | -0.03 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.17 | 0.11 | 0.04 | -0.05 | -0.00 | 0.77 | 0.00 | 0.46 | 0.15 | -0.40 | -0.38 | -0.24 | -0.28 | 0.36 | 0.72 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.14 | -1.38% | 1.52% | 12.1% |
| 2 | -0.27 | 0.18 | -0.74% | 1.00% | 7.9% |
| 5 | -0.07 | 0.27 | -0.20% | 0.72% | 5.7% |
| 10 | 0.06 | 0.33 | 0.18% | 0.55% | 4.3% |
| 20 | 0.19 | 0.41 | 0.57% | 0.44% | 3.5% |
| 40 | 0.31 | 0.51 | 0.99% | 0.37% | 2.9% |
| 60 | 0.38 | 0.56 | 1.21% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.42 | 0.40 | 0.37 | 0.39 | 0.40 | 0.40 | 0.37 | 0.37 | 0.37 | 0.36 | 0.33 | 0.32 | 0.32 | 0.31 | 0.33 | 0.33 | 0.35 | 0.34 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -0.40 | -0.59 | -0.97 | -1.42 | -0.40 | -0.59 |
| 2013 | 0.25 | 0.50 | 0.16 | 0.93 | -0.11 | 0.50 | 0.16 |
| 2014 | 0.23 | 1.66 | 1.31 | 0.64 | -0.54 | 1.66 | 1.31 |
| 2015 | 0.74 | 1.93 | 1.76 | 1.62 | 0.98 | 1.93 | 1.76 |
| 2016 | 0.23 | -2.03 | -2.22 | -2.52 | -3.31 | -2.03 | -2.22 |
| 2017 | 0.64 | 2.01 | 1.79 | 0.61 | -0.21 | 2.01 | 1.79 |
| 2018 | 0.53 | 1.32 | 1.12 | 0.80 | 0.02 | 1.32 | 1.12 |
| 2019 | -0.02 | -0.36 | -0.55 | -0.85 | -1.48 | -0.36 | -0.55 |
| 2020 | 0.50 | 0.54 | 0.41 | 0.25 | -0.15 | 0.54 | 0.41 |
| 2021 | 0.87 | 1.41 | 1.24 | 1.09 | 0.43 | 1.41 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: -85% of the gross P&L (16% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.97% against 1.79%).
- Against the market: long side 1.37% a year (Sharpe 0.72), short side 0.40% (Sharpe 0.24; positive = its names lagged the market); long share 78%. Raw: long 9.07%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.38% | 0.31 | 0.31 |
| mid | 56% | 0.99% | 0.69 | 0.32 |
| high | 23% | 0.41% | 0.26 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.080% | -4.5% | 2126 |
| SHOP@2015-05-21 | SHOP | 0.072% | 4.0% | 1407 |
| FIVN@2014-04-04 | FIVN | 0.068% | 3.8% | 1298 |
| STMP@2004-01-02 |  | 0.067% | 3.7% | 2331 |
| HUBS@2014-10-09 | HUBS | 0.062% | 3.4% | 1574 |
| CYBX@2004-01-02 | LIVN | 0.055% | 3.1% | 2408 |
| BTE@2006-03-27 | BTE | 0.053% | 2.9% | 431 |
| VEEV@2013-10-16 | VEEV | 0.048% | 2.7% | 1826 |
| SGMS@2004-01-02 | SGMS | -0.046% | -2.6% | 2365 |
| DXCM@2005-04-14 | DXCM | 0.045% | 2.5% | 2365 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04379 | -15.2% | 0.6647% | 3.7% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.05241 | 11.0% | -0.5762% | -3.2% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.06410 | 7.6% | -0.4883% | -2.7% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.06374 | 7.3% | -0.4670% | -2.6% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.06197 | -6.8% | 0.4214% | 2.4% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.06772 | 5.6% | 0.3775% | 2.1% |  |
| 2012-07-27 | OCZ@2010-04-23 | OCZ | -0.01201 | 30.1% | -0.3620% | -2.0% |  |
| 2012-06-25 | NAV@2004-01-02 | NAV | -0.05697 | -6.0% | 0.3437% | 1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00197 | 171.6% | -0.3380% | -1.9% |  |
| 2012-07-03 | NAV@2004-01-02 | NAV | -0.04634 | 7.2% | -0.3335% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: -709% of the gross P&L (17% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.62% against 0.38%).
- Against the market: long side 0.83% a year (Sharpe 0.46), short side -0.48% (Sharpe -0.27; positive = its names lagged the market); long share 235%. Raw: long 8.53%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -58% | -0.22% | -0.19 | 0.30 |
| mid | 106% | 0.40% | 0.29 | 0.31 |
| high | 52% | 0.20% | 0.14 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.107% | -28.3% | 1628 |
| OCZ@2010-04-23 | OCZ | -0.068% | -18.1% | 50 |
| TDSC@2004-01-02 | DDD | 0.061% | 16.1% | 1760 |
| BTE@2006-03-27 | BTE | 0.058% | 15.4% | 306 |
| TITN@2007-12-06 | TITN | 0.054% | 14.3% | 740 |
| CASY@2004-01-02 | CASY | 0.051% | 13.4% | 1815 |
| UNFI@2004-01-02 | UNFI | 0.049% | 13.0% | 1904 |
| ACAT@2004-01-02 | ACAT | -0.049% | -13.0% | 892 |
| ONCE@2015-01-30 | ONCE | -0.049% | -12.9% | 688 |
| AVII@2004-01-02 | SRPT | -0.049% | -12.9% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.08196 | 7.3% | -0.6006% | -15.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00379 | 134.8% | -0.5113% | -13.6% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.06374 | 7.6% | -0.4856% | -12.9% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03144 | -15.2% | 0.4772% | 12.6% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.02020 | 23.0% | -0.4652% | -12.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00368 | 120.1% | -0.4415% | -11.7% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.07947 | -5.5% | 0.4397% | 11.7% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.03825 | 11.0% | -0.4205% | -11.1% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.05472 | 7.3% | 0.4001% | 10.6% |  |
| 2012-06-13 | NAV@2004-01-02 | NAV | -0.08138 | -4.5% | 0.3657% | 9.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.62 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **56,520**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
