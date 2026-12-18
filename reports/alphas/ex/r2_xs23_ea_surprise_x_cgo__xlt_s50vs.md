# r2_xs23_ea_surprise_x_cgo__xlt_s50vs

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; sign and rank from OW38's main score; own-scale SURP unless stated; every SURP (fallback scale included), held flat a .. a+50, inverse-volatility sizing.

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.85 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.93 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 14% / 3% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.68 |
| IC t-stat (Newey-West, 10 lags) | 4.89 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 5.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.82% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.35% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.67 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.83 | 0.60 |
| residual Sharpe after momentum and reversal | 0.85 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.74 |
| rank IC x 100 | 0.32 | 0.47 |
| IC t-stat | 4.89 | 5.15 |
| P&L t-stat, gross, unsmoothed | 2.55 | 1.77 |
| Sharpe, gross, best-net half-life | 0.88 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.41 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.88 | **0.85** | 0.22 | -0.01 | 0.38 |
| unsmoothed (h0) | 0.83 | 0.77 | 0.17 | -0.01 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.16 | 0.02 | 0.02 | -0.02 | -0.07 | 0.55 | 0.02 | 0.30 | 0.14 | -0.35 | -0.30 | -0.14 | -0.20 | 0.27 | 0.41 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.83 | -0.44% | 1.47% | 11.7% |
| 2 | -0.09 | 0.72 | -0.13% | 0.95% | 7.5% |
| 5 | 0.06 | 0.69 | 0.09% | 0.69% | 5.5% |
| 10 | 0.16 | 0.68 | 0.24% | 0.54% | 4.3% |
| 20 | 0.29 | 0.73 | 0.46% | 0.46% | 3.6% |
| 40 | 0.43 | 0.83 | 0.70% | 0.40% | 3.2% |
| 60 | 0.50 | 0.88 | 0.82% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.30 | 0.29 | 0.28 | 0.27 | 0.27 | 0.28 | 0.26 | 0.26 | 0.25 | 0.26 | 0.23 | 0.22 | 0.20 | 0.19 | 0.18 | 0.19 | 0.17 | 0.18 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | -0.30 | -0.58 | -0.37 | -0.99 | -0.30 | -0.58 |
| 2013 | 0.25 | 0.73 | 0.12 | 0.77 | -0.79 | 0.73 | 0.12 |
| 2014 | 0.22 | 1.83 | 1.29 | 1.99 | 0.25 | 1.83 | 1.29 |
| 2015 | 0.63 | 2.59 | 2.22 | 3.63 | 2.43 | 2.59 | 2.22 |
| 2016 | 0.26 | -1.52 | -1.90 | -0.90 | -2.18 | -1.52 | -1.90 |
| 2017 | 0.49 | 2.39 | 1.91 | 1.52 | -0.08 | 2.39 | 1.91 |
| 2018 | 0.38 | 1.72 | 1.26 | 0.80 | -0.43 | 1.72 | 1.26 |
| 2019 | -0.15 | -0.51 | -0.97 | -0.94 | -2.24 | -0.51 | -0.97 |
| 2020 | 0.26 | 0.04 | -0.26 | 0.31 | -0.57 | 0.04 | -0.26 |
| 2021 | 0.86 | 3.13 | 2.81 | 2.21 | 1.29 | 3.13 | 2.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.88

- Top 1% of name-days: -11% of the gross P&L (14% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.49% against 1.43%).
- Against the market: long side 1.06% a year (Sharpe 0.70), short side 0.35% (Sharpe 0.26; positive = its names lagged the market); long share 75%. Raw: long 8.72%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.41% | 0.51 | 0.29 |
| mid | 41% | 0.59% | 0.72 | 0.31 |
| high | 30% | 0.43% | 0.47 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYBX@2004-01-02 | LIVN | 0.067% | 4.7% | 2409 |
| BF.B@2004-01-02 | BF.B | -0.057% | -4.0% | 2409 |
| STMP@2004-01-02 |  | 0.052% | 3.7% | 2332 |
| JOYG@2004-01-02 |  | -0.047% | -3.3% | 1232 |
| OXM@2004-01-02 | OXM | 0.046% | 3.2% | 2409 |
| VEEV@2013-10-16 | VEEV | 0.044% | 3.1% | 1826 |
| LOPE@2008-11-20 | LOPE | 0.038% | 2.6% | 2366 |
| PEGA@2004-01-02 | PEGA | -0.035% | -2.5% | 2409 |
| IBKR@2007-05-04 | IBKR | -0.033% | -2.3% | 2316 |
| WAG@2004-01-02 | WBA | -0.033% | -2.3% | 2400 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03063 | -15.2% | 0.4649% | 3.3% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.03803 | 11.0% | -0.4181% | -2.9% |  |
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.02184 | 17.6% | -0.3849% | -2.7% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.04983 | 7.6% | -0.3796% | -2.7% |  |
| 2012-06-19 | GIII@2004-01-02 | GIII | 0.05629 | 6.1% | 0.3455% | 2.4% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.04523 | 7.3% | -0.3314% | -2.3% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.04734 | -6.8% | 0.3219% | 2.3% |  |
| 2012-06-07 | OXM@2004-01-02 | OXM | -0.15653 | -2.0% | 0.3182% | 2.2% |  |
| 2012-06-11 | JOYG@2004-01-02 | JOY | 0.06119 | -4.9% | -0.3011% | -2.1% |  |
| 2012-06-11 | OXM@2004-01-02 | OXM | -0.09246 | -3.2% | 0.2938% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: -31% of the gross P&L (16% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.42% against 1.27%).
- Against the market: long side 1.03% a year (Sharpe 0.64), short side 0.23% (Sharpe 0.15; positive = its names lagged the market); long share 82%. Raw: long 8.70%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.22% | 0.26 | 0.28 |
| mid | 46% | 0.58% | 0.71 | 0.30 |
| high | 37% | 0.47% | 0.50 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LEAP@2005-06-29 | LEAP | -0.058% | -4.6% | 304 |
| BF.B@2004-01-02 | BF.B | -0.047% | -3.7% | 883 |
| JOYG@2004-01-02 |  | -0.047% | -3.7% | 1006 |
| ACAT@2004-01-02 | ACAT | -0.047% | -3.7% | 910 |
| HRB@2004-01-02 | HRB | -0.046% | -3.6% | 1924 |
| CYBX@2004-01-02 | LIVN | 0.043% | 3.4% | 1790 |
| GME@2004-01-02 | GME | -0.042% | -3.3% | 1662 |
| VEEV@2013-10-16 | VEEV | 0.041% | 3.2% | 1477 |
| RE@2004-01-02 | RE | 0.039% | 3.1% | 1931 |
| BNN@2004-01-02 | BAM | 0.038% | 3.0% | 1683 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.03600 | 17.6% | -0.6346% | -5.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00391 | 112.4% | -0.4390% | -3.5% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05391 | 7.6% | -0.4107% | -3.2% |  |
| 2012-06-13 | FNSR@2004-01-02 | FNSR | -0.05107 | -6.9% | 0.3519% | 2.8% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.06257 | -5.5% | 0.3461% | 2.7% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.02126 | -15.2% | 0.3227% | 2.5% |  |
| 2012-06-07 | OXM@2004-01-02 | OXM | -0.15653 | -2.0% | 0.3182% | 2.5% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.04282 | 7.3% | -0.3138% | -2.5% |  |
| 2012-06-07 | CYBX@2004-01-02 | CYBX | 0.06359 | 4.6% | 0.2925% | 2.3% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.02618 | 11.0% | -0.2878% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.41 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **60,608**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
