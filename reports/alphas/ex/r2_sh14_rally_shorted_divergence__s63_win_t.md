# r2_sh14_rally_shorted_divergence__s63_win_t

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (63, 252): among the top fifth of RR_63 / sigma only, score -T (gated).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 11% / 9% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.78 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.31 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 0.47% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.60 |
| residual Sharpe after momentum and reversal | 0.62 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.68 |
| rank IC x 100 | 0.08 | 0.07 |
| IC t-stat | 1.78 | 1.56 |
| P&L t-stat, gross, unsmoothed | 2.35 | 2.06 |
| Sharpe, gross, best-net half-life | 0.60 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.10 |
| best-net half-life | 60 | 40 |
| style R² | 0.12 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.62** | 0.06 | 0.01 | 0.02 |
| unsmoothed (h0) | 0.68 | 0.62 | 0.06 | 0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.07 | 0.08 | 0.01 | -0.04 | 0.17 | 0.15 | -0.10 | -0.00 | 0.08 | -0.09 | -0.04 | -0.06 | -0.02 | 0.13 | 0.12 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.31 | 0.68 | -2.86% | 4.08% | 32.4% |
| 2 | -0.33 | 0.67 | -0.69% | 1.82% | 14.4% |
| 5 | -0.09 | 0.63 | -0.18% | 1.17% | 9.3% |
| 10 | 0.02 | 0.62 | 0.04% | 0.84% | 6.7% |
| 20 | 0.10 | 0.62 | 0.17% | 0.60% | 4.8% |
| 40 | 0.16 | 0.62 | 0.23% | 0.44% | 3.5% |
| 60 | 0.16 | 0.60 | 0.23% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.06 | 0.07 | 0.04 | 0.06 | 0.05 | 0.04 | 0.03 | 0.06 | 0.05 | 0.08 | 0.08 | 0.06 | 0.03 | 0.03 | 0.02 | 0.05 | 0.05 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.64 | -1.80 | 0.64 | -1.80 | 0.63 | 0.10 |
| 2013 | 0.01 | 0.33 | -2.26 | 0.33 | -2.26 | -0.16 | -0.73 |
| 2014 | 0.36 | 1.37 | -1.16 | 1.37 | -1.16 | -0.58 | -1.10 |
| 2015 | 0.07 | 0.17 | -1.91 | 0.17 | -1.91 | -0.12 | -0.64 |
| 2016 | 0.20 | 1.55 | -0.67 | 1.55 | -0.67 | 2.10 | 1.57 |
| 2017 | 0.03 | 1.07 | -1.28 | 1.07 | -1.28 | 3.02 | 2.54 |
| 2018 | 0.29 | 2.82 | 0.85 | 2.82 | 0.85 | 1.83 | 1.37 |
| 2019 | -0.15 | -0.05 | -1.97 | -0.05 | -1.97 | -0.66 | -1.17 |
| 2020 | -0.08 | -0.42 | -1.67 | -0.42 | -1.67 | -0.20 | -0.48 |
| 2021 | -0.03 | 0.54 | -1.48 | 0.54 | -1.48 | 1.00 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: 23% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.62% against 1.47%).
- Against the market: long side -0.20% a year (Sharpe -0.05), short side 1.72% (Sharpe 0.46; positive = its names lagged the market); long share -13%. Raw: long 7.61%, short -6.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.35% | -0.27 | 0.27 |
| mid | 94% | 1.38% | 1.01 | 0.34 |
| high | 30% | 0.45% | 0.36 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | 0.073% | 4.9% | 350 |
| TRUP@2014-07-18 | TRUP | 0.069% | 4.7% | 365 |
| APA@2004-01-02 | APA | -0.062% | -4.2% | 245 |
| TWST@2018-10-31 | TWST | 0.061% | 4.2% | 159 |
| MSTR@2004-01-02 | MSTR | -0.060% | -4.1% | 454 |
| PRTA@2012-12-21 | PRTA | -0.060% | -4.1% | 403 |
| OMCL@2004-01-02 | OMCL | -0.059% | -4.0% | 821 |
| OSTK@2004-01-02 | OSTK | 0.058% | 3.9% | 459 |
| AMKR@2004-01-02 | AMKR | 0.056% | 3.8% | 364 |
| RUBI@2014-04-02 | MGNI | 0.056% | 3.8% | 150 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00566 | 193.5% | -1.0948% | -7.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00554 | 98.0% | 0.5433% | 3.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00551 | 87.7% | -0.4830% | -3.3% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00537 | 82.2% | 0.4413% | 3.0% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00685 | -53.9% | -0.3689% | -2.5% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00530 | -69.6% | -0.3687% | -2.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00334 | 108.3% | -0.3622% | -2.5% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.00742 | 46.3% | -0.3441% | -2.3% |  |
| 2019-02-22 | STMP@2004-01-02 | STMP | -0.00505 | -57.8% | 0.2920% | 2.0% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | -0.00406 | 65.8% | -0.2673% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.10 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **54,770**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
