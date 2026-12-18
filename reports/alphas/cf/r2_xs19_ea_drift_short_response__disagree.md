# r2_xs19_ea_drift_short_response__disagree

SEC seasonal surprise S (XS18's mean z of a new eps_sue / revenue_sue) from a+3, conf = -sign(S) rk(AS), AS = mean abnormal FINRA short ratio Z_63(q*) over the trade dates a .. a+2; releases with conf < 0 only (shorts acted against the surprise), S decayed over 30 sessions.

Family XS, catalogue idea XS19; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.24** |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.31 / -0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.32 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 431% / 23% / -50% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 1.68 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0060 / 1.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.31 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.97 |
| Sharpe, net, traded one session later | -0.85 |
| Sharpe, net of the cost model ($100M) | -2.00 |
| annual return, net of 5 bps | -3.62% |
| daily turnover | 15.4% |
| cost-model cost a year | 6.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.84% / -0.59% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.24 | -0.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.24 | -0.26 |
| residual Sharpe after momentum and reversal | -0.31 | -0.45 |
| Sharpe, gross, returns clipped at ±30% | -0.32 | -0.32 |
| rank IC x 100 | 0.18 | 0.24 |
| IC t-stat | 1.68 | 1.80 |
| P&L t-stat, gross, unsmoothed | -0.31 | -0.34 |
| Sharpe, gross, best-net half-life | -0.33 | -0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 | -0.77 |
| best-net half-life | 2 | 2 |
| style R² | 0.26 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.24 | **-0.31** | 0.15 | 0.14 | 0.04 |
| unsmoothed (h0) | -0.24 | -0.31 | 0.15 | 0.14 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.12 | 0.22 | 0.09 | -0.01 | -0.07 | 0.13 | -0.05 | 0.20 | 0.01 | -0.19 | -0.31 | -0.16 | -0.22 | 0.33 | 0.26 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.97 | -0.24 | -4.58% | 3.18% | 25.3% |
| 2 | -0.84 | -0.33 | -3.62% | 1.94% | 15.4% |
| 5 | -0.94 | -0.52 | -3.40% | 1.25% | 9.9% |
| 10 | -1.15 | -0.81 | -3.65% | 0.83% | 6.5% |
| 20 | -1.21 | -0.93 | -3.64% | 0.59% | 4.7% |
| 40 | -1.25 | -1.00 | -3.59% | 0.47% | 3.7% |
| 60 | -1.25 | -1.01 | -3.55% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.10 | 0.16 | 0.08 | 0.15 | 0.12 | 0.15 | 0.09 | 0.03 | -0.02 | -0.02 | 0.06 | 0.02 | -0.02 | -0.04 | -0.03 | -0.03 | 0.03 | -0.02 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.28 | 0.04 | -0.66 | 0.04 | -0.66 | -0.06 | -0.54 |
| 2023 | 0.09 | -0.57 | -1.33 | -0.57 | -1.33 | -0.65 | -1.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.24

- Top 1% of name-days: 431% of the gross P&L (23% of the absolute contributions); top 10 names: -50%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -1.47% against -1.15%).
- Against the market: long side -0.97% a year (Sharpe -0.22), short side -0.15% (Sharpe -0.05; positive = its names lagged the market); long share 86%. Raw: long -0.07%, short -1.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | 0.15% | 0.06 | 0.31 |
| mid | 167% | -1.92% | -0.77 | 0.30 |
| high | -53% | 0.61% | 0.19 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DCT@2020-08-14 | DCT | -1.004% | 87.5% | 90 |
| PD@2019-04-11 | PD | -0.776% | 67.5% | 107 |
| BRZE@2021-11-17 | BRZE | 0.656% | -57.1% | 42 |
| ACCD@2020-07-02 | ACCD | 0.544% | -47.3% | 210 |
| AZZ@2004-01-02 | AZZ | 0.540% | -47.0% | 120 |
| GME@2004-01-02 | GME | 0.534% | -46.5% | 94 |
| BBBY@2004-01-02 | BBBY | 0.534% | -46.5% | 15 |
| AMBA@2012-10-10 | AMBA | -0.452% | 39.4% | 102 |
| FCEL@2004-01-02 | FCEL | 0.428% | -37.3% | 20 |
| WGO@2004-01-02 | WGO | -0.427% | 37.2% | 139 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.01939 | 81.7% | 1.5846% | -69.4% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | 0.01980 | -50.6% | -1.0024% | 43.9% |  |
| 2023-05-02 | FCBP@2004-01-02 | PACW | 0.03306 | -27.8% | -0.9186% | 40.2% |  |
| 2023-10-18 | APLD@2022-04-13 | APLD | 0.07521 | -11.1% | -0.8333% | 36.5% |  |
| 2023-10-20 | APLD@2022-04-13 | APLD | 0.11823 | -6.4% | -0.7552% | 33.1% |  |
| 2022-10-21 | SGH@2017-05-24 | SGH | -0.10282 | 6.8% | -0.7001% | 30.7% |  |
| 2022-10-18 | AZZ@2004-01-02 | AZZ | 0.09279 | 7.4% | 0.6841% | -30.0% |  |
| 2022-10-25 | BBBY@2004-01-02 | BBBY | -0.02693 | 24.2% | -0.6512% | 28.5% |  |
| 2023-04-27 | HELE@2004-01-02 | HELE | -0.03065 | 19.5% | -0.5973% | 26.2% |  |
| 2023-10-12 | LW@2016-11-10 | LW | 0.06020 | -8.4% | -0.5073% | 22.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.06 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **2,556**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
