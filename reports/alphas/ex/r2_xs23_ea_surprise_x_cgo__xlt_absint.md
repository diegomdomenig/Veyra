# r2_xs23_ea_surprise_x_cgo__xlt_absint

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; pure interaction, linear form, with the clean CGO: |SURP| x OW38 main score residualised on SURP, the score and |SURP| among the live release names; decayed over 60 sessions from a+1, truncated at a+50 (decision 12).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.26 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.26 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 77% / 20% / -45% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.47 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.58 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.87 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.19 | 0.19 |
| residual Sharpe after momentum and reversal | 0.26 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.25 |
| rank IC x 100 | 0.02 | 0.00 |
| IC t-stat | 0.47 | 0.06 |
| P&L t-stat, gross, unsmoothed | 0.58 | 0.59 |
| Sharpe, gross, best-net half-life | 0.13 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.19 |
| best-net half-life | 40 | 40 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.19 | **0.26** | 0.00 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.19 | 0.26 | 0.00 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.03 | 0.04 | -0.04 | 0.01 | -0.09 | 0.03 | 0.02 | 0.06 | -0.03 | 0.02 | -0.03 | -0.03 | -0.03 | 0.06 | 0.03 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | 0.19 | -1.59% | 1.70% | 13.5% |
| 2 | -0.77 | -0.02 | -1.32% | 1.05% | 8.4% |
| 5 | -0.61 | -0.00 | -1.00% | 0.76% | 6.0% |
| 10 | -0.41 | 0.09 | -0.68% | 0.58% | 4.6% |
| 20 | -0.31 | 0.13 | -0.51% | 0.47% | 3.8% |
| 40 | -0.26 | 0.13 | -0.42% | 0.40% | 3.2% |
| 60 | -0.27 | 0.11 | -0.44% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.02 | -0.02 | -0.00 | -0.02 | -0.01 | -0.00 | -0.00 | -0.01 | -0.04 | -0.03 | -0.03 | -0.03 | -0.04 | -0.05 | -0.04 | -0.04 | -0.03 | -0.03 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | 0.59 | 0.03 | 0.59 | 0.03 | 0.61 | 0.36 |
| 2013 | 0.14 | 0.96 | -0.36 | 0.96 | -0.36 | -0.28 | -0.74 |
| 2014 | -0.14 | -1.50 | -2.96 | -1.50 | -2.96 | -0.42 | -0.92 |
| 2015 | -0.18 | -0.40 | -1.79 | -0.40 | -1.79 | -0.00 | -0.48 |
| 2016 | -0.12 | -0.42 | -1.62 | -0.42 | -1.62 | 0.27 | -0.13 |
| 2017 | 0.17 | 2.59 | 1.30 | 2.59 | 1.30 | 0.37 | -0.08 |
| 2018 | -0.17 | -0.19 | -1.52 | -0.19 | -1.52 | 0.07 | -0.41 |
| 2019 | 0.04 | 0.40 | -0.79 | 0.40 | -0.79 | -0.08 | -0.49 |
| 2020 | 0.20 | -0.05 | -0.84 | -0.05 | -0.84 | -0.14 | -0.52 |
| 2021 | 0.29 | -0.17 | -1.18 | -0.17 | -1.18 | 0.52 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.19

- Top 1% of name-days: 77% of the gross P&L (20% of the absolute contributions); top 10 names: -45%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.45% against 0.35%).
- Against the market: long side 0.38% a year (Sharpe 0.20), short side -0.04% (Sharpe -0.02; positive = its names lagged the market); long share 111%. Raw: long 8.07%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 152% | 0.52% | 0.45 | 0.32 |
| mid | 53% | 0.18% | 0.16 | 0.31 |
| high | -104% | -0.36% | -0.33 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.082% | -23.9% | 724 |
| APOL@2004-01-02 |  | -0.073% | -21.0% | 883 |
| CRC@2014-12-01 | CRC | -0.072% | -20.9% | 413 |
| NAV@2004-01-02 |  | 0.072% | 20.8% | 1835 |
| ENDP@2004-01-02 | ENDP | 0.070% | 20.2% | 1257 |
| LEAP@2005-06-29 | LEAP | -0.067% | -19.5% | 298 |
| ATW@2004-01-02 |  | 0.062% | 18.0% | 999 |
| LPI@2011-12-15 | LPI | -0.062% | -17.9% | 804 |
| XRTX@2004-06-24 | XRTX | -0.062% | -17.9% | 350 |
| TSRO@2012-06-28 | TSRO | 0.061% | 17.6% | 691 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.05169 | -15.2% | 0.7846% | 22.8% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.06489 | 11.0% | -0.7134% | -20.7% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | -0.01044 | 52.1% | -0.5443% | -15.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00403 | 120.1% | -0.4843% | -14.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00423 | 112.4% | -0.4759% | -13.8% |  |
| 2012-06-12 | DBRN@2004-01-02 | ASNA | -0.07176 | 6.6% | -0.4755% | -13.8% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.06003 | 7.6% | -0.4573% | -13.3% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.06156 | 7.3% | -0.4511% | -13.1% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.06556 | -6.8% | 0.4459% | 12.9% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.08009 | -5.5% | 0.4431% | 12.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.03 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **60,258**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
