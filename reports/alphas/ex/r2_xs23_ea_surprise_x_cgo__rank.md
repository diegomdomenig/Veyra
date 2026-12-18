# r2_xs23_ea_surprise_x_cgo__rank

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; catalogue score, rank transform; decayed over 60 sessions from a+1, truncated at a+50 (decision 12).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.67 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -85% / 14% / 9% |
| rank IC (1 session ahead), mean | 0.0058 |
| IC information ratio, annualised | 1.97 |
| IC t-stat (Newey-West, 10 lags) | 5.63 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0064 / 5.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 1.04% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.43% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.43 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.08 |
| residual Sharpe after momentum and reversal | 0.52 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.51 |
| rank IC x 100 | 0.58 | 0.69 |
| IC t-stat | 5.63 | 5.56 |
| P&L t-stat, gross, unsmoothed | 0.57 | 0.25 |
| Sharpe, gross, best-net half-life | 0.61 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.68 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.61 | **0.52** | 0.48 | -0.00 | 0.66 |
| unsmoothed (h0) | 0.18 | -0.15 | 0.37 | -0.01 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.15 | 0.11 | 0.05 | -0.05 | 0.00 | 0.75 | -0.01 | 0.46 | 0.14 | -0.40 | -0.37 | -0.23 | -0.27 | 0.37 | 0.68 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.18 | -1.26% | 1.43% | 11.3% |
| 2 | -0.28 | 0.25 | -0.63% | 0.94% | 7.5% |
| 5 | -0.06 | 0.35 | -0.14% | 0.68% | 5.4% |
| 10 | 0.07 | 0.40 | 0.17% | 0.52% | 4.1% |
| 20 | 0.20 | 0.47 | 0.48% | 0.42% | 3.3% |
| 40 | 0.32 | 0.56 | 0.84% | 0.36% | 2.9% |
| 60 | 0.39 | 0.61 | 1.04% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.58 | 0.58 | 0.57 | 0.57 | 0.59 | 0.60 | 0.61 | 0.59 | 0.59 | 0.60 | 0.58 | 0.55 | 0.52 | 0.52 | 0.51 | 0.51 | 0.52 | 0.51 | 0.50 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.48 | -0.77 | -1.00 | -1.12 | -1.62 | -0.77 | -1.00 |
| 2013 | 0.52 | 1.16 | 0.72 | 1.59 | 0.18 | 1.16 | 0.72 |
| 2014 | 0.35 | 1.70 | 1.31 | 0.61 | -0.78 | 1.70 | 1.31 |
| 2015 | 1.06 | 1.97 | 1.75 | 1.43 | 0.67 | 1.97 | 1.75 |
| 2016 | 0.22 | -2.09 | -2.32 | -1.94 | -2.91 | -2.09 | -2.32 |
| 2017 | 0.92 | 1.91 | 1.66 | 0.91 | -0.09 | 1.91 | 1.66 |
| 2018 | 0.70 | 1.41 | 1.16 | 0.82 | -0.10 | 1.41 | 1.16 |
| 2019 | 0.14 | -0.61 | -0.83 | -0.96 | -1.77 | -0.61 | -0.83 |
| 2020 | 0.67 | 0.72 | 0.58 | 0.16 | -0.32 | 0.72 | 0.58 |
| 2021 | 1.24 | 1.60 | 1.41 | 0.97 | 0.29 | 1.60 | 1.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.61

- Top 1% of name-days: -85% of the gross P&L (14% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.76% against 1.62%).
- Against the market: long side 1.17% a year (Sharpe 0.72), short side 0.43% (Sharpe 0.34; positive = its names lagged the market); long share 73%. Raw: long 8.86%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.36% | 0.36 | 0.31 |
| mid | 62% | 1.01% | 0.82 | 0.32 |
| high | 15% | 0.24% | 0.19 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.082% | -5.1% | 2126 |
| CYBX@2004-01-02 | LIVN | 0.057% | 3.5% | 2408 |
| SHOP@2015-05-21 | SHOP | 0.056% | 3.5% | 1407 |
| STMP@2004-01-02 |  | 0.056% | 3.5% | 2331 |
| MOV@2004-01-02 | MOV | -0.048% | -2.9% | 2408 |
| HUBS@2014-10-09 | HUBS | 0.038% | 2.4% | 1574 |
| SGMS@2004-01-02 | SGMS | -0.038% | -2.3% | 2365 |
| NVDA@2004-01-02 | NVDA | 0.037% | 2.3% | 2362 |
| FIVN@2014-04-04 | FIVN | 0.037% | 2.3% | 1298 |
| RGEN@2004-01-02 | RGEN | 0.036% | 2.2% | 1911 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.06919 | 5.6% | 0.3857% | 2.4% |  |
| 2012-06-11 | MOV@2004-01-02 | MOV | 0.06879 | -5.4% | -0.3713% | -2.3% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.02019 | -15.2% | 0.3064% | 1.9% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.02741 | 11.0% | -0.3013% | -1.9% |  |
| 2012-07-27 | OCZ@2010-04-23 | OCZ | -0.00998 | 30.1% | -0.3009% | -1.9% |  |
| 2012-06-29 | MOV@2004-01-02 | MOV | 0.05540 | 5.2% | 0.2889% | 1.8% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.03898 | 7.3% | 0.2851% | 1.8% |  |
| 2012-06-08 | UNFI@2004-01-02 | UNFI | 0.10015 | 2.7% | 0.2747% | 1.7% |  |
| 2012-06-29 | TITN@2007-12-06 | TITN | 0.04238 | 6.4% | 0.2702% | 1.7% |  |
| 2012-06-19 | MOV@2004-01-02 | MOV | 0.06510 | 4.1% | 0.2680% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: -464% of the gross P&L (13% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.59% against 0.41%).
- Against the market: long side 0.67% a year (Sharpe 0.45), short side -0.28% (Sharpe -0.20; positive = its names lagged the market); long share 173%. Raw: long 8.37%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -79% | -0.32% | -0.36 | 0.31 |
| mid | 153% | 0.62% | 0.55 | 0.32 |
| high | 26% | 0.11% | 0.09 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.117% | -28.8% | 1628 |
| OCZ@2010-04-23 | OCZ | -0.053% | -13.1% | 50 |
| AVII@2004-01-02 | SRPT | -0.046% | -11.3% | 1762 |
| TITN@2007-12-06 | TITN | 0.043% | 10.7% | 740 |
| CASY@2004-01-02 | CASY | 0.043% | 10.6% | 1815 |
| UNFI@2004-01-02 | UNFI | 0.038% | 9.5% | 1904 |
| BE@2018-07-25 | BE | -0.038% | -9.3% | 424 |
| BBBY@2004-01-02 | BBBY | -0.037% | -9.2% | 1870 |
| CYBX@2004-01-02 | LIVN | 0.036% | 8.8% | 1754 |
| TDSC@2004-01-02 | DDD | 0.036% | 8.8% | 1760 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00444 | 134.8% | -0.5993% | -14.8% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.05454 | 7.3% | 0.3989% | 9.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00404 | 92.7% | -0.3748% | -9.3% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.05768 | -6.4% | -0.3683% | -9.1% |  |
| 2012-06-11 | MOV@2004-01-02 | MOV | 0.06793 | -5.4% | -0.3666% | -9.1% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.01537 | 23.0% | -0.3539% | -8.7% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.04629 | 7.3% | -0.3392% | -8.4% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.05562 | 5.6% | 0.3100% | 7.7% |  |
| 2012-06-22 | TITN@2007-12-06 | TITN | 0.05847 | 5.0% | 0.2925% | 7.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00414 | 67.9% | -0.2810% | -6.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.76 | 0.83 |

## Trials

Trials in this window, every evaluation counted: **56,842**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
