# r2_xs23_ea_surprise_x_cgo__xlt

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; sign and rank from OW38's main score (CGO residualised on every price path) in place of the raw CGO; decayed over 60 sessions from a+1, truncated at a+50 (decision 12).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.61 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.75 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -23% / 16% / 10% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 3.62 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 3.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / 0.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.53 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.26 | 0.20 |
| residual Sharpe after momentum and reversal | 0.61 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.63 |
| rank IC x 100 | 0.25 | 0.40 |
| IC t-stat | 3.62 | 4.43 |
| P&L t-stat, gross, unsmoothed | 0.79 | 0.57 |
| Sharpe, gross, best-net half-life | 0.68 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.68 | **0.61** | 0.26 | -0.02 | 0.36 |
| unsmoothed (h0) | 0.26 | 0.14 | 0.19 | -0.02 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.16 | -0.00 | 0.02 | -0.03 | -0.08 | 0.53 | 0.04 | 0.27 | 0.14 | -0.34 | -0.29 | -0.13 | -0.17 | 0.27 | 0.39 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.26 | -1.27% | 1.51% | 12.0% |
| 2 | -0.46 | 0.22 | -0.83% | 0.99% | 7.8% |
| 5 | -0.21 | 0.31 | -0.39% | 0.71% | 5.6% |
| 10 | -0.02 | 0.40 | -0.04% | 0.54% | 4.3% |
| 20 | 0.16 | 0.52 | 0.32% | 0.44% | 3.5% |
| 40 | 0.32 | 0.63 | 0.63% | 0.37% | 2.9% |
| 60 | 0.38 | 0.68 | 0.75% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.24 | 0.24 | 0.23 | 0.21 | 0.22 | 0.21 | 0.19 | 0.19 | 0.22 | 0.18 | 0.15 | 0.15 | 0.15 | 0.14 | 0.14 | 0.13 | 0.15 | 0.15 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.35 | -0.09 | -0.30 | -0.57 | -1.08 | -0.09 | -0.30 |
| 2013 | 0.19 | 0.65 | 0.21 | 0.57 | -0.73 | 0.65 | 0.21 |
| 2014 | 0.18 | 1.47 | 1.04 | 0.53 | -0.94 | 1.47 | 1.04 |
| 2015 | 0.55 | 2.52 | 2.24 | 2.68 | 1.63 | 2.52 | 2.24 |
| 2016 | 0.11 | -1.96 | -2.26 | -1.94 | -3.04 | -1.96 | -2.26 |
| 2017 | 0.29 | 1.52 | 1.20 | 0.22 | -0.97 | 1.52 | 1.20 |
| 2018 | 0.30 | 1.62 | 1.27 | 0.28 | -0.84 | 1.62 | 1.27 |
| 2019 | -0.11 | -1.00 | -1.35 | -1.29 | -2.34 | -1.00 | -1.35 |
| 2020 | 0.22 | 0.03 | -0.22 | 0.17 | -0.60 | 0.03 | -0.22 |
| 2021 | 0.84 | 2.68 | 2.42 | 1.94 | 1.10 | 2.68 | 2.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.68

- Top 1% of name-days: -23% of the gross P&L (16% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.44% against 1.33%).
- Against the market: long side 0.96% a year (Sharpe 0.87), short side 0.34% (Sharpe 0.25; positive = its names lagged the market); long share 74%. Raw: long 8.65%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.32% | 0.32 | 0.31 |
| mid | 53% | 0.71% | 0.70 | 0.31 |
| high | 23% | 0.30% | 0.28 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.070% | 5.3% | 2331 |
| CLVS@2011-11-16 | CLVS | 0.054% | 4.1% | 1913 |
| BTE@2006-03-27 | BTE | 0.050% | 3.8% | 431 |
| SIG@2004-11-16 | SIG | 0.048% | 3.6% | 2353 |
| STRP@2013-08-01 |  | -0.047% | -3.5% | 565 |
| RLGY@2012-10-11 | RLGY | 0.044% | 3.3% | 1722 |
| VEEV@2013-10-16 | VEEV | 0.044% | 3.3% | 1826 |
| JOYG@2004-01-02 |  | -0.043% | -3.3% | 1231 |
| IMMU@2004-01-02 |  | -0.043% | -3.3% | 926 |
| ACAD@2004-05-27 | ACAD | -0.042% | -3.1% | 2217 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04729 | -15.2% | 0.7179% | 5.4% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.05881 | 11.0% | -0.6465% | -4.9% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.07614 | 7.6% | -0.5800% | -4.4% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.07576 | 7.3% | -0.5551% | -4.2% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.07298 | -6.8% | 0.4963% | 3.7% |  |
| 2012-06-11 | OXM@2004-01-02 | OXM | -0.12920 | -3.2% | 0.4106% | 3.1% |  |
| 2012-06-25 | NAV@2004-01-02 | NAV | -0.06668 | -6.0% | 0.4022% | 3.0% |  |
| 2012-06-11 | JOYG@2004-01-02 | JOY | 0.07884 | -4.9% | -0.3879% | -2.9% |  |
| 2012-06-11 | GIII@2004-01-02 | GIII | 0.11834 | -3.3% | -0.3846% | -2.9% |  |
| 2012-06-19 | GIII@2004-01-02 | GIII | 0.06181 | 6.1% | 0.3794% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: -176% of the gross P&L (18% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.64% against 0.48%).
- Against the market: long side 0.64% a year (Sharpe 0.47), short side -0.18% (Sharpe -0.12; positive = its names lagged the market); long share 139%. Raw: long 8.34%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -45% | -0.21% | -0.22 | 0.31 |
| mid | 103% | 0.49% | 0.46 | 0.31 |
| high | 42% | 0.20% | 0.19 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | 0.077% | 16.1% | 1523 |
| GME@2004-01-02 | GME | -0.055% | -11.5% | 1628 |
| AVII@2004-01-02 | SRPT | -0.055% | -11.5% | 1762 |
| LEAP@2005-06-29 | LEAP | -0.055% | -11.4% | 298 |
| TITN@2007-12-06 | TITN | 0.054% | 11.2% | 740 |
| RAD@2004-01-02 | RAD | 0.050% | 10.5% | 1159 |
| BCEI@2011-12-15 |  | -0.050% | -10.5% | 1127 |
| JOYG@2004-01-02 |  | -0.049% | -10.1% | 986 |
| NAV@2004-01-02 |  | 0.048% | 10.0% | 1835 |
| BTE@2006-03-27 | BTE | 0.046% | 9.6% | 306 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.09227 | 7.3% | -0.6761% | -14.1% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.07505 | 7.6% | -0.5717% | -11.9% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.09812 | -5.5% | 0.5428% | 11.3% |  |
| 2012-06-18 | FNSR@2004-01-02 | FNSR | -0.07736 | 5.7% | -0.4405% | -9.2% |  |
| 2012-06-13 | NAV@2004-01-02 | NAV | -0.09616 | -4.5% | 0.4321% | 9.0% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.03926 | 11.0% | -0.4316% | -9.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00295 | 146.0% | 0.4302% | 9.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00348 | 120.1% | -0.4184% | -8.7% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.05780 | -6.8% | 0.3931% | 8.2% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.02540 | -15.2% | 0.3856% | 8.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.41 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **57,738**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
