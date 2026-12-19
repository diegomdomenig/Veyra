# r2_an57_bk_skill_rc__vol

As main with the skill on volatility-scaled drift: a * CAR(k'+1, k'+21) / (sigma[k'] * sqrt(21)), sigma: std of ar over the 63 sessions before k'.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.75 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14% / 14% / 22% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.41 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 3.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.29 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 9.7% |
| cost-model cost a year | 3.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.19% / 0.06% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.54 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.54 |
| residual Sharpe after momentum and reversal | 0.69 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.64 |
| rank IC x 100 | 0.11 | 0.16 |
| IC t-stat | 2.41 | 3.53 |
| P&L t-stat, gross, unsmoothed | 2.29 | 1.85 |
| Sharpe, gross, best-net half-life | 0.53 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.12 |
| best-net half-life | 2 | 2 |
| style R² | 0.08 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.69** | 0.09 | -0.06 | 0.03 |
| unsmoothed (h0) | 0.68 | 0.69 | 0.09 | -0.06 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.05 | 0.09 | 0.02 | -0.00 | -0.10 | 0.19 | 0.01 | 0.08 | -0.03 | -0.08 | -0.12 | -0.09 | -0.07 | 0.02 | 0.08 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.68 | -0.28% | 1.73% | 13.7% |
| 2 | -0.09 | 0.53 | -0.22% | 1.22% | 9.7% |
| 5 | -0.10 | 0.45 | -0.22% | 0.98% | 7.8% |
| 10 | -0.18 | 0.32 | -0.37% | 0.79% | 6.2% |
| 20 | -0.20 | 0.24 | -0.39% | 0.61% | 4.8% |
| 40 | -0.19 | 0.23 | -0.32% | 0.47% | 3.7% |
| 60 | -0.17 | 0.23 | -0.28% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.12 | 0.12 | 0.12 | 0.10 | 0.09 | 0.07 | 0.05 | 0.09 | 0.05 | 0.08 | 0.05 | 0.07 | 0.06 | 0.04 | 0.05 | 0.05 | 0.01 | 0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 1.82 | 1.01 | 1.82 | 1.01 | 1.60 | 0.97 |
| 2013 | 0.22 | 2.90 | 1.95 | 2.90 | 1.95 | 2.58 | 1.84 |
| 2014 | 0.13 | 1.69 | 0.77 | 1.69 | 0.77 | 1.33 | 0.61 |
| 2015 | 0.02 | 1.80 | 0.96 | 1.80 | 0.96 | 1.03 | 0.39 |
| 2016 | 0.03 | 0.19 | -0.66 | 0.19 | -0.66 | -0.35 | -1.00 |
| 2017 | 0.14 | -0.44 | -1.34 | -0.44 | -1.34 | -0.16 | -0.87 |
| 2018 | -0.25 | -2.33 | -3.22 | -2.33 | -3.22 | -1.56 | -2.25 |
| 2019 | 0.17 | 1.29 | 0.55 | 1.29 | 0.55 | 1.29 | 0.71 |
| 2020 | 0.20 | -0.13 | -0.75 | -0.13 | -0.75 | -0.59 | -1.08 |
| 2021 | 0.30 | 0.46 | -0.19 | 0.46 | -0.19 | 0.60 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: -14% of the gross P&L (14% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.83% against 1.70%).
- Against the market: long side 1.54% a year (Sharpe 0.78), short side 0.16% (Sharpe 0.07; positive = its names lagged the market); long share 91%. Raw: long 9.42%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.67% | 0.54 | 0.16 |
| mid | 19% | 0.32% | 0.20 | 0.31 |
| high | 41% | 0.70% | 0.39 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOLD@2016-07-20 |  | 0.116% | 6.8% | 121 |
| APA@2004-01-02 | APA | -0.105% | -6.1% | 1034 |
| XEC@2004-01-02 | XEC | 0.103% | 6.1% | 1120 |
| SPWRA@2008-09-30 | SPWR | 0.094% | 5.5% | 836 |
| ANF@2004-01-02 | ANF | 0.094% | 5.5% | 1053 |
| GEOY@2006-09-14 | GEOY | -0.094% | -5.5% | 155 |
| ARIA@2004-01-02 |  | 0.084% | 5.0% | 180 |
| NFLX@2004-01-02 | NFLX | 0.081% | 4.8% | 1098 |
| DK@2006-05-04 | DK | -0.080% | -4.7% | 1202 |
| EXXI@2007-08-01 | EXXI | 0.080% | 4.7% | 74 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00846 | 106.0% | 0.8961% | 5.3% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.00906 | 54.5% | -0.4935% | -2.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00538 | 87.0% | -0.4681% | -2.8% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00704 | -66.0% | 0.4642% | 2.7% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00704 | 62.4% | 0.4393% | 2.6% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.00809 | 48.9% | -0.3960% | -2.3% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00508 | 76.6% | -0.3890% | -2.3% |  |
| 2014-06-03 | ZQK@2004-01-02 | ZQK | -0.00882 | -41.1% | 0.3625% | 2.1% |  |
| 2020-03-13 | PBF@2012-12-13 | PBF | -0.00751 | 48.3% | -0.3624% | -2.1% |  |
| 2012-04-27 | MDRX@2004-01-02 | MDRX | -0.01011 | -35.7% | 0.3609% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.06 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **93,445**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
