# r2_xs23_ea_surprise_x_cgo__d21

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; catalogue score decayed over 21 sessions from a+1 (short hold).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | -0.38 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.49 / -0.62 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.63 / -0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -75% / 17% / 13% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.28 |
| IC t-stat (Newey-West, 10 lags) | 3.62 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 2.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 1.20% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.63% / 0.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.37 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.38 | -0.40 |
| residual Sharpe after momentum and reversal | 0.49 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.43 |
| rank IC x 100 | 0.23 | 0.28 |
| IC t-stat | 3.62 | 3.55 |
| P&L t-stat, gross, unsmoothed | -1.22 | -1.26 |
| Sharpe, gross, best-net half-life | 0.57 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.49** | 0.60 | -0.01 | 0.70 |
| unsmoothed (h0) | -0.38 | -0.62 | 0.42 | -0.05 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.18 | 0.13 | 0.04 | -0.04 | 0.00 | 0.77 | 0.01 | 0.45 | 0.15 | -0.40 | -0.38 | -0.25 | -0.28 | 0.35 | 0.72 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.41 | -0.38 | -5.26% | 3.61% | 28.6% |
| 2 | -0.84 | -0.11 | -2.80% | 2.19% | 17.4% |
| 5 | -0.39 | 0.16 | -1.15% | 1.38% | 11.0% |
| 10 | -0.09 | 0.30 | -0.25% | 0.87% | 6.9% |
| 20 | 0.13 | 0.41 | 0.40% | 0.60% | 4.8% |
| 40 | 0.30 | 0.52 | 0.95% | 0.46% | 3.7% |
| 60 | 0.37 | 0.57 | 1.20% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.22 | 0.24 | 0.22 | 0.24 | 0.24 | 0.22 | 0.23 | 0.20 | 0.22 | 0.23 | 0.21 | 0.21 | 0.20 | 0.20 | 0.19 | 0.13 | 0.13 | 0.06 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -0.44 | -0.66 | -0.71 | -1.35 | -0.44 | -0.66 |
| 2013 | -0.01 | 0.62 | 0.25 | -0.55 | -1.84 | 0.62 | 0.25 |
| 2014 | 0.38 | 1.77 | 1.39 | 0.56 | -0.76 | 1.77 | 1.39 |
| 2015 | 0.33 | 1.80 | 1.61 | 0.46 | -0.72 | 1.80 | 1.61 |
| 2016 | 0.23 | -1.96 | -2.18 | -2.91 | -4.01 | -1.96 | -2.18 |
| 2017 | 0.56 | 2.00 | 1.75 | 1.68 | 0.36 | 2.00 | 1.75 |
| 2018 | 0.37 | 1.45 | 1.22 | 0.85 | -0.58 | 1.45 | 1.22 |
| 2019 | 0.06 | -0.41 | -0.61 | -1.46 | -2.51 | -0.41 | -0.61 |
| 2020 | 0.10 | 0.51 | 0.38 | -1.38 | -2.06 | 0.51 | 0.38 |
| 2021 | 0.35 | 1.46 | 1.26 | 1.04 | -0.08 | 1.46 | 1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: -75% of the gross P&L (17% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 2.02% against 1.85%).
- Against the market: long side 1.63% a year (Sharpe 0.82), short side 0.19% (Sharpe 0.12; positive = its names lagged the market); long share 89%. Raw: long 9.33%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.34% | 0.26 | 0.31 |
| mid | 56% | 1.03% | 0.69 | 0.32 |
| high | 26% | 0.49% | 0.32 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FIVN@2014-04-04 | FIVN | 0.070% | 3.8% | 1298 |
| GME@2004-01-02 | GME | -0.066% | -3.5% | 2099 |
| SHOP@2015-05-21 | SHOP | 0.065% | 3.5% | 1407 |
| CYBX@2004-01-02 | LIVN | 0.064% | 3.4% | 2408 |
| STMP@2004-01-02 |  | 0.062% | 3.4% | 2331 |
| HUBS@2014-10-09 | HUBS | 0.062% | 3.3% | 1548 |
| OCZ@2010-04-23 | OCZ | -0.055% | -3.0% | 56 |
| SGMS@2004-01-02 | SGMS | -0.053% | -2.9% | 2365 |
| BTE@2006-03-27 | BTE | 0.049% | 2.7% | 429 |
| NVDA@2004-01-02 | NVDA | 0.048% | 2.6% | 2362 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04585 | -15.2% | 0.6960% | 3.8% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.05790 | 11.0% | -0.6365% | -3.4% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.06964 | 7.6% | -0.5305% | -2.9% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.07021 | 7.3% | -0.5145% | -2.8% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.06637 | -6.8% | 0.4513% | 2.4% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.07625 | 5.6% | 0.4250% | 2.3% |  |
| 2012-07-27 | OCZ@2010-04-23 | OCZ | -0.01322 | 30.1% | -0.3984% | -2.2% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.01648 | 23.0% | -0.3795% | -2.1% |  |
| 2012-06-25 | NAV@2004-01-02 | NAV | -0.06160 | -6.0% | 0.3716% | 2.0% |  |
| 2012-07-03 | NAV@2004-01-02 | NAV | -0.05066 | 7.2% | -0.3646% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.38

- Top 1% of name-days: 179% of the gross P&L (26% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -1.26% against -1.42%).
- Against the market: long side -0.04% a year (Sharpe -0.01), short side -1.37% (Sharpe -0.44; positive = its names lagged the market); long share 3%. Raw: long 7.65%, short -9.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | -0.89% | -0.41 | 0.29 |
| mid | 9% | -0.12% | -0.06 | 0.30 |
| high | 28% | -0.40% | -0.19 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGH@2017-05-24 | SGH | -0.301% | 21.3% | 294 |
| MW@2004-01-02 | TLRD | -0.239% | 16.9% | 596 |
| BE@2018-07-25 | BE | -0.183% | 12.9% | 188 |
| AA@2004-01-02 | HWM | 0.156% | -11.0% | 776 |
| PRGS@2004-01-02 | PRGS | 0.150% | -10.6% | 756 |
| VRNT@2004-01-02 | VRNT | -0.146% | 10.3% | 795 |
| COUP@2016-10-06 | COUP | 0.142% | -10.0% | 356 |
| SPWH@2014-04-17 | SPWH | 0.139% | -9.8% | 161 |
| AZZ@2004-01-02 | AZZ | -0.137% | 9.7% | 735 |
| REVG@2017-01-27 | REVG | -0.135% | 9.6% | 186 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.02140 | 81.1% | -1.7347% | 12.3% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.04706 | 27.8% | -1.3073% | 9.2% |  |
| 2014-09-29 | TIBX@2004-01-02 | TIBX | -0.05862 | 21.2% | -1.2438% | 8.8% |  |
| 2019-12-27 | MIK@2014-06-27 | MIK | -0.03310 | 32.9% | -1.0888% | 7.7% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.04044 | 24.8% | -1.0035% | 7.1% |  |
| 2020-04-14 | BE@2018-07-25 | BE | -0.04129 | 22.9% | -0.9453% | 6.7% |  |
| 2020-04-07 | TPNL@2018-08-10 | PAYS | -0.03848 | 22.2% | -0.8552% | 6.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00564 | 151.2% | 0.8529% | -6.0% |  |
| 2020-07-15 | AZZ@2004-01-02 | AZZ | -0.11679 | 7.2% | -0.8454% | 6.0% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.03560 | 23.0% | -0.8197% | 5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.45 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **58,172**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
