# r2_xs23_ea_surprise_x_cgo__absint

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; pure interaction, linear form: |SURP| z(CGO) residualised on SURP, z(CGO) and |SURP| among the live release names; decayed over 60 sessions from a+1, truncated at a+50 (decision 12).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.14** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.00 / 0.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.04 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 198% / 19% / 80% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.66 |
| IC t-stat (Newey-West, 10 lags) | -2.10 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -1.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.16 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / -0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.14 | -0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.14 | -0.03 |
| residual Sharpe after momentum and reversal | 0.00 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | 0.05 |
| rank IC x 100 | -0.15 | -0.17 |
| IC t-stat | -2.10 | -2.05 |
| P&L t-stat, gross, unsmoothed | -0.51 | -0.11 |
| Sharpe, gross, best-net half-life | -0.20 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 | -0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.14 | **0.00** | -0.08 | -0.04 | 0.05 |
| unsmoothed (h0) | -0.14 | 0.00 | -0.08 | -0.04 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.01 | -0.07 | -0.00 | -0.04 | 0.00 | -0.22 | 0.00 | -0.23 | 0.03 | 0.12 | 0.15 | 0.08 | 0.16 | -0.07 | 0.09 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | -0.14 | -2.13% | 1.63% | 12.9% |
| 2 | -0.91 | -0.19 | -1.59% | 1.03% | 8.2% |
| 5 | -0.77 | -0.19 | -1.30% | 0.74% | 5.9% |
| 10 | -0.72 | -0.24 | -1.21% | 0.57% | 4.6% |
| 20 | -0.67 | -0.25 | -1.13% | 0.47% | 3.7% |
| 40 | -0.59 | -0.22 | -1.01% | 0.40% | 3.2% |
| 60 | -0.55 | -0.20 | -0.95% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.17 | -0.18 | -0.20 | -0.22 | -0.23 | -0.23 | -0.21 | -0.24 | -0.23 | -0.23 | -0.22 | -0.22 | -0.21 | -0.19 | -0.17 | -0.20 | -0.20 | -0.19 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | -0.64 | -1.20 | -0.64 | -1.20 | 0.18 | -0.07 |
| 2013 | -0.12 | 1.19 | -0.10 | 1.19 | -0.10 | 0.32 | -0.09 |
| 2014 | -0.06 | 0.00 | -1.36 | 0.00 | -1.36 | -0.66 | -1.11 |
| 2015 | -0.52 | 0.53 | -0.56 | 0.53 | -0.56 | -0.68 | -1.04 |
| 2016 | 0.41 | 1.55 | 0.42 | 1.55 | 0.42 | 1.19 | 0.78 |
| 2017 | 0.02 | -0.94 | -2.09 | -0.94 | -2.09 | -0.48 | -0.88 |
| 2018 | -0.35 | -0.32 | -1.60 | -0.32 | -1.60 | -0.86 | -1.28 |
| 2019 | -0.18 | 0.67 | -0.48 | 0.67 | -0.48 | 0.41 | 0.03 |
| 2020 | -0.48 | -1.21 | -1.96 | -1.21 | -1.96 | -1.78 | -2.09 |
| 2021 | -0.15 | -1.29 | -2.34 | -1.29 | -2.34 | 0.78 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.14

- Top 1% of name-days: 198% of the gross P&L (19% of the absolute contributions); top 10 names: 80%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.08% against -0.26%).
- Against the market: long side 0.34% a year (Sharpe 0.18), short side -0.61% (Sharpe -0.30; positive = its names lagged the market); long share -131%. Raw: long 8.04%, short -8.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -208% | 0.55% | 0.45 | 0.31 |
| mid | 196% | -0.51% | -0.45 | 0.32 |
| high | 112% | -0.29% | -0.26 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.109% | 41.7% | 1654 |
| GME@2004-01-02 | GME | -0.097% | 37.0% | 1577 |
| PBYI@2012-10-19 | PBYI | -0.086% | 32.9% | 1474 |
| UNT@2004-01-02 | UNT | 0.080% | -30.3% | 1342 |
| BTE@2006-03-27 | BTE | 0.073% | -27.7% | 305 |
| IMMU@2004-01-02 | IMMU | 0.072% | -27.5% | 597 |
| XRTX@2004-06-24 | XRTX | -0.071% | 27.1% | 350 |
| TGH@2007-10-10 | TGH | -0.070% | 26.5% | 1837 |
| CMN@2004-01-02 |  | -0.069% | 26.5% | 1745 |
| UNFI@2004-01-02 | UNFI | 0.069% | -26.1% | 1904 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.05301 | -15.2% | 0.8046% | -30.7% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.07312 | 11.0% | -0.8039% | 30.7% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.07044 | 7.6% | -0.5366% | 20.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00396 | 134.8% | -0.5339% | 20.4% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.07120 | 7.3% | -0.5217% | 19.9% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.07561 | -6.8% | 0.5142% | -19.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00275 | 170.8% | 0.4692% | -17.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00309 | 146.0% | -0.4514% | 17.2% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.08101 | -5.5% | 0.4482% | -17.1% |  |
| 2012-06-21 | CMN@2004-01-02 | CMN | -0.09739 | -4.6% | 0.4438% | -16.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.22 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **57,234**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
