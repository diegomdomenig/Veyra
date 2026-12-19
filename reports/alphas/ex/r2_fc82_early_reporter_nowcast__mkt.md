# r2_fc82_early_reporter_nowcast__mkt

N = mean clipped (+-3) revenue_sue of the firm's 15 KNN peers (D10) whose latest released quarter ends within 45 days of its expected period end (at least 3), each dated at the peer's own release; while the firm waits for its own release of that quarter (at most 10 sessions after its expected release date); other names neutral; no position on sessions with fewer than 30 live names; neutralised to market + style (N is partly industry-wide).

Family FU-C, catalogue idea FC82; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.04 / 1.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 24% / 3% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.80 |
| IC t-stat (Newey-West, 10 lags) | 4.73 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0144 / 4.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.11 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -2.34 |
| annual return, net of 5 bps | 1.92% |
| daily turnover | 29.1% |
| cost-model cost a year | 22.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.30% / 2.45% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 67% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.43.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.85 | 0.58 |
| residual Sharpe after momentum and reversal | 0.91 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 0.67 |
| rank IC x 100 | 0.39 | 0.42 |
| IC t-stat | 4.73 | 4.53 |
| P&L t-stat, gross, unsmoothed | 3.11 | 1.96 |
| Sharpe, gross, best-net half-life | 0.85 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.10 |
| best-net half-life | 0 | 40 |
| style R² | 0.17 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.85 | **0.91** | 0.23 | -0.26 | 0.07 |
| unsmoothed (h0) | 0.85 | 0.91 | 0.23 | -0.26 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.03 | 0.07 | 0.12 | -0.10 | 0.05 | 0.18 | 0.27 | 0.16 | 0.01 | -0.15 | -0.15 | -0.19 | -0.08 | 0.14 | 0.17 | 0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 0.85 | 1.92% | 3.67% | 29.1% |
| 2 | 0.20 | 0.66 | 1.12% | 2.39% | 18.9% |
| 5 | 0.23 | 0.69 | 0.96% | 1.77% | 14.0% |
| 10 | 0.24 | 0.65 | 0.89% | 1.31% | 10.4% |
| 20 | 0.25 | 0.48 | 0.85% | 0.56% | 4.5% |
| 40 | 0.26 | 0.46 | 0.90% | 0.42% | 3.3% |
| 60 | 0.24 | 0.42 | 0.84% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.31 | 0.27 | 0.21 | 0.16 | 0.17 | 0.16 | 0.14 | 0.12 | 0.15 | 0.21 | 0.20 | 0.20 | 0.27 | 0.23 | 0.24 | 0.18 | 0.17 | 0.17 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.04 | 0.26 | 1.04 | 0.26 | 1.04 | 0.26 |
| 2013 | 0.10 | -0.11 | -1.04 | -0.11 | -1.04 | -0.11 | -1.04 |
| 2014 | 0.40 | 1.52 | 0.72 | 1.52 | 0.72 | 1.52 | 0.72 |
| 2015 | 0.17 | 0.32 | -0.30 | 0.32 | -0.30 | 0.32 | -0.30 |
| 2016 | -0.03 | 0.85 | 0.17 | 0.85 | 0.17 | 0.85 | 0.17 |
| 2017 | 0.70 | 1.48 | 0.79 | 1.48 | 0.79 | 1.48 | 0.79 |
| 2018 | 0.67 | 1.63 | 0.93 | 1.63 | 0.93 | 1.63 | 0.93 |
| 2019 | 0.77 | 0.86 | 0.22 | 0.86 | 0.22 | 0.86 | 0.22 |
| 2020 | 0.82 | 0.54 | 0.25 | 0.54 | 0.25 | 0.54 | 0.25 |
| 2021 | 0.10 | 1.33 | 0.78 | 1.33 | 0.78 | 1.33 | 0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.85

- Top 1% of name-days: 40% of the gross P&L (24% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 6.40% against 5.76%).
- Against the market: long side 3.30% a year (Sharpe 0.70), short side 2.45% (Sharpe 0.46; positive = its names lagged the market); long share 57%. Raw: long 7.02%, short -1.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.80% | 0.22 | 0.20 |
| mid | 20% | 1.18% | 0.32 | 0.21 |
| high | 66% | 3.78% | 1.15 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOME@2016-08-04 | HOME | -0.483% | -8.4% | 217 |
| GES@2004-01-02 | GES | -0.332% | -5.8% | 990 |
| AIR@2004-01-02 | AIR | 0.276% | 4.8% | 25 |
| ULTA@2007-10-25 | ULTA | 0.241% | 4.2% | 922 |
| ZUMZ@2005-05-06 | ZUMZ | -0.239% | -4.1% | 479 |
| PSMT@2004-01-02 | PSMT | 0.238% | 4.1% | 260 |
| RAD@2004-01-02 | RAD | 0.237% | 4.1% | 213 |
| STZ@2004-01-02 | STZ | 0.219% | 3.8% | 226 |
| GEF@2004-01-02 | GEF | -0.217% | -3.8% | 1152 |
| AVAV@2007-01-23 | AVAV | 0.213% | 3.7% | 1095 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.05907 | 124.5% | -7.3539% | -12.8% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.03845 | 76.6% | 2.9451% | 5.1% |  |
| 2016-01-11 | SHLM@2004-01-02 | SHLM | -0.10116 | -24.9% | 2.5174% | 4.4% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.03478 | -57.2% | -1.9880% | -3.5% |  |
| 2020-03-18 | GES@2004-01-02 | GES | -0.04981 | -38.1% | 1.8965% | 3.3% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.02693 | 69.1% | -1.8613% | -3.2% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.02735 | 62.1% | 1.6984% | 3.0% |  |
| 2018-06-12 | LE@2014-04-07 | LE | -0.06097 | 27.2% | -1.6603% | -2.9% |  |
| 2019-06-13 | RRGB@2004-01-02 | RRGB | 0.04407 | 31.5% | 1.3882% | 2.4% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | 0.03113 | -40.8% | -1.2698% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.39 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **89,987**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
