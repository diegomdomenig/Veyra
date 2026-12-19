# r2_fc82_early_reporter_nowcast__z_mkt

N = mean clipped (+-3) revenue_sue of the firm's 15 KNN peers (D10) whose latest released quarter ends within 45 days of its expected period end (at least 3), each dated at the peer's own release; while the firm waits for its own release of that quarter (at most 10 sessions after its expected release date); other names neutral; no position on sessions with fewer than 30 live names; z transform; neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.05 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 25% / 0% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.86 |
| IC t-stat (Newey-West, 10 lags) | 4.97 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0148 / 4.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.00 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -2.10 |
| annual return, net of 5 bps | 2.52% |
| daily turnover | 29.2% |
| cost-model cost a year | 22.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.69% / 2.67% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 67% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.91.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.86 | 0.60 |
| residual Sharpe after momentum and reversal | 0.91 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.70 |
| rank IC x 100 | 0.39 | 0.40 |
| IC t-stat | 4.97 | 4.20 |
| P&L t-stat, gross, unsmoothed | 3.00 | 1.95 |
| Sharpe, gross, best-net half-life | 0.86 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.16 |
| best-net half-life | 0 | 0 |
| style R² | 0.17 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.86 | **0.91** | 0.27 | -0.28 | 0.07 |
| unsmoothed (h0) | 0.86 | 0.91 | 0.27 | -0.28 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.04 | 0.09 | 0.12 | -0.11 | 0.04 | 0.20 | 0.26 | 0.17 | -0.00 | -0.16 | -0.16 | -0.19 | -0.10 | 0.15 | 0.17 | 0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.34 | 0.86 | 2.52% | 3.68% | 29.2% |
| 2 | 0.23 | 0.64 | 1.42% | 2.38% | 18.9% |
| 5 | 0.30 | 0.72 | 1.39% | 1.76% | 14.0% |
| 10 | 0.28 | 0.65 | 1.14% | 1.30% | 10.3% |
| 20 | 0.27 | 0.49 | 1.05% | 0.57% | 4.5% |
| 40 | 0.29 | 0.47 | 1.10% | 0.42% | 3.3% |
| 60 | 0.27 | 0.44 | 1.04% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.33 | 0.31 | 0.25 | 0.20 | 0.17 | 0.17 | 0.14 | 0.12 | 0.16 | 0.21 | 0.17 | 0.17 | 0.26 | 0.22 | 0.23 | 0.15 | 0.19 | 0.14 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.90 | 0.18 | 0.90 | 0.18 | 0.90 | 0.18 |
| 2013 | 0.08 | -0.21 | -1.06 | -0.21 | -1.06 | -0.21 | -1.06 |
| 2014 | 0.45 | 1.65 | 0.90 | 1.65 | 0.90 | 1.65 | 0.90 |
| 2015 | 0.27 | 0.73 | 0.13 | 0.73 | 0.13 | 0.73 | 0.13 |
| 2016 | -0.06 | 0.91 | 0.29 | 0.91 | 0.29 | 0.91 | 0.29 |
| 2017 | 0.78 | 1.76 | 1.11 | 1.76 | 1.11 | 1.76 | 1.11 |
| 2018 | 0.59 | 1.82 | 1.14 | 1.82 | 1.14 | 1.82 | 1.14 |
| 2019 | 0.58 | 0.47 | -0.09 | 0.47 | -0.09 | 0.47 | -0.09 |
| 2020 | 0.75 | 0.78 | 0.51 | 0.78 | 0.51 | 0.78 | 0.51 |
| 2021 | 0.36 | 0.70 | 0.24 | 0.70 | 0.24 | 0.70 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.86

- Top 1% of name-days: 37% of the gross P&L (25% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 7.09% against 6.36%).
- Against the market: long side 3.69% a year (Sharpe 0.70), short side 2.67% (Sharpe 0.48; positive = its names lagged the market); long share 58%. Raw: long 7.41%, short -1.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.92% | 0.27 | 0.19 |
| mid | 23% | 1.49% | 0.36 | 0.21 |
| high | 62% | 3.95% | 1.05 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOME@2016-08-04 | HOME | -0.540% | -8.5% | 217 |
| GES@2004-01-02 | GES | -0.364% | -5.7% | 990 |
| ZUMZ@2005-05-06 | ZUMZ | -0.271% | -4.3% | 479 |
| AIR@2004-01-02 | AIR | 0.262% | 4.1% | 25 |
| LW@2016-11-10 | LW | 0.236% | 3.7% | 54 |
| STZ@2004-01-02 | STZ | 0.236% | 3.7% | 226 |
| ULTA@2007-10-25 | ULTA | 0.234% | 3.7% | 922 |
| CIEN@2004-01-02 | CIEN | 0.230% | 3.6% | 1105 |
| VEEV@2013-10-16 | VEEV | 0.228% | 3.6% | 493 |
| YEXT@2017-04-13 | YEXT | -0.224% | -3.5% | 228 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.06899 | 124.5% | -8.5886% | -13.5% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.03823 | 76.6% | 2.9279% | 4.6% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.04835 | -57.2% | -2.7638% | -4.3% |  |
| 2016-01-11 | SHLM@2004-01-02 | SHLM | -0.10807 | -24.9% | 2.6896% | 4.2% |  |
| 2020-03-18 | GES@2004-01-02 | GES | -0.05685 | -38.1% | 2.1645% | 3.4% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.03152 | 62.1% | 1.9576% | 3.1% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | 0.04541 | -40.8% | -1.8524% | -2.9% |  |
| 2018-06-12 | LE@2014-04-07 | LE | -0.06390 | 27.2% | -1.7403% | -2.7% |  |
| 2020-03-17 | COUP@2016-10-06 | COUP | 0.06159 | 25.2% | 1.5496% | 2.4% |  |
| 2021-06-10 | GME@2004-01-02 | GME | -0.05553 | -27.2% | 1.5082% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.40 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **90,337**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
