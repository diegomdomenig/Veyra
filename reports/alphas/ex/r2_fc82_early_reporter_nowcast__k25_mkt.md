# r2_fc82_early_reporter_nowcast__k25_mkt

The main with the 25 nearest peers (plateau); while the firm waits for its own release of that quarter (at most 10 sessions after its expected release date); other names neutral; no position on sessions with fewer than 30 live names; neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 25% / 6% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.77 |
| IC t-stat (Newey-West, 10 lags) | 5.10 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0156 / 5.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.90 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 1.23% |
| daily turnover | 7.8% |
| cost-model cost a year | 2.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.10% / 0.36% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 85% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.89.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.85 | 0.59 |
| residual Sharpe after momentum and reversal | 0.89 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.62 |
| rank IC x 100 | 0.39 | 0.39 |
| IC t-stat | 5.10 | 4.44 |
| P&L t-stat, gross, unsmoothed | 2.90 | 1.94 |
| Sharpe, gross, best-net half-life | 0.70 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.20 |
| best-net half-life | 10 | 10 |
| style R² | 0.36 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.85 | **0.89** | 0.21 | -0.20 | 0.05 |
| unsmoothed (h0) | 0.85 | 0.89 | 0.21 | -0.20 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.12 | 0.13 | 0.03 | -0.02 | 0.10 | 0.42 | 0.02 | 0.41 | 0.02 | -0.35 | -0.33 | -0.26 | -0.24 | 0.35 | 0.36 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.18 | 0.85 | 1.21% | 4.22% | 33.5% |
| 2 | 0.20 | 0.69 | 1.15% | 2.64% | 21.0% |
| 5 | 0.35 | 0.81 | 1.55% | 1.79% | 14.2% |
| 10 | 0.35 | 0.70 | 1.23% | 0.98% | 7.8% |
| 20 | 0.33 | 0.59 | 1.10% | 0.63% | 5.0% |
| 40 | 0.31 | 0.52 | 1.03% | 0.44% | 3.5% |
| 60 | 0.26 | 0.45 | 0.88% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.29 | 0.27 | 0.23 | 0.24 | 0.23 | 0.19 | 0.21 | 0.13 | 0.10 | 0.16 | 0.20 | 0.24 | 0.23 | 0.24 | 0.21 | 0.18 | 0.15 | 0.13 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.94 | 0.10 | 0.94 | 0.10 | 1.40 | 1.00 |
| 2013 | 0.07 | 0.19 | -0.86 | 0.19 | -0.86 | 0.07 | -0.60 |
| 2014 | 0.43 | 1.26 | 0.27 | 1.26 | 0.27 | 1.05 | 0.52 |
| 2015 | 0.05 | -0.92 | -1.63 | -0.92 | -1.63 | 0.03 | -0.29 |
| 2016 | 0.12 | 0.74 | -0.06 | 0.74 | -0.06 | -0.73 | -1.06 |
| 2017 | 0.96 | 1.80 | 1.06 | 1.80 | 1.06 | 2.21 | 1.82 |
| 2018 | 0.78 | 2.71 | 2.00 | 2.71 | 2.00 | 3.12 | 2.73 |
| 2019 | 0.49 | 0.55 | -0.17 | 0.55 | -0.17 | -0.05 | -0.43 |
| 2020 | 0.82 | 1.04 | 0.67 | 1.04 | 0.67 | 1.53 | 1.29 |
| 2021 | 0.19 | 0.56 | -0.03 | 0.56 | -0.03 | -0.96 | -1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.85

- Top 1% of name-days: 24% of the gross P&L (25% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 5.85% against 5.64%).
- Against the market: long side 3.77% a year (Sharpe 0.74), short side 1.86% (Sharpe 0.38; positive = its names lagged the market); long share 67%. Raw: long 10.17%, short -4.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.35% | 0.10 | 0.25 |
| mid | 48% | 2.69% | 0.75 | 0.26 |
| high | 46% | 2.60% | 0.74 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PIR@2004-01-02 | PIR | -0.421% | -7.5% | 377 |
| PSMT@2004-01-02 | PSMT | 0.314% | 5.6% | 696 |
| VRNT@2004-01-02 | VRNT | 0.312% | 5.5% | 1179 |
| HOME@2016-08-04 | HOME | -0.296% | -5.2% | 247 |
| PLAY@2014-10-10 | PLAY | 0.256% | 4.5% | 706 |
| STZ@2004-01-02 | STZ | -0.253% | -4.5% | 624 |
| TOWR@2010-10-15 | TOWR | 0.245% | 4.3% | 130 |
| GES@2004-01-02 | GES | -0.233% | -4.1% | 1079 |
| HLF@2004-12-16 | HLF | 0.226% | 4.0% | 544 |
| LW@2016-11-10 | LW | 0.209% | 3.7% | 222 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.04193 | 124.5% | -5.2194% | -9.3% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.03915 | 69.1% | -2.7057% | -4.8% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.03165 | 76.6% | 2.4238% | 4.3% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.03409 | 69.6% | 2.3736% | 4.2% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.02657 | 62.1% | 1.6502% | 2.9% |  |
| 2012-06-29 | STZ@2004-01-02 | STZ | -0.05937 | 24.4% | -1.4460% | -2.6% |  |
| 2019-06-13 | RRGB@2004-01-02 | RRGB | 0.04573 | 31.5% | 1.4404% | 2.6% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.02508 | 57.1% | 1.4327% | 2.5% |  |
| 2020-03-18 | GES@2004-01-02 | GES | -0.03648 | -38.1% | 1.3889% | 2.5% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.02408 | -57.2% | -1.3764% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.42 | 0.63 |

## Trials

Trials in this window, every evaluation counted: **90,722**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
