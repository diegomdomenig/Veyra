# r2_al1_fda_decision_reaction_drift__avol

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals and letters, volume-confirmed reactions (2x), x = clip(RZ, +-4), decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.31 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 123% / 44% / -28% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.07 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.09 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | 0.83% |
| daily turnover | 4.3% |
| cost-model cost a year | 6.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / 1.44% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.32 | 0.45 |
| residual Sharpe after momentum and reversal | 0.25 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.44 |
| rank IC x 100 | -0.06 | 1.24 |
| IC t-stat | -0.07 | 1.32 |
| P&L t-stat, gross, unsmoothed | 1.09 | 1.48 |
| Sharpe, gross, best-net half-life | 0.32 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.36 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.32 | **0.25** | -0.01 | 0.11 | 0.01 |
| unsmoothed (h0) | 0.32 | 0.25 | -0.01 | 0.11 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.09 | -0.02 | 0.01 | 0.05 | 0.02 | -0.02 | -0.10 | -0.03 | -0.02 | 0.02 | 0.06 | 0.09 | 0.03 | -0.05 | 0.03 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.32 | 0.83% | 0.55% | 4.3% |
| 2 | 0.14 | 0.24 | 0.67% | 0.48% | 3.8% |
| 5 | 0.15 | 0.25 | 0.84% | 0.45% | 3.6% |
| 10 | -0.08 | 0.01 | -0.46% | 0.43% | 3.4% |
| 20 | -0.01 | 0.07 | -0.08% | 0.43% | 3.4% |
| 40 | 0.01 | 0.09 | 0.11% | 0.44% | 3.5% |
| 60 | 0.13 | 0.21 | 1.04% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | 0.66 | 0.78 | 0.91 | 0.65 | 0.57 | 0.33 | -0.23 | -0.61 | -0.49 | -0.39 | -0.38 | -0.37 | -0.07 | 0.31 | 1.03 | 0.75 | 0.85 | 1.16 | 0.78 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 4.40 | 0.91 | 0.82 | 0.91 | 0.82 | 0.91 | 0.82 |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 1.36 | -2.00 | -2.09 | -2.00 | -2.09 | -2.00 | -2.09 |
| 2015 | -4.91 | -0.25 | -0.31 | -0.25 | -0.31 | -0.25 | -0.31 |
| 2016 | 10.84 | 2.61 | 2.58 | 2.61 | 2.58 | 2.61 | 2.58 |
| 2017 | -1.58 | 1.31 | 1.14 | 1.31 | 1.14 | 1.31 | 1.14 |
| 2018 | -0.56 | -0.10 | -0.31 | -0.10 | -0.31 | -0.10 | -0.31 |
| 2019 | -4.88 | -0.40 | -0.52 | -0.40 | -0.52 | -0.40 | -0.52 |
| 2020 | 0.48 | 0.18 | 0.01 | 0.18 | 0.01 | 0.18 | 0.01 |
| 2021 | -1.69 | 0.03 | -0.20 | 0.03 | -0.20 | 0.03 | -0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.32

- Top 1% of name-days: 123% of the gross P&L (44% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.38% against 1.42%).
- Against the market: long side -0.02% a year (Sharpe -0.00), short side 1.44% (Sharpe 0.27; positive = its names lagged the market); long share -1%. Raw: long 0.95%, short 0.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.75% | 0.27 | 0.04 |
| mid | 66% | 0.94% | 0.32 | 0.04 |
| high | -19% | -0.27% | -0.09 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GILD@2004-01-02 | GILD | -0.653% | -46.0% | 456 |
| ESPR@2013-06-26 | ESPR | 0.472% | 33.2% | 407 |
| ALNY@2004-05-28 | ALNY | -0.439% | -30.9% | 456 |
| BIIB@2004-01-02 | BIIB | -0.342% | -24.0% | 456 |
| PTLA@2013-05-22 |  | 0.340% | 24.0% | 312 |
| HRTX@2014-01-23 | HRTX | -0.323% | -22.7% | 398 |
| IMMU@2004-01-02 | IMMU | 0.288% | 20.3% | 106 |
| MRK@2004-01-02 | MRK | 0.268% | 18.9% | 456 |
| TGTX@2013-05-30 | TGTX | -0.267% | -18.8% | 373 |
| CHRS@2014-11-06 | CHRS | 0.260% | 18.3% | 398 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | ESPR@2013-06-26 | ESPR | -0.22989 | -20.3% | 4.6673% | 32.9% |  |
| 2020-06-16 | LLY@2004-01-02 | LLY | 0.21197 | 15.7% | 3.3237% | 23.4% |  |
| 2020-03-17 | ESPR@2013-06-26 | ESPR | -0.23278 | 12.8% | -2.9692% | -20.9% |  |
| 2020-02-24 | EPZM@2013-05-31 | EPZM | -0.22167 | -13.0% | 2.8867% | 20.3% |  |
| 2018-11-09 | CHRS@2014-11-06 | CHRS | -0.17293 | -15.7% | 2.7179% | 19.2% |  |
| 2020-03-09 | ESPR@2013-06-26 | ESPR | -0.23920 | -11.1% | 2.6593% | 18.7% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.17877 | 14.3% | 2.5583% | 18.0% |  |
| 2020-03-19 | ESPR@2013-06-26 | ESPR | -0.22943 | 10.0% | -2.3025% | -16.2% |  |
| 2020-03-13 | PFE@2004-01-02 | PFE | -0.23743 | 9.0% | -2.1276% | -15.0% |  |
| 2018-08-27 | ALNY@2004-05-28 | ALNY | -0.13093 | 16.2% | -2.1247% | -15.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | -0.41 | -0.48 |

## Trials

Trials in this window, every evaluation counted: **76,134**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
