# r2_ea5_surp_rev_margin_split__pctz_h63vs

EA5 in percent without own scaling: z(revenue surprise, clipped at +-0.5) + 0.25 z(margin surprise), each z-scored over the releases of the trailing 252 sessions; held 63 sessions, inverse-volatility sizing (units against own scale).

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -60% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.43 |
| IC t-stat (Newey-West, 10 lags) | 4.14 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 4.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.67 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.67 |
| residual Sharpe after momentum and reversal | 0.53 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.68 |
| rank IC x 100 | 0.33 | 0.33 |
| IC t-stat | 4.14 | 3.96 |
| P&L t-stat, gross, unsmoothed | 1.86 | 2.00 |
| Sharpe, gross, best-net half-life | 0.47 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.56 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.53** | 0.22 | -0.00 | 0.47 |
| unsmoothed (h0) | 0.64 | 0.53 | 0.22 | -0.00 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | 0.22 | 0.03 | -0.05 | 0.11 | 0.67 | -0.02 | 0.37 | 0.10 | -0.38 | -0.34 | -0.29 | -0.30 | 0.37 | 0.56 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.64 | -0.12% | 0.80% | 6.3% |
| 2 | -0.12 | 0.43 | -0.18% | 0.57% | 4.6% |
| 5 | -0.16 | 0.33 | -0.24% | 0.50% | 4.0% |
| 10 | -0.15 | 0.29 | -0.24% | 0.46% | 3.6% |
| 20 | -0.08 | 0.32 | -0.14% | 0.41% | 3.3% |
| 40 | 0.04 | 0.40 | 0.08% | 0.37% | 3.0% |
| 60 | 0.13 | 0.47 | 0.22% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.31 | 0.30 | 0.27 | 0.26 | 0.26 | 0.26 | 0.26 | 0.25 | 0.25 | 0.26 | 0.26 | 0.25 | 0.24 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.32 | 0.16 | -0.40 | 0.16 | -0.40 | -0.39 | -0.68 |
| 2013 | 0.26 | 1.68 | 0.43 | 1.68 | 0.43 | 1.35 | 0.71 |
| 2014 | 0.18 | 0.97 | -0.27 | 0.97 | -0.27 | 1.55 | 0.94 |
| 2015 | 0.88 | 1.84 | 1.13 | 1.84 | 1.13 | 1.49 | 1.14 |
| 2016 | 0.03 | -1.91 | -2.71 | -1.91 | -2.71 | -2.19 | -2.54 |
| 2017 | 0.67 | 2.46 | 1.52 | 2.46 | 1.52 | 2.35 | 1.92 |
| 2018 | 0.44 | 1.64 | 0.77 | 1.64 | 0.77 | 1.06 | 0.64 |
| 2019 | -0.12 | -0.77 | -1.47 | -0.77 | -1.47 | -0.72 | -1.09 |
| 2020 | 0.59 | 0.76 | 0.27 | 0.76 | 0.27 | 0.76 | 0.54 |
| 2021 | 0.46 | 0.79 | 0.09 | 0.79 | 0.09 | 0.90 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: -60% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 0.94% against 0.92%).
- Against the market: long side 0.78% a year (Sharpe 0.45), short side 0.13% (Sharpe 0.07; positive = its names lagged the market); long share 86%. Raw: long 8.43%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.29% | 0.41 | 0.29 |
| mid | 50% | 0.46% | 0.64 | 0.31 |
| high | 18% | 0.17% | 0.23 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYBX@2004-01-02 | LIVN | 0.090% | 9.8% | 2041 |
| WOR@2004-01-02 | WOR | 0.057% | 6.2% | 2157 |
| BF.B@2004-01-02 | BF.B | -0.051% | -5.6% | 1052 |
| TITN@2007-12-06 | TITN | 0.044% | 4.8% | 538 |
| SVU@2004-01-02 | SVU | -0.034% | -3.7% | 932 |
| AZZ@2004-01-02 | AZZ | -0.034% | -3.6% | 2011 |
| ABM@2004-01-02 | ABM | 0.033% | 3.6% | 1987 |
| VRNT@2004-01-02 | VRNT | -0.033% | -3.6% | 2107 |
| CMN@2004-01-02 |  | 0.033% | 3.6% | 1946 |
| APOL@2004-01-02 |  | -0.033% | -3.6% | 906 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.09725 | 5.6% | 0.5420% | 5.9% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.07466 | -6.4% | -0.4767% | -5.2% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.05805 | 7.3% | 0.4245% | 4.6% |  |
| 2012-06-19 | TITN@2007-12-06 | TITN | 0.06879 | 4.8% | 0.3335% | 3.6% |  |
| 2012-06-22 | TITN@2007-12-06 | TITN | 0.06407 | 5.0% | 0.3205% | 3.5% |  |
| 2012-07-13 | SVU@2004-01-02 | SVU | 0.02328 | -13.8% | -0.3202% | -3.5% |  |
| 2012-06-11 | VRNT@2004-01-02 | VRNT | 0.08880 | -3.5% | -0.3107% | -3.4% |  |
| 2012-06-29 | WOR@2004-01-02 | WOR | 0.04432 | 6.7% | 0.2957% | 3.2% |  |
| 2012-07-11 | SONC@2004-01-02 | SONC | 0.02995 | -9.4% | -0.2808% | -3.1% |  |
| 2012-06-21 | ALOG@2004-01-02 | ALOG | -0.06472 | -4.2% | 0.2721% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.43 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **40,672**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
