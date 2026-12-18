# r2_xs23_ea_surprise_x_cgo__own

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; SURP over the components with their own scale only (EA5's lever); decayed over 60 sessions from a+1, truncated at a+50 (decision 12).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.47 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.62 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -86% / 15% / 13% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.60 |
| IC t-stat (Newey-West, 10 lags) | 4.37 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0052 / 4.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 1.19% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.56% / 0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.35 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.23 | 0.10 |
| residual Sharpe after momentum and reversal | 0.47 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.42 |
| rank IC x 100 | 0.41 | 0.60 |
| IC t-stat | 4.37 | 4.92 |
| P&L t-stat, gross, unsmoothed | 0.69 | 0.31 |
| Sharpe, gross, best-net half-life | 0.56 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.47** | 0.56 | -0.01 | 0.69 |
| unsmoothed (h0) | 0.23 | -0.07 | 0.46 | -0.03 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.17 | 0.12 | 0.07 | -0.05 | 0.02 | 0.77 | 0.01 | 0.47 | 0.13 | -0.40 | -0.38 | -0.25 | -0.28 | 0.38 | 0.72 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.23 | -1.00% | 1.38% | 11.0% |
| 2 | -0.17 | 0.26 | -0.44% | 0.90% | 7.2% |
| 5 | -0.00 | 0.32 | -0.01% | 0.65% | 5.2% |
| 10 | 0.11 | 0.37 | 0.30% | 0.49% | 3.9% |
| 20 | 0.22 | 0.43 | 0.63% | 0.40% | 3.1% |
| 40 | 0.33 | 0.51 | 1.01% | 0.33% | 2.7% |
| 60 | 0.39 | 0.56 | 1.19% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.41 | 0.40 | 0.38 | 0.38 | 0.38 | 0.37 | 0.35 | 0.34 | 0.35 | 0.34 | 0.33 | 0.33 | 0.31 | 0.32 | 0.33 | 0.33 | 0.35 | 0.35 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.10 | -0.68 | -1.03 | 0.43 | -0.36 | -0.68 | -1.03 |
| 2014 | 0.21 | 1.49 | 1.13 | 0.23 | -0.99 | 1.49 | 1.13 |
| 2015 | 0.73 | 1.88 | 1.71 | 1.43 | 0.81 | 1.88 | 1.71 |
| 2016 | 0.23 | -1.81 | -2.00 | -2.29 | -3.07 | -1.81 | -2.00 |
| 2017 | 0.60 | 1.89 | 1.69 | 0.68 | -0.14 | 1.89 | 1.69 |
| 2018 | 0.48 | 1.23 | 1.03 | 0.95 | 0.15 | 1.23 | 1.03 |
| 2019 | 0.04 | -0.56 | -0.74 | -0.84 | -1.46 | -0.56 | -0.74 |
| 2020 | 0.50 | 0.65 | 0.53 | 0.33 | -0.07 | 0.65 | 0.53 |
| 2021 | 0.82 | 1.61 | 1.43 | 1.23 | 0.53 | 1.61 | 1.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: -86% of the gross P&L (15% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.88% against 1.72%).
- Against the market: long side 1.56% a year (Sharpe 0.87), short side 0.14% (Sharpe 0.09; positive = its names lagged the market); long share 92%. Raw: long 7.80%, short -6.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.53% | 0.48 | 0.27 |
| mid | 41% | 0.70% | 0.52 | 0.28 |
| high | 29% | 0.49% | 0.32 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.082% | -4.8% | 1872 |
| FIVN@2014-04-04 | FIVN | 0.071% | 4.1% | 1298 |
| STMP@2004-01-02 |  | 0.065% | 3.8% | 2077 |
| HUBS@2014-10-09 | HUBS | 0.065% | 3.8% | 1548 |
| SHOP@2015-05-21 | SHOP | 0.061% | 3.6% | 1175 |
| MW@2004-01-02 | TLRD | 0.059% | 3.5% | 1584 |
| TTWO@2004-01-02 | TTWO | -0.058% | -3.4% | 2158 |
| ADM@2004-01-02 | ADM | -0.054% | -3.2% | 2158 |
| VEEV@2013-10-16 | VEEV | 0.050% | 2.9% | 1785 |
| NVDA@2004-01-02 | NVDA | 0.046% | 2.7% | 2113 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.09281 | -8.6% | -0.7950% | -4.6% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.10514 | 5.7% | 0.5985% | 3.5% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.04531 | -11.2% | 0.5073% | 3.0% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00404 | 82.2% | -0.3320% | -1.9% |  |
| 2013-06-11 | MFRM@2011-11-18 | MFRM | -0.05335 | -5.4% | 0.2886% | 1.7% |  |
| 2013-06-27 | MW@2004-01-02 | MW | 0.10301 | 2.6% | 0.2656% | 1.5% |  |
| 2013-06-10 | TTWO@2004-01-02 | TTWO | 0.09246 | -2.6% | -0.2396% | -1.4% |  |
| 2013-06-20 | COO@2004-01-02 | COO | 0.08055 | -2.8% | -0.2295% | -1.3% |  |
| 2013-06-25 | ZQK@2004-01-02 | ZQK | -0.04015 | 5.7% | -0.2288% | -1.3% |  |
| 2013-06-25 | NAV@2004-01-02 | NAV | -0.04585 | 5.0% | -0.2273% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: -374% of the gross P&L (16% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.83% against 0.59%).
- Against the market: long side 0.97% a year (Sharpe 0.56), short side -0.40% (Sharpe -0.25; positive = its names lagged the market); long share 171%. Raw: long 7.22%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.08% | 0.07 | 0.26 |
| mid | 34% | 0.20% | 0.16 | 0.28 |
| high | 53% | 0.31% | 0.22 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.124% | -20.9% | 1440 |
| TTWO@2004-01-02 | TTWO | -0.070% | -11.8% | 1671 |
| NAV@2004-01-02 |  | 0.062% | 10.4% | 1635 |
| PKE@2004-01-02 | PKE | -0.060% | -10.1% | 50 |
| TDSC@2004-01-02 | DDD | 0.058% | 9.8% | 1566 |
| ATU@2004-01-02 | EPAC | -0.052% | -8.7% | 1506 |
| BOBE@2004-01-02 |  | 0.049% | 8.3% | 907 |
| AVII@2004-01-02 | SRPT | -0.048% | -8.1% | 1605 |
| ACAT@2004-01-02 | ACAT | -0.048% | -8.1% | 695 |
| BE@2018-07-25 | BE | -0.047% | -8.0% | 375 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.12448 | 5.7% | 0.7087% | 12.0% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.08048 | -8.6% | -0.6894% | -11.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00419 | 134.8% | -0.5648% | -9.5% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.04740 | -11.2% | 0.5307% | 9.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00367 | 120.1% | -0.4403% | -7.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00398 | 92.7% | -0.3687% | -6.2% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00421 | 82.2% | -0.3464% | -5.8% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.14221 | -2.2% | -0.3148% | -5.3% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | -0.00657 | 41.7% | -0.2742% | -4.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00157 | 168.1% | -0.2641% | -4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.56 | 0.66 |

## Trials

Trials in this window, every evaluation counted: **58,298**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
