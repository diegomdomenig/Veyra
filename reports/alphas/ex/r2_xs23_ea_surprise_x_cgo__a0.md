# r2_xs23_ea_surprise_x_cgo__a0

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; catalogue score decayed over 60 sessions from a (entry at the release session), truncated at a+50.

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.46 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.62 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -87% / 16% / 21% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.65 |
| IC t-stat (Newey-West, 10 lags) | 4.86 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 5.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 1.20% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / 0.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.27 | 0.10 |
| residual Sharpe after momentum and reversal | 0.46 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.43 |
| rank IC x 100 | 0.42 | 0.59 |
| IC t-stat | 4.86 | 5.29 |
| P&L t-stat, gross, unsmoothed | 0.83 | 0.29 |
| Sharpe, gross, best-net half-life | 0.56 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.46** | 0.59 | -0.01 | 0.70 |
| unsmoothed (h0) | 0.27 | 0.02 | 0.48 | -0.03 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.17 | 0.11 | 0.04 | -0.05 | -0.00 | 0.77 | 0.00 | 0.46 | 0.15 | -0.40 | -0.38 | -0.24 | -0.28 | 0.36 | 0.72 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.27 | -0.95% | 1.47% | 11.6% |
| 2 | -0.23 | 0.21 | -0.63% | 0.97% | 7.7% |
| 5 | -0.06 | 0.28 | -0.17% | 0.71% | 5.6% |
| 10 | 0.06 | 0.33 | 0.18% | 0.54% | 4.3% |
| 20 | 0.19 | 0.41 | 0.57% | 0.44% | 3.5% |
| 40 | 0.31 | 0.51 | 0.98% | 0.37% | 2.9% |
| 60 | 0.38 | 0.56 | 1.20% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.42 | 0.40 | 0.40 | 0.38 | 0.39 | 0.41 | 0.38 | 0.38 | 0.36 | 0.37 | 0.35 | 0.33 | 0.33 | 0.32 | 0.32 | 0.34 | 0.35 | 0.35 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -0.42 | -0.61 | -0.55 | -1.01 | -0.42 | -0.61 |
| 2013 | 0.30 | 0.51 | 0.17 | 1.63 | 0.64 | 0.51 | 0.17 |
| 2014 | 0.23 | 1.67 | 1.32 | 1.40 | 0.30 | 1.67 | 1.32 |
| 2015 | 0.77 | 1.93 | 1.75 | 1.92 | 1.31 | 1.93 | 1.75 |
| 2016 | 0.31 | -2.04 | -2.22 | -2.25 | -3.00 | -2.04 | -2.22 |
| 2017 | 0.65 | 2.03 | 1.82 | 0.72 | -0.07 | 2.03 | 1.82 |
| 2018 | 0.51 | 1.32 | 1.12 | 0.70 | -0.05 | 1.32 | 1.12 |
| 2019 | -0.04 | -0.37 | -0.56 | -1.03 | -1.64 | -0.37 | -0.56 |
| 2020 | 0.46 | 0.52 | 0.39 | 0.03 | -0.34 | 0.52 | 0.39 |
| 2021 | 0.87 | 1.42 | 1.24 | 1.22 | 0.57 | 1.42 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: -87% of the gross P&L (16% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.96% against 1.78%).
- Against the market: long side 1.38% a year (Sharpe 0.73), short side 0.38% (Sharpe 0.23; positive = its names lagged the market); long share 79%. Raw: long 9.06%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.44% | 0.36 | 0.31 |
| mid | 53% | 0.94% | 0.65 | 0.32 |
| high | 22% | 0.40% | 0.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYBX@2004-01-02 | LIVN | 0.087% | 4.9% | 2409 |
| GME@2004-01-02 | GME | -0.080% | -4.5% | 2127 |
| SHOP@2015-05-21 | SHOP | 0.072% | 4.0% | 1407 |
| FIVN@2014-04-04 | FIVN | 0.067% | 3.8% | 1299 |
| STMP@2004-01-02 |  | 0.066% | 3.7% | 2332 |
| HUBS@2014-10-09 | HUBS | 0.061% | 3.4% | 1574 |
| BTE@2006-03-27 | BTE | 0.053% | 3.0% | 432 |
| VEEV@2013-10-16 | VEEV | 0.048% | 2.7% | 1826 |
| SGMS@2004-01-02 | SGMS | -0.046% | -2.6% | 2366 |
| DXCM@2005-04-14 | DXCM | 0.045% | 2.5% | 2366 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04239 | -15.2% | 0.6434% | 3.6% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.04974 | 11.0% | -0.5469% | -3.1% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.06357 | 7.6% | -0.4843% | -2.7% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.06068 | 7.3% | -0.4446% | -2.5% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.05944 | -6.8% | 0.4042% | 2.3% |  |
| 2012-06-07 | CYBX@2004-01-02 | CYBX | 0.08186 | 4.6% | 0.3765% | 2.1% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.06487 | 5.6% | 0.3616% | 2.0% |  |
| 2012-07-27 | OCZ@2010-04-23 | OCZ | -0.01143 | 30.1% | -0.3446% | -1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00197 | 171.6% | -0.3384% | -1.9% |  |
| 2012-06-25 | NAV@2004-01-02 | NAV | -0.05494 | -6.0% | 0.3314% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: -313% of the gross P&L (17% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.99% against 0.76%).
- Against the market: long side 1.10% a year (Sharpe 0.60), short side -0.36% (Sharpe -0.21; positive = its names lagged the market); long share 149%. Raw: long 8.78%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.04% | -0.03 | 0.30 |
| mid | 38% | 0.29% | 0.22 | 0.31 |
| high | 67% | 0.51% | 0.35 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.104% | -13.6% | 1662 |
| CYBX@2004-01-02 | LIVN | 0.069% | 9.0% | 1790 |
| TDSC@2004-01-02 | DDD | 0.065% | 8.6% | 1797 |
| BTE@2006-03-27 | BTE | 0.062% | 8.1% | 314 |
| CASY@2004-01-02 | CASY | 0.060% | 7.9% | 1852 |
| ACAT@2004-01-02 | ACAT | -0.057% | -7.5% | 910 |
| TITN@2007-12-06 | TITN | 0.057% | 7.5% | 756 |
| WOR@2004-01-02 | WOR | 0.053% | 7.0% | 1846 |
| ONCE@2015-01-30 | ONCE | -0.049% | -6.4% | 702 |
| TGH@2007-10-10 | TGH | -0.046% | -6.0% | 1874 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.02791 | 17.6% | -0.4920% | -6.5% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.06340 | 7.6% | -0.4830% | -6.4% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.02932 | -15.2% | 0.4450% | 5.9% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.07952 | -5.5% | 0.4399% | 5.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00351 | 120.1% | -0.4216% | -5.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00306 | 134.8% | -0.4120% | -5.4% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05374 | 7.3% | -0.3938% | -5.2% |  |
| 2012-06-13 | FNSR@2004-01-02 | FNSR | -0.05712 | -6.9% | 0.3937% | 5.2% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.05236 | 7.3% | 0.3829% | 5.0% |  |
| 2012-06-11 | THO@2004-01-02 | THO | 0.08174 | -4.7% | -0.3801% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.60 | 0.63 |

## Trials

Trials in this window, every evaluation counted: **58,242**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
