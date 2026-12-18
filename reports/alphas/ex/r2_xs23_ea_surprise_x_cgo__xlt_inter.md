# r2_xs23_ea_surprise_x_cgo__xlt_inter

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; pure interaction with the clean CGO: SURP m (1 + 2 |rk|) residualised on SURP and the OW38 main score among the live release names; decayed over 60 sessions from a+1, truncated at a+50 (decision 12).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.04** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.05 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.05 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 83% / 16% / 245% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.81 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.41 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / -0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.06 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.13 | -0.11 |
| residual Sharpe after momentum and reversal | 0.05 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | 0.09 |
| rank IC x 100 | 0.08 | 0.11 |
| IC t-stat | 1.81 | 2.36 |
| P&L t-stat, gross, unsmoothed | -0.41 | -0.35 |
| Sharpe, gross, best-net half-life | 0.04 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.38 |
| best-net half-life | 40 | 40 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.04 | **0.05** | -0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | -0.13 | -0.11 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.02 | -0.04 | 0.01 | -0.09 | -0.03 | -0.01 | 0.04 | -0.06 | -0.04 | -0.04 | 0.04 | -0.01 | 0.03 | 0.03 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.33 | -0.13 | -1.97% | 1.54% | 12.2% |
| 2 | -1.07 | -0.20 | -1.51% | 0.99% | 7.8% |
| 5 | -0.90 | -0.19 | -1.20% | 0.71% | 5.7% |
| 10 | -0.71 | -0.11 | -0.94% | 0.55% | 4.4% |
| 20 | -0.54 | -0.03 | -0.72% | 0.45% | 3.5% |
| 40 | -0.43 | 0.04 | -0.57% | 0.38% | 3.0% |
| 60 | -0.43 | 0.01 | -0.57% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.06 | 0.05 | 0.07 | 0.04 | 0.05 | 0.04 | 0.03 | 0.03 | 0.06 | 0.02 | 0.03 | 0.03 | 0.04 | 0.02 | 0.03 | 0.01 | -0.01 | -0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 0.15 | -0.16 | -0.21 | -0.92 | 0.15 | -0.16 |
| 2013 | -0.10 | -0.03 | -0.57 | -0.33 | -1.82 | -0.03 | -0.57 |
| 2014 | 0.00 | -0.78 | -1.37 | -0.95 | -2.53 | -0.78 | -1.37 |
| 2015 | 0.02 | 1.02 | 0.48 | 1.60 | 0.19 | 1.02 | 0.48 |
| 2016 | -0.05 | 0.04 | -0.45 | -1.24 | -2.52 | 0.04 | -0.45 |
| 2017 | 0.15 | 0.07 | -0.45 | 1.55 | -0.01 | 0.07 | -0.45 |
| 2018 | 0.07 | 0.81 | 0.23 | -1.32 | -2.75 | 0.81 | 0.23 |
| 2019 | 0.05 | -0.41 | -0.91 | 0.19 | -1.15 | -0.41 | -0.91 |
| 2020 | 0.25 | -0.88 | -1.32 | 0.22 | -0.69 | -0.88 | -1.32 |
| 2021 | 0.49 | 0.58 | 0.16 | -0.70 | -1.80 | 0.58 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.04

- Top 1% of name-days: 83% of the gross P&L (16% of the absolute contributions); top 10 names: 245%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.06% against 0.05%).
- Against the market: long side 0.21% a year (Sharpe 0.20), short side -0.17% (Sharpe -0.16; positive = its names lagged the market); long share 522%. Raw: long 7.90%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -220% | -0.10% | -0.12 | 0.32 |
| mid | 267% | 0.13% | 0.15 | 0.31 |
| high | 53% | 0.03% | 0.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BTE@2006-03-27 | BTE | 0.077% | 162.8% | 429 |
| GME@2004-01-02 | GME | -0.073% | -153.1% | 2099 |
| NAV@2004-01-02 |  | 0.065% | 137.4% | 2301 |
| FIVN@2014-04-04 | FIVN | -0.057% | -120.6% | 1173 |
| TSRO@2012-06-28 |  | 0.054% | 114.7% | 876 |
| NVAX@2004-01-02 | NVAX | -0.052% | -109.1% | 925 |
| AVII@2004-01-02 | SRPT | 0.051% | 108.3% | 2221 |
| WLT@2004-01-02 | WLT | 0.050% | 106.3% | 521 |
| CPS@2013-10-17 | CPS | -0.046% | -96.9% | 1236 |
| MU@2004-01-02 | MU | 0.045% | 95.1% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04999 | -15.2% | 0.7588% | 160.2% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.04984 | 11.0% | -0.5480% | -115.7% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05357 | 7.6% | -0.4081% | -86.2% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05479 | 7.3% | -0.4015% | -84.8% |  |
| 2012-06-19 | GIII@2004-01-02 | GIII | 0.06368 | 6.1% | 0.3909% | 82.5% |  |
| 2012-06-29 | ADSK@2004-01-02 | ADSK | 0.05935 | 6.6% | 0.3905% | 82.4% |  |
| 2012-07-03 | NAV@2004-01-02 | NAV | -0.05119 | 7.2% | -0.3685% | -77.8% |  |
| 2012-07-06 | ADSK@2004-01-02 | ADSK | 0.05456 | -6.8% | -0.3685% | -77.8% |  |
| 2012-07-10 | NAV@2004-01-02 | NAV | -0.04747 | -7.3% | 0.3450% | 72.8% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.04928 | -6.8% | 0.3351% | 70.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.13

- Top 1% of name-days: 113% of the gross P&L (17% of the absolute contributions); top 10 names: 183%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.06% against -0.18%).
- Against the market: long side 0.14% a year (Sharpe 0.10), short side -0.33% (Sharpe -0.22; positive = its names lagged the market); long share -77%. Raw: long 7.84%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | -0.09% | -0.09 | 0.31 |
| mid | -31% | 0.06% | 0.06 | 0.31 |
| high | 82% | -0.15% | -0.17 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.161% | 87.3% | 1577 |
| XRTX@2004-06-24 | XRTX | -0.085% | 45.9% | 350 |
| BTE@2006-03-27 | BTE | 0.065% | -35.0% | 305 |
| LPI@2011-12-15 | LPI | -0.061% | 32.9% | 804 |
| TSRO@2012-06-28 | TSRO | 0.057% | -31.0% | 691 |
| JOYG@2004-01-02 |  | -0.056% | 30.2% | 986 |
| CRC@2014-12-01 | CRC | -0.054% | 29.6% | 413 |
| WLT@2004-01-02 | WLT | 0.054% | -29.4% | 405 |
| TK@2004-01-02 | TK | -0.049% | 26.8% | 1210 |
| TSLA@2010-06-29 | TSLA | -0.047% | 25.8% | 1646 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04223 | -15.2% | 0.6410% | -34.8% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.05615 | 11.0% | -0.6172% | 33.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00326 | 134.8% | -0.4396% | 23.9% |  |
| 2012-07-10 | XRTX@2004-06-24 | XRTX | 0.05105 | -7.7% | -0.3927% | 21.3% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.07097 | -5.5% | 0.3926% | -21.3% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.04955 | 7.6% | -0.3774% | 20.5% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | -0.00724 | 52.1% | -0.3774% | 20.5% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.04995 | 7.3% | -0.3660% | 19.9% |  |
| 2012-06-12 | DBRN@2004-01-02 | ASNA | -0.05308 | 6.6% | -0.3517% | 19.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00288 | 120.1% | -0.3461% | 18.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.09 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **59,124**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
