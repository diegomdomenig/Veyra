# r2_xs23_ea_surprise_x_cgo__inter

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; pure interaction: SURP m (1 + 2 |rk CGO|) residualised on SURP and z(CGO) among the live release names each session; decayed over 60 sessions from a+1, truncated at a+50 (decision 12).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.29 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.34 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 76% / 17% / 20% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.23 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.38 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.06 | 0.20 |
| residual Sharpe after momentum and reversal | 0.29 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.37 |
| rank IC x 100 | 0.01 | 0.05 |
| IC t-stat | 0.23 | 0.90 |
| P&L t-stat, gross, unsmoothed | 0.19 | 0.66 |
| Sharpe, gross, best-net half-life | 0.35 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.35 | **0.29** | 0.08 | -0.01 | 0.06 |
| unsmoothed (h0) | 0.06 | 0.06 | 0.04 | -0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.08 | 0.12 | 0.00 | -0.07 | 0.02 | 0.20 | 0.03 | 0.05 | 0.06 | -0.10 | -0.07 | -0.15 | -0.04 | 0.10 | 0.07 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | 0.06 | -1.68% | 1.53% | 12.1% |
| 2 | -0.89 | -0.05 | -1.30% | 0.99% | 7.8% |
| 5 | -0.69 | -0.01 | -0.97% | 0.72% | 5.7% |
| 10 | -0.50 | 0.06 | -0.71% | 0.56% | 4.4% |
| 20 | -0.31 | 0.17 | -0.45% | 0.46% | 3.6% |
| 40 | -0.14 | 0.30 | -0.20% | 0.39% | 3.1% |
| 60 | -0.06 | 0.35 | -0.09% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.01 | -0.04 | -0.05 | -0.06 | -0.07 | -0.06 | -0.05 | -0.08 | -0.08 | -0.07 | -0.04 | -0.05 | -0.04 | -0.03 | -0.02 | -0.05 | -0.03 | -0.03 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 0.84 | 0.52 | 0.68 | 0.03 | 0.84 | 0.52 |
| 2013 | -0.02 | 0.07 | -0.43 | 0.97 | -0.48 | 0.07 | -0.43 |
| 2014 | 0.10 | 1.13 | 0.55 | 0.66 | -1.03 | 1.13 | 0.55 |
| 2015 | -0.23 | 0.31 | -0.15 | 0.13 | -1.12 | 0.31 | -0.15 |
| 2016 | 0.06 | -0.22 | -0.66 | -0.25 | -1.43 | -0.22 | -0.66 |
| 2017 | 0.36 | 0.92 | 0.52 | 0.88 | -0.47 | 0.92 | 0.52 |
| 2018 | -0.03 | -0.34 | -0.81 | -0.48 | -1.79 | -0.34 | -0.81 |
| 2019 | -0.07 | -0.43 | -0.85 | -0.79 | -1.94 | -0.43 | -0.85 |
| 2020 | -0.22 | 0.15 | -0.21 | 0.15 | -0.71 | 0.15 | -0.21 |
| 2021 | -0.03 | 1.13 | 0.75 | -1.07 | -2.24 | 1.13 | 0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.35

- Top 1% of name-days: 76% of the gross P&L (17% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.47% against 0.51%).
- Against the market: long side 0.49% a year (Sharpe 0.37), short side 0.02% (Sharpe 0.02; positive = its names lagged the market); long share 96%. Raw: long 8.18%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 0.31% | 0.32 | 0.32 |
| mid | -36% | -0.18% | -0.20 | 0.32 |
| high | 76% | 0.39% | 0.43 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.081% | -15.7% | 2099 |
| NAV@2004-01-02 |  | 0.071% | 13.7% | 2301 |
| FIVN@2014-04-04 | FIVN | 0.067% | 13.0% | 1298 |
| CLVS@2011-11-16 | CLVS | -0.061% | -11.8% | 1890 |
| IMMU@2004-01-02 |  | 0.058% | 11.2% | 875 |
| CMN@2004-01-02 |  | -0.056% | -10.9% | 2280 |
| TSRO@2012-06-28 |  | 0.056% | 10.9% | 1388 |
| APOL@2004-01-02 |  | -0.051% | -9.9% | 1175 |
| COUP@2016-10-06 | COUP | 0.050% | 9.7% | 1024 |
| BTE@2006-03-27 | BTE | 0.049% | 9.4% | 429 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04983 | -15.2% | 0.7564% | 14.7% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.05358 | 11.0% | -0.5890% | -11.5% |  |
| 2012-06-29 | ADSK@2004-01-02 | ADSK | 0.07718 | 6.6% | 0.5078% | 9.9% |  |
| 2012-07-06 | ADSK@2004-01-02 | ADSK | 0.06575 | -6.8% | -0.4441% | -8.6% |  |
| 2012-06-21 | ADSK@2004-01-02 | ADSK | 0.08637 | -4.7% | -0.4036% | -7.9% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05153 | 7.6% | -0.3925% | -7.6% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05235 | 7.3% | -0.3836% | -7.5% |  |
| 2012-07-03 | NAV@2004-01-02 | NAV | -0.05200 | 7.2% | -0.3743% | -7.3% |  |
| 2012-06-15 | ADSK@2004-01-02 | ADSK | 0.09107 | 4.0% | 0.3662% | 7.1% |  |
| 2012-06-21 | CMN@2004-01-02 | CMN | -0.07771 | -4.6% | 0.3542% | 6.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: -255% of the gross P&L (17% of the absolute contributions); top 10 names: -97%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.23% against 0.09%).
- Against the market: long side 0.47% a year (Sharpe 0.31), short side -0.39% (Sharpe -0.25; positive = its names lagged the market); long share 581%. Raw: long 8.17%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 576% | 0.51% | 0.49 | 0.32 |
| mid | -452% | -0.40% | -0.39 | 0.32 |
| high | -24% | -0.02% | -0.02 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.131% | -148.9% | 1577 |
| SM@2004-01-02 | SM | -0.079% | -90.2% | 1654 |
| IMMU@2004-01-02 | IMMU | 0.066% | 75.0% | 597 |
| UNT@2004-01-02 | UNT | 0.066% | 74.6% | 1342 |
| TSLA@2010-06-29 | TSLA | -0.065% | -73.8% | 1846 |
| NAV@2004-01-02 |  | 0.062% | 70.9% | 1835 |
| APOL@2004-01-02 |  | -0.062% | -70.7% | 883 |
| TSRO@2012-06-28 | TSRO | 0.058% | 66.0% | 1087 |
| TDSC@2004-01-02 | DDD | 0.054% | 61.2% | 1760 |
| PBYI@2012-10-19 | PBYI | -0.054% | -61.0% | 1474 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.05348 | 11.0% | -0.5879% | -67.0% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03749 | -15.2% | 0.5690% | 64.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00395 | 134.8% | -0.5331% | -60.7% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.05854 | -6.8% | 0.3981% | 45.3% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05352 | 7.3% | -0.3922% | -44.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00407 | 92.7% | -0.3774% | -43.0% |  |
| 2012-06-29 | ADSK@2004-01-02 | ADSK | 0.05583 | 6.6% | 0.3673% | 41.8% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.04800 | 7.6% | -0.3656% | -41.6% |  |
| 2012-06-29 | BKS@2004-01-02 | BKS | 0.04541 | 7.9% | 0.3603% | 41.0% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.06396 | -5.5% | 0.3539% | 40.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.06 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **57,164**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
