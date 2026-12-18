# r2_xs23_ea_surprise_x_cgo__mf

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; CGO of mutual-fund advisers' cost basis only (variant b); decayed over 60 sessions from a+1, truncated at a+50 (decision 12).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.41 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.61 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -97% / 16% / 19% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.64 |
| IC t-stat (Newey-West, 10 lags) | 4.74 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 4.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 1.09% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.33% / 0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.35 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.14 | 0.01 |
| residual Sharpe after momentum and reversal | 0.41 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.42 |
| rank IC x 100 | 0.40 | 0.56 |
| IC t-stat | 4.74 | 4.97 |
| P&L t-stat, gross, unsmoothed | 0.43 | 0.03 |
| Sharpe, gross, best-net half-life | 0.54 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.70 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.54 | **0.41** | 0.56 | -0.00 | 0.68 |
| unsmoothed (h0) | 0.14 | -0.21 | 0.46 | -0.02 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.17 | 0.11 | 0.04 | -0.05 | -0.00 | 0.76 | -0.01 | 0.46 | 0.15 | -0.40 | -0.37 | -0.23 | -0.28 | 0.36 | 0.70 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | 0.14 | -1.38% | 1.52% | 12.1% |
| 2 | -0.28 | 0.18 | -0.74% | 1.00% | 7.9% |
| 5 | -0.10 | 0.25 | -0.27% | 0.72% | 5.7% |
| 10 | 0.02 | 0.30 | 0.06% | 0.55% | 4.3% |
| 20 | 0.14 | 0.37 | 0.43% | 0.44% | 3.5% |
| 40 | 0.28 | 0.48 | 0.87% | 0.37% | 3.0% |
| 60 | 0.35 | 0.54 | 1.09% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.41 | 0.39 | 0.37 | 0.38 | 0.39 | 0.39 | 0.37 | 0.36 | 0.36 | 0.34 | 0.31 | 0.30 | 0.30 | 0.30 | 0.31 | 0.32 | 0.32 | 0.32 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | -0.30 | -0.51 | -0.93 | -1.39 | -0.30 | -0.51 |
| 2013 | 0.27 | 0.49 | 0.14 | 0.74 | -0.36 | 0.49 | 0.14 |
| 2014 | 0.14 | 1.47 | 1.12 | 0.38 | -0.79 | 1.47 | 1.12 |
| 2015 | 0.81 | 1.97 | 1.78 | 1.78 | 1.12 | 1.97 | 1.78 |
| 2016 | 0.24 | -1.97 | -2.17 | -2.65 | -3.47 | -1.97 | -2.17 |
| 2017 | 0.64 | 2.10 | 1.88 | 0.78 | -0.07 | 2.10 | 1.88 |
| 2018 | 0.50 | 1.15 | 0.94 | 0.65 | -0.16 | 1.15 | 0.94 |
| 2019 | -0.01 | -0.41 | -0.60 | -0.54 | -1.19 | -0.41 | -0.60 |
| 2020 | 0.46 | 0.50 | 0.37 | 0.16 | -0.24 | 0.50 | 0.37 |
| 2021 | 0.94 | 1.29 | 1.12 | 1.12 | 0.46 | 1.29 | 1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.54

- Top 1% of name-days: -97% of the gross P&L (16% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.87% against 1.68%).
- Against the market: long side 1.33% a year (Sharpe 0.72), short side 0.33% (Sharpe 0.20; positive = its names lagged the market); long share 80%. Raw: long 9.03%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.32% | 0.28 | 0.31 |
| mid | 58% | 0.98% | 0.69 | 0.32 |
| high | 23% | 0.38% | 0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.076% | -4.5% | 2126 |
| SHOP@2015-05-21 | SHOP | 0.074% | 4.4% | 1407 |
| STMP@2004-01-02 |  | 0.067% | 4.0% | 2331 |
| FIVN@2014-04-04 | FIVN | 0.064% | 3.8% | 1298 |
| HUBS@2014-10-09 | HUBS | 0.063% | 3.7% | 1574 |
| TSRO@2012-06-28 |  | -0.053% | -3.1% | 1407 |
| NAV@2004-01-02 |  | 0.048% | 2.9% | 2301 |
| DXCM@2005-04-14 | DXCM | 0.047% | 2.8% | 2365 |
| VEEV@2013-10-16 | VEEV | 0.046% | 2.7% | 1826 |
| BTE@2006-03-27 | BTE | 0.046% | 2.7% | 431 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.05474 | -15.2% | 0.8309% | 5.0% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.06116 | 11.0% | -0.6724% | -4.0% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.08006 | 7.6% | -0.6099% | -3.6% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.08139 | 7.3% | -0.5964% | -3.6% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.07347 | -6.8% | 0.4996% | 3.0% |  |
| 2012-07-03 | NAV@2004-01-02 | NAV | -0.05694 | 7.2% | -0.4099% | -2.4% |  |
| 2012-06-25 | NAV@2004-01-02 | NAV | -0.06760 | -6.0% | 0.4078% | 2.4% |  |
| 2012-07-10 | NAV@2004-01-02 | NAV | -0.05225 | -7.3% | 0.3797% | 2.3% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.06362 | -5.5% | 0.3520% | 2.1% |  |
| 2012-07-27 | OCZ@2010-04-23 | OCZ | -0.01146 | 30.1% | -0.3454% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: -657% of the gross P&L (17% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.60% against 0.38%).
- Against the market: long side 0.72% a year (Sharpe 0.40), short side -0.36% (Sharpe -0.21; positive = its names lagged the market); long share 200%. Raw: long 8.42%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -60% | -0.23% | -0.21 | 0.30 |
| mid | 102% | 0.39% | 0.30 | 0.32 |
| high | 58% | 0.22% | 0.15 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.100% | -26.1% | 1628 |
| OCZ@2010-04-23 | OCZ | -0.067% | -17.5% | 50 |
| UNFI@2004-01-02 | UNFI | 0.061% | 15.9% | 1904 |
| AVII@2004-01-02 | SRPT | -0.057% | -14.9% | 1762 |
| NAV@2004-01-02 |  | 0.055% | 14.5% | 1835 |
| BTE@2006-03-27 | BTE | 0.055% | 14.3% | 306 |
| TITN@2007-12-06 | TITN | 0.055% | 14.3% | 740 |
| TSRO@2012-06-28 | TSRO | -0.054% | -14.2% | 1093 |
| XRTX@2004-06-24 | XRTX | -0.053% | -13.9% | 350 |
| CASY@2004-01-02 | CASY | 0.051% | 13.4% | 1815 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.09592 | 7.3% | -0.7028% | -18.4% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04340 | -15.2% | 0.6588% | 17.2% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.07440 | 7.6% | -0.5668% | -14.8% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.09921 | -5.5% | 0.5489% | 14.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00367 | 134.8% | -0.4948% | -13.0% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.04478 | 11.0% | -0.4923% | -12.9% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.01941 | 23.0% | -0.4470% | -11.7% |  |
| 2012-06-13 | NAV@2004-01-02 | NAV | -0.09895 | -4.5% | 0.4446% | 11.6% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.05390 | 7.3% | 0.3941% | 10.3% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.05537 | -6.8% | 0.3765% | 9.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.61 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **57,668**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
