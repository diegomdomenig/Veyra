# r2_xs23_ea_surprise_x_cgo__xlt_o50

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; sign and rank from OW38's main score; own-scale SURP unless stated; held flat a .. a+50, rank sizing (no volatility scaling).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.79 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.85 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14% / 15% / 8% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.77 |
| IC t-stat (Newey-West, 10 lags) | 4.78 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 5.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / 0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.58 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.68 | 0.48 |
| residual Sharpe after momentum and reversal | 0.79 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.66 |
| rank IC x 100 | 0.34 | 0.50 |
| IC t-stat | 4.78 | 5.30 |
| P&L t-stat, gross, unsmoothed | 1.98 | 1.36 |
| Sharpe, gross, best-net half-life | 0.79 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.79 | **0.79** | 0.25 | -0.03 | 0.41 |
| unsmoothed (h0) | 0.68 | 0.62 | 0.19 | -0.03 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.17 | -0.00 | 0.05 | -0.03 | -0.05 | 0.56 | 0.06 | 0.29 | 0.14 | -0.36 | -0.31 | -0.14 | -0.19 | 0.30 | 0.44 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.68 | -0.33% | 1.27% | 10.0% |
| 2 | -0.10 | 0.54 | -0.16% | 0.83% | 6.6% |
| 5 | 0.05 | 0.55 | 0.08% | 0.60% | 4.7% |
| 10 | 0.18 | 0.58 | 0.30% | 0.46% | 3.7% |
| 20 | 0.32 | 0.66 | 0.56% | 0.38% | 3.0% |
| 40 | 0.46 | 0.76 | 0.82% | 0.32% | 2.6% |
| 60 | 0.50 | 0.79 | 0.90% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.32 | 0.30 | 0.30 | 0.28 | 0.28 | 0.26 | 0.25 | 0.25 | 0.23 | 0.23 | 0.21 | 0.21 | 0.20 | 0.19 | 0.19 | 0.20 | 0.19 | 0.19 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.05 | 0.03 | -0.38 | 1.09 | 0.27 | 0.03 | -0.38 |
| 2014 | 0.23 | 1.62 | 1.17 | 1.25 | -0.13 | 1.62 | 1.17 |
| 2015 | 0.63 | 2.43 | 2.15 | 3.08 | 2.12 | 2.43 | 2.15 |
| 2016 | 0.28 | -1.74 | -2.03 | -1.23 | -2.16 | -1.74 | -2.03 |
| 2017 | 0.46 | 1.60 | 1.28 | 1.07 | -0.04 | 1.60 | 1.28 |
| 2018 | 0.34 | 1.70 | 1.34 | 0.73 | -0.31 | 1.70 | 1.34 |
| 2019 | -0.13 | -1.14 | -1.48 | -1.57 | -2.59 | -1.14 | -1.48 |
| 2020 | 0.27 | 0.28 | 0.03 | 0.33 | -0.40 | 0.28 | 0.03 |
| 2021 | 0.78 | 3.08 | 2.82 | 1.86 | 1.10 | 3.08 | 2.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.79

- Top 1% of name-days: -14% of the gross P&L (15% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.48% against 1.41%).
- Against the market: long side 1.32% a year (Sharpe 1.31), short side 0.08% (Sharpe 0.06; positive = its names lagged the market); long share 95%. Raw: long 7.61%, short -6.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.37% | 0.44 | 0.26 |
| mid | 43% | 0.61% | 0.66 | 0.28 |
| high | 31% | 0.44% | 0.46 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.067% | 4.7% | 2078 |
| CLVS@2011-11-16 | CLVS | 0.050% | 3.6% | 1746 |
| ADM@2004-01-02 | ADM | -0.050% | -3.5% | 2159 |
| THO@2004-01-02 | THO | 0.049% | 3.5% | 2156 |
| MW@2004-01-02 | TLRD | 0.048% | 3.4% | 1585 |
| WAG@2004-01-02 | WBA | -0.047% | -3.3% | 2146 |
| PKE@2004-01-02 | PKE | -0.046% | -3.2% | 67 |
| SIG@2004-11-16 | SIG | 0.044% | 3.1% | 2038 |
| VEEV@2013-10-16 | VEEV | 0.043% | 3.1% | 1786 |
| IMMU@2004-01-02 |  | -0.042% | -3.0% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.07908 | -8.6% | -0.6774% | -4.8% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.09006 | 5.7% | 0.5127% | 3.6% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.03776 | -11.2% | 0.4227% | 3.0% |  |
| 2013-06-14 | PEGA@2004-01-02 | PEGA | 0.10390 | -3.5% | -0.3596% | -2.6% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | 0.06286 | 5.6% | 0.3518% | 2.5% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00426 | 82.2% | -0.3499% | -2.5% |  |
| 2013-06-13 | PEGA@2004-01-02 | PEGA | 0.12166 | 2.6% | 0.3173% | 2.3% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.10005 | 3.1% | 0.3061% | 2.2% |  |
| 2013-06-17 | PEGA@2004-01-02 | PEGA | 0.09191 | 3.2% | 0.2945% | 2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00153 | 168.1% | -0.2568% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: -44% of the gross P&L (17% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.33% against 1.15%).
- Against the market: long side 1.10% a year (Sharpe 0.88), short side 0.04% (Sharpe 0.02; positive = its names lagged the market); long share 97%. Raw: long 7.40%, short -6.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.01% | -0.01 | 0.26 |
| mid | 43% | 0.49% | 0.51 | 0.28 |
| high | 58% | 0.67% | 0.68 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.082% | -7.1% | 1470 |
| PKE@2004-01-02 | PKE | -0.066% | -5.7% | 52 |
| ACAT@2004-01-02 | ACAT | -0.063% | -5.5% | 709 |
| SONC@2004-01-02 |  | -0.055% | -4.8% | 1069 |
| BCEI@2011-12-15 |  | -0.055% | -4.8% | 962 |
| CLVS@2011-11-16 | CLVS | 0.054% | 4.7% | 1437 |
| SIG@2004-11-16 | SIG | 0.049% | 4.2% | 1618 |
| BOBE@2004-01-02 |  | 0.048% | 4.1% | 926 |
| AVII@2004-01-02 | SRPT | -0.046% | -4.0% | 1638 |
| TGH@2007-10-10 | TGH | -0.046% | -4.0% | 1670 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.10713 | 5.7% | 0.6099% | 5.3% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.06920 | -8.6% | -0.5928% | -5.1% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.04256 | -11.2% | 0.4765% | 4.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00334 | 134.8% | -0.4508% | -3.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00328 | 120.1% | -0.3940% | -3.4% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00431 | 82.2% | -0.3545% | -3.1% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | 0.06286 | 5.6% | 0.3518% | 3.1% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | -0.00810 | 41.7% | -0.3380% | -2.9% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.10005 | 3.1% | 0.3061% | 2.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00321 | 92.7% | -0.2973% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.38 | 0.67 |

## Trials

Trials in this window, every evaluation counted: **60,580**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
