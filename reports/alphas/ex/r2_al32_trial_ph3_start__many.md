# r2_al32_trial_ph3_start__many

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; control: only companies with more than 5 Phase 3 trials known in the previous 756 sessions, x = 1 / (1 + n), held 63 sessions.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.38 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 156% / 15% / 210% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.42 |
| IC t-stat (Newey-West, 10 lags) | -1.33 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0038 / -0.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.00 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.45% / -0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.48.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | -0.05 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | 0.31 | -0.05 |
| residual Sharpe after momentum and reversal | 0.45 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.12 |
| rank IC x 100 | -0.24 | 1.40 |
| IC t-stat | -1.33 | 3.52 |
| P&L t-stat, gross, unsmoothed | 1.00 | -0.17 |
| Sharpe, gross, best-net half-life | 0.30 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | -0.10 |
| best-net half-life | 2 | 10 |
| style R² | 0.10 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.31 | **0.45** | -0.20 | -0.09 | 0.05 |
| unsmoothed (h0) | 0.31 | 0.45 | -0.20 | -0.09 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.04 | -0.12 | -0.08 | 0.17 | -0.11 | -0.21 | 0.07 | -0.13 | -0.05 | 0.06 | 0.07 | 0.07 | 0.06 | -0.11 | 0.10 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.31 | 0.60% | 0.51% | 4.0% |
| 2 | 0.15 | 0.30 | 0.67% | 0.40% | 3.2% |
| 5 | 0.11 | 0.25 | 0.47% | 0.37% | 2.9% |
| 10 | 0.08 | 0.22 | 0.33% | 0.35% | 2.7% |
| 20 | 0.07 | 0.21 | 0.30% | 0.33% | 2.6% |
| 40 | 0.07 | 0.21 | 0.26% | 0.31% | 2.4% |
| 60 | 0.06 | 0.20 | 0.25% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.21 | -0.23 | -0.24 | -0.26 | -0.28 | -0.30 | -0.34 | -0.36 | -0.37 | -0.38 | -0.42 | -0.41 | -0.42 | -0.41 | -0.39 | -0.37 | -0.38 | -0.40 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 1.11 | 0.90 | 1.11 | 0.90 | 1.02 | 0.84 |
| 2013 | -0.12 | 0.53 | 0.35 | 0.53 | 0.35 | 0.59 | 0.44 |
| 2014 | -0.55 | -0.22 | -0.41 | -0.22 | -0.41 | -0.22 | -0.38 |
| 2015 | -1.03 | -0.47 | -0.69 | -0.47 | -0.69 | -0.53 | -0.72 |
| 2016 | 0.12 | -0.35 | -0.52 | -0.35 | -0.52 | -0.24 | -0.38 |
| 2017 | -0.45 | -0.41 | -0.61 | -0.41 | -0.61 | -0.40 | -0.56 |
| 2018 | 0.42 | 1.46 | 1.27 | 1.46 | 1.27 | 1.38 | 1.21 |
| 2019 | 0.39 | 0.87 | 0.72 | 0.87 | 0.72 | 0.84 | 0.71 |
| 2020 | -0.51 | -0.03 | -0.19 | -0.03 | -0.19 | -0.16 | -0.30 |
| 2021 | -0.51 | 0.43 | 0.30 | 0.43 | 0.30 | 0.54 | 0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.31

- Top 1% of name-days: 156% of the gross P&L (15% of the absolute contributions); top 10 names: 210%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.58% against 1.36%).
- Against the market: long side 1.40% a year (Sharpe 0.20), short side -0.09% (Sharpe -0.01; positive = its names lagged the market); long share 106%. Raw: long 9.27%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 1.03% | 0.37 | 0.14 |
| mid | -9% | -0.12% | -0.04 | 0.19 |
| high | 33% | 0.45% | 0.13 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LLY@2004-01-02 | LLY | 0.547% | 40.3% | 2517 |
| REGN@2004-01-02 | REGN | 0.540% | 39.8% | 2517 |
| VRTX@2004-01-02 | VRTX | 0.497% | 36.7% | 2517 |
| ABBVw@2012-12-10 | ABBV | 0.458% | 33.7% | 2035 |
| GILD@2004-01-02 | GILD | 0.420% | 31.0% | 2517 |
| CELG@2004-01-02 |  | 0.388% | 28.6% | 1992 |
| MYL@2004-01-02 |  | -0.360% | -26.5% | 2244 |
| MED@2004-01-02 | MED | 0.343% | 25.3% | 1498 |
| VNDA@2006-04-12 | VNDA | 0.334% | 24.6% | 2098 |
| MRNA@2018-12-07 | MRNA | -0.324% | -23.9% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.04303 | 63.2% | 2.7208% | 20.1% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.03856 | 61.9% | 2.3870% | 17.6% |  |
| 2021-08-09 | AXSM@2015-11-19 | AXSM | 0.03880 | -46.5% | -1.8043% | -13.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00549 | 295.4% | -1.6233% | -12.0% |  |
| 2021-03-09 | ACAD@2004-05-27 | ACAD | 0.03236 | -45.3% | -1.4676% | -10.8% |  |
| 2019-11-06 | SUPN@2012-05-01 | SUPN | 0.04110 | -31.6% | -1.2980% | -9.6% |  |
| 2016-01-21 | ALKS@2004-01-02 | ALKS | 0.02917 | -44.2% | -1.2907% | -9.5% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | 0.03275 | 38.3% | 1.2558% | 9.3% |  |
| 2016-11-01 | VRX@2004-01-02 | VRX | 0.03252 | 33.7% | 1.0974% | 8.1% |  |
| 2016-10-21 | ALKS@2004-01-02 | ALKS | 0.03579 | 27.8% | 0.9961% | 7.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.66 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **79,151**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
