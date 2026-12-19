# r2_fc82_early_reporter_nowcast__comb

Mean of the revenue_sue and eps_sue nowcasts (either alone where only one exists); while the firm waits for its own release of that quarter (at most 10 sessions after its expected release date); other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC82; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 28% / 59% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.49 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.36 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / -0.23% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 67% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.33 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.42 | 0.33 |
| residual Sharpe after momentum and reversal | 0.38 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.37 |
| rank IC x 100 | 0.10 | 0.13 |
| IC t-stat | 1.49 | 1.90 |
| P&L t-stat, gross, unsmoothed | 1.36 | 1.06 |
| Sharpe, gross, best-net half-life | 0.40 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | -0.01 |
| best-net half-life | 40 | 40 |
| style R² | 0.26 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.42 | **0.38** | 0.13 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.42 | 0.38 | 0.13 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | 0.17 | 0.07 | -0.08 | 0.09 | 0.35 | -0.09 | 0.31 | 0.03 | -0.28 | -0.24 | -0.22 | -0.21 | 0.32 | 0.26 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.42 | -1.91% | 4.45% | 35.3% |
| 2 | -0.23 | 0.28 | -1.28% | 2.68% | 21.3% |
| 5 | -0.29 | 0.23 | -1.19% | 1.95% | 15.5% |
| 10 | -0.25 | 0.31 | -0.74% | 1.42% | 11.2% |
| 20 | 0.03 | 0.40 | 0.08% | 0.62% | 4.9% |
| 40 | 0.09 | 0.40 | 0.20% | 0.46% | 3.7% |
| 60 | 0.05 | 0.34 | 0.13% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.07 | 0.09 | 0.09 | 0.15 | 0.13 | 0.15 | 0.13 | 0.10 | 0.08 | 0.09 | 0.10 | 0.10 | 0.12 | 0.09 | 0.11 | 0.11 | 0.13 | 0.07 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | -0.10 | -1.06 | -0.10 | -1.06 | 0.63 | 0.24 |
| 2013 | 0.39 | 1.75 | 0.80 | 1.75 | 0.80 | 0.92 | 0.50 |
| 2014 | -0.15 | 0.78 | 0.02 | 0.78 | 0.02 | 0.46 | 0.06 |
| 2015 | 0.09 | -0.40 | -1.24 | -0.40 | -1.24 | -0.23 | -0.50 |
| 2016 | -0.24 | 0.68 | 0.08 | 0.68 | 0.08 | -1.01 | -1.33 |
| 2017 | 0.49 | 1.22 | 0.40 | 1.22 | 0.40 | 2.25 | 1.91 |
| 2018 | 0.38 | 0.47 | -0.24 | 0.47 | -0.24 | 1.83 | 1.43 |
| 2019 | 0.27 | -0.09 | -0.72 | -0.09 | -0.72 | 0.66 | 0.33 |
| 2020 | 0.09 | 0.08 | -0.45 | 0.08 | -0.45 | 0.76 | 0.51 |
| 2021 | -0.21 | 0.12 | -0.64 | 0.12 | -0.64 | -0.93 | -1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.42

- Top 1% of name-days: 78% of the gross P&L (28% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 2.95% against 2.71%).
- Against the market: long side 1.61% a year (Sharpe 0.29), short side 1.08% (Sharpe 0.18; positive = its names lagged the market); long share 60%. Raw: long 5.44%, short -2.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.19% | 0.22 | 0.20 |
| mid | 1% | 0.01% | 0.00 | 0.21 |
| high | 56% | 1.50% | 0.43 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOME@2016-08-04 | HOME | -0.852% | -31.5% | 217 |
| SIG@2004-11-16 | SIG | 0.697% | 25.8% | 917 |
| SHLM@2004-01-02 | SHLM | 0.523% | 19.3% | 36 |
| CIEN@2004-01-02 | CIEN | 0.465% | 17.2% | 1101 |
| RH@2012-11-02 | RH | 0.412% | 15.2% | 718 |
| FIZ@2004-01-02 | FIZZ | 0.355% | 13.1% | 606 |
| ANF@2004-01-02 | ANF | -0.353% | -13.1% | 308 |
| GME@2004-01-02 | GME | 0.353% | 13.0% | 866 |
| SAIC@2013-09-30 | SAIC | 0.319% | 11.8% | 778 |
| MFRM@2011-11-18 | MFRM | -0.314% | -11.6% | 402 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.05701 | 124.5% | -7.0973% | -26.3% |  |
| 2016-01-11 | SHLM@2004-01-02 | SHLM | -0.24589 | -24.9% | 6.1193% | 22.6% |  |
| 2020-03-19 | HOME@2016-08-04 | HOME | 0.09160 | 37.8% | 3.4658% | 12.8% |  |
| 2020-03-18 | HOME@2016-08-04 | HOME | 0.09424 | -34.8% | -3.2796% | -12.1% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.04981 | -57.2% | -2.8477% | -10.5% |  |
| 2020-03-13 | CTRN@2005-05-18 | CTRN | 0.09614 | 29.3% | 2.8189% | 10.4% |  |
| 2021-09-10 | FIZ@2004-01-02 | FIZZ | 0.21362 | 12.3% | 2.6297% | 9.7% |  |
| 2020-03-23 | SIG@2004-11-16 | SIG | -0.10226 | -24.5% | 2.5102% | 9.3% |  |
| 2020-03-18 | SIG@2004-11-16 | SIG | -0.07459 | -33.0% | 2.4635% | 9.1% |  |
| 2021-06-10 | GME@2004-01-02 | GME | -0.08370 | -27.2% | 2.2732% | 8.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.04 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **89,847**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
