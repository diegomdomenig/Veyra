# r2_xs23_ea_surprise_x_cgo__xlt_a0_d21

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; sign and rank from OW38's main score; decayed over 21 sessions from a (short hold).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.65** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.57 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.71 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -37% / 17% / 12% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.50 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.51 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.06 | -0.02 |
| residual Sharpe after momentum and reversal | 0.57 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.60 |
| rank IC x 100 | 0.14 | 0.21 |
| IC t-stat | 2.50 | 3.24 |
| P&L t-stat, gross, unsmoothed | -0.19 | -0.06 |
| Sharpe, gross, best-net half-life | 0.65 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.65 | **0.57** | 0.26 | -0.02 | 0.36 |
| unsmoothed (h0) | -0.06 | -0.12 | 0.18 | -0.04 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.16 | 0.03 | 0.03 | -0.02 | -0.07 | 0.53 | 0.03 | 0.27 | 0.14 | -0.34 | -0.29 | -0.15 | -0.18 | 0.26 | 0.38 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.14 | -0.06 | -4.04% | 3.58% | 28.4% |
| 2 | -1.04 | -0.19 | -2.97% | 2.18% | 17.3% |
| 5 | -0.67 | 0.06 | -1.49% | 1.37% | 10.9% |
| 10 | -0.29 | 0.28 | -0.56% | 0.87% | 6.9% |
| 20 | 0.01 | 0.45 | 0.03% | 0.60% | 4.7% |
| 40 | 0.24 | 0.60 | 0.48% | 0.46% | 3.6% |
| 60 | 0.33 | 0.65 | 0.65% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.09 | 0.09 | 0.11 | 0.11 | 0.12 | 0.13 | 0.13 | 0.11 | 0.09 | 0.14 | 0.13 | 0.13 | 0.13 | 0.12 | 0.11 | 0.13 | 0.08 | 0.09 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 0.11 | -0.13 | -0.22 | -0.90 | 0.11 | -0.13 |
| 2013 | -0.04 | 0.35 | -0.12 | 0.17 | -1.05 | 0.35 | -0.12 |
| 2014 | 0.21 | 1.37 | 0.89 | 0.97 | -0.52 | 1.37 | 0.89 |
| 2015 | 0.33 | 2.41 | 2.09 | 1.50 | 0.33 | 2.41 | 2.09 |
| 2016 | 0.19 | -1.89 | -2.23 | -1.97 | -2.88 | -1.89 | -2.23 |
| 2017 | 0.22 | 1.87 | 1.50 | 2.24 | 0.86 | 1.87 | 1.50 |
| 2018 | 0.14 | 1.48 | 1.11 | 0.79 | -0.63 | 1.48 | 1.11 |
| 2019 | -0.08 | -1.05 | -1.41 | -2.18 | -3.36 | -1.05 | -1.41 |
| 2020 | 0.02 | -0.03 | -0.29 | -1.66 | -2.53 | -0.03 | -0.29 |
| 2021 | 0.43 | 2.51 | 2.23 | 1.52 | 0.42 | 2.51 | 2.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.65

- Top 1% of name-days: -37% of the gross P&L (17% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.38% against 1.29%).
- Against the market: long side 1.13% a year (Sharpe 0.98), short side 0.14% (Sharpe 0.10; positive = its names lagged the market); long share 89%. Raw: long 8.80%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.31% | 0.30 | 0.32 |
| mid | 53% | 0.68% | 0.66 | 0.32 |
| high | 23% | 0.30% | 0.28 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.064% | 5.0% | 2332 |
| CYBX@2004-01-02 | LIVN | 0.063% | 4.9% | 2409 |
| CLVS@2011-11-16 | CLVS | 0.063% | 4.9% | 1891 |
| OXM@2004-01-02 | OXM | 0.054% | 4.2% | 2409 |
| SIG@2004-11-16 | SIG | 0.050% | 3.9% | 2354 |
| ACAD@2004-05-27 | ACAD | -0.050% | -3.8% | 2218 |
| JOYG@2004-01-02 |  | -0.048% | -3.7% | 1232 |
| IMMU@2004-01-02 |  | -0.046% | -3.6% | 926 |
| TITN@2007-12-06 | TITN | 0.046% | 3.5% | 1043 |
| BCEI@2011-12-15 |  | -0.045% | -3.5% | 1519 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04720 | -15.2% | 0.7164% | 5.5% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.06314 | 11.0% | -0.6941% | -5.4% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.08423 | 7.6% | -0.6416% | -5.0% |  |
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.03611 | 17.6% | -0.6366% | -4.9% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.08355 | 7.3% | -0.6122% | -4.7% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.07795 | -6.8% | 0.5301% | 4.1% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.08003 | -5.5% | 0.4427% | 3.4% |  |
| 2012-06-25 | NAV@2004-01-02 | NAV | -0.07174 | -6.0% | 0.4328% | 3.4% |  |
| 2012-06-07 | OXM@2004-01-02 | OXM | -0.21222 | -2.0% | 0.4314% | 3.3% |  |
| 2012-07-03 | NAV@2004-01-02 | NAV | -0.05462 | 7.2% | -0.3932% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 499% of the gross P&L (27% of the absolute contributions); top 10 names: 155%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.14% against -0.21%).
- Against the market: long side 0.71% a year (Sharpe 0.24), short side -0.93% (Sharpe -0.29; positive = its names lagged the market); long share -330%. Raw: long 8.39%, short -8.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | -0.12% | -0.06 | 0.30 |
| mid | -116% | 0.25% | 0.11 | 0.30 |
| high | 157% | -0.34% | -0.16 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGH@2017-05-24 | SGH | -0.223% | 104.7% | 294 |
| STZ@2004-01-02 | STZ | 0.200% | -93.9% | 724 |
| FRED@2004-01-02 | FRED | -0.183% | 85.8% | 436 |
| APOL@2004-01-02 |  | -0.176% | 82.4% | 334 |
| KMX@2004-01-02 | KMX | 0.161% | -75.3% | 598 |
| SCHN@2004-01-02 | SCHN | 0.159% | -74.6% | 789 |
| RIMM@2004-01-02 | BB | -0.147% | 69.0% | 597 |
| WOR@2004-01-02 | WOR | 0.143% | -67.0% | 701 |
| ATU@2004-01-02 | EPAC | -0.137% | 64.0% | 670 |
| ZONA@2004-01-02 | RPRX | -0.128% | 60.0% | 189 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.02549 | 81.1% | -2.0670% | 96.9% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.05101 | 27.8% | -1.4171% | 66.5% |  |
| 2016-01-12 | APOL@2004-01-02 | APOL | -0.08794 | 15.8% | -1.3922% | 65.3% |  |
| 2019-12-27 | MIK@2014-06-27 | MIK | -0.03604 | 32.9% | -1.1852% | 55.6% |  |
| 2019-12-30 | RAD@2004-01-02 | RAD | 0.05246 | -21.2% | -1.1138% | 52.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00720 | 146.0% | 1.0506% | -49.3% |  |
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.05779 | 17.6% | -1.0187% | 47.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.01284 | 76.3% | -0.9805% | 46.0% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.01231 | 71.9% | 0.8853% | -41.5% |  |
| 2014-09-29 | TIBX@2004-01-02 | TIBX | -0.03871 | 21.2% | -0.8215% | 38.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.22 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **59,614**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
