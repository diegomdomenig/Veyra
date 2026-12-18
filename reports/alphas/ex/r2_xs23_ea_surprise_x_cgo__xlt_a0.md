# r2_xs23_ea_surprise_x_cgo__xlt_a0

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; sign and rank from OW38's main score; decayed over 60 sessions from a (entry at the release session), truncated at a+50.

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.61 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.76 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -23% / 16% / 23% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.41 |
| IC t-stat (Newey-West, 10 lags) | 4.06 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 4.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.76% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / 0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.52 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.49 | 0.33 |
| residual Sharpe after momentum and reversal | 0.61 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.62 |
| rank IC x 100 | 0.27 | 0.42 |
| IC t-stat | 4.06 | 4.74 |
| P&L t-stat, gross, unsmoothed | 1.46 | 0.93 |
| Sharpe, gross, best-net half-life | 0.68 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.68 | **0.61** | 0.26 | -0.02 | 0.36 |
| unsmoothed (h0) | 0.49 | 0.40 | 0.19 | -0.03 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.16 | -0.00 | 0.02 | -0.03 | -0.08 | 0.53 | 0.04 | 0.27 | 0.15 | -0.34 | -0.29 | -0.13 | -0.17 | 0.27 | 0.39 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.49 | -0.79% | 1.46% | 11.6% |
| 2 | -0.37 | 0.30 | -0.67% | 0.96% | 7.6% |
| 5 | -0.19 | 0.34 | -0.33% | 0.70% | 5.5% |
| 10 | -0.01 | 0.41 | -0.01% | 0.54% | 4.3% |
| 20 | 0.17 | 0.52 | 0.33% | 0.43% | 3.4% |
| 40 | 0.32 | 0.63 | 0.64% | 0.37% | 2.9% |
| 60 | 0.39 | 0.68 | 0.76% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.25 | 0.22 | 0.23 | 0.22 | 0.22 | 0.22 | 0.20 | 0.19 | 0.18 | 0.20 | 0.17 | 0.16 | 0.15 | 0.15 | 0.14 | 0.14 | 0.15 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | -0.06 | -0.28 | -0.24 | -0.74 | -0.06 | -0.28 |
| 2013 | 0.21 | 0.66 | 0.22 | 1.50 | 0.25 | 0.66 | 0.22 |
| 2014 | 0.19 | 1.49 | 1.06 | 1.51 | 0.11 | 1.49 | 1.06 |
| 2015 | 0.61 | 2.53 | 2.24 | 3.17 | 2.17 | 2.53 | 2.24 |
| 2016 | 0.16 | -1.96 | -2.26 | -1.37 | -2.41 | -1.96 | -2.26 |
| 2017 | 0.30 | 1.56 | 1.24 | 0.60 | -0.54 | 1.56 | 1.24 |
| 2018 | 0.32 | 1.60 | 1.26 | 0.49 | -0.57 | 1.60 | 1.26 |
| 2019 | -0.17 | -1.01 | -1.36 | -1.60 | -2.61 | -1.01 | -1.36 |
| 2020 | 0.23 | -0.00 | -0.25 | -0.43 | -1.14 | -0.00 | -0.25 |
| 2021 | 0.85 | 2.68 | 2.42 | 2.12 | 1.31 | 2.68 | 2.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.68

- Top 1% of name-days: -23% of the gross P&L (16% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.44% against 1.33%).
- Against the market: long side 0.99% a year (Sharpe 0.89), short side 0.33% (Sharpe 0.24; positive = its names lagged the market); long share 75%. Raw: long 8.65%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.39% | 0.39 | 0.31 |
| mid | 51% | 0.68% | 0.67 | 0.31 |
| high | 20% | 0.27% | 0.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.070% | 5.2% | 2332 |
| CLVS@2011-11-16 | CLVS | 0.054% | 4.1% | 1913 |
| CYBX@2004-01-02 | LIVN | 0.053% | 4.0% | 2409 |
| JOYG@2004-01-02 |  | -0.053% | -4.0% | 1232 |
| BTE@2006-03-27 | BTE | 0.050% | 3.7% | 432 |
| OXM@2004-01-02 | OXM | 0.049% | 3.7% | 2409 |
| STRP@2013-08-01 |  | -0.048% | -3.6% | 565 |
| SIG@2004-11-16 | SIG | 0.047% | 3.6% | 2354 |
| RLGY@2012-10-11 | RLGY | 0.044% | 3.3% | 1722 |
| VEEV@2013-10-16 | VEEV | 0.044% | 3.3% | 1826 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04496 | -15.2% | 0.6825% | 5.1% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.05565 | 11.0% | -0.6118% | -4.6% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.07501 | 7.6% | -0.5714% | -4.3% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.07338 | 7.3% | -0.5377% | -4.0% |  |
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.02876 | 17.6% | -0.5070% | -3.8% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.07002 | -6.8% | 0.4762% | 3.6% |  |
| 2012-06-25 | NAV@2004-01-02 | NAV | -0.06404 | -6.0% | 0.3863% | 2.9% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.06791 | -5.5% | 0.3757% | 2.8% |  |
| 2012-06-07 | OXM@2004-01-02 | OXM | -0.18135 | -2.0% | 0.3687% | 2.8% |  |
| 2012-06-19 | GIII@2004-01-02 | GIII | 0.05926 | 6.1% | 0.3638% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: -64% of the gross P&L (18% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.06% against 0.91%).
- Against the market: long side 0.95% a year (Sharpe 0.70), short side -0.05% (Sharpe -0.03; positive = its names lagged the market); long share 106%. Raw: long 8.62%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.04% | 0.03 | 0.31 |
| mid | 42% | 0.39% | 0.37 | 0.31 |
| high | 54% | 0.49% | 0.43 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | 0.073% | 8.0% | 1552 |
| GME@2004-01-02 | GME | -0.062% | -6.8% | 1662 |
| TITN@2007-12-06 | TITN | 0.061% | 6.7% | 756 |
| BCEI@2011-12-15 |  | -0.057% | -6.3% | 1151 |
| FNSR@2004-01-02 |  | 0.057% | 6.2% | 1497 |
| ACAT@2004-01-02 | ACAT | -0.056% | -6.2% | 910 |
| JOYG@2004-01-02 |  | -0.056% | -6.1% | 1006 |
| LEAP@2005-06-29 | LEAP | -0.050% | -5.5% | 304 |
| AVII@2004-01-02 | SRPT | -0.049% | -5.4% | 1798 |
| BTE@2006-03-27 | BTE | 0.048% | 5.3% | 314 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.04730 | 17.6% | -0.8337% | -9.2% |  |
| 2012-06-13 | FNSR@2004-01-02 | FNSR | -0.08493 | -6.9% | 0.5853% | 6.4% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.07480 | 7.6% | -0.5698% | -6.3% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.09818 | -5.5% | 0.5432% | 6.0% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.06681 | 7.3% | -0.4895% | -5.4% |  |
| 2012-06-18 | FNSR@2004-01-02 | FNSR | -0.07742 | 5.7% | -0.4408% | -4.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00292 | 146.0% | 0.4271% | 4.7% |  |
| 2012-06-13 | NAV@2004-01-02 | NAV | -0.09000 | -4.5% | 0.4044% | 4.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00337 | 120.1% | -0.4043% | -4.4% |  |
| 2012-06-11 | THO@2004-01-02 | THO | 0.08484 | -4.7% | -0.3946% | -4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.40 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **59,558**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
