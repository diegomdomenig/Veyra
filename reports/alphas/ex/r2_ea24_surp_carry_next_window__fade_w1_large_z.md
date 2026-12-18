# r2_ea24_surp_carry_next_window__fade_w1_large_z

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; minus EA1's SZ in W(1), more liquid half (63-session dollar volume rank through t-1), z-scored.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 23% / 5% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.22 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0031 / 0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.12 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -2.71 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 38.3% |
| cost-model cost a year | 26.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.30% / 2.63% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 40% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.36.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.63 | 0.50 |
| residual Sharpe after momentum and reversal | 0.66 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.51 |
| rank IC x 100 | 0.09 | 0.03 |
| IC t-stat | 1.22 | 0.37 |
| P&L t-stat, gross, unsmoothed | 2.12 | 1.62 |
| Sharpe, gross, best-net half-life | 0.63 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.11 |
| best-net half-life | 0 | 2 |
| style R² | 0.01 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.63 | **0.66** | -0.11 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.63 | 0.66 | -0.11 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.04 | 0.01 | 0.02 | -0.02 | -0.00 | -0.07 | 0.00 | -0.00 | 0.02 | 0.04 | 0.02 | 0.03 | 0.03 | -0.02 | 0.01 | -0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.63 | -0.08% | 4.83% | 38.3% |
| 2 | -0.27 | 0.18 | -1.49% | 2.35% | 18.6% |
| 5 | -0.47 | 0.02 | -1.75% | 1.66% | 13.2% |
| 10 | -0.56 | -0.09 | -1.93% | 1.42% | 11.3% |
| 20 | -1.01 | -0.69 | -2.33% | 0.54% | 4.3% |
| 40 | -0.91 | -0.61 | -1.89% | 0.41% | 3.3% |
| 60 | -0.85 | -0.57 | -1.71% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.05 | -0.04 | -0.00 | -0.08 | 0.02 | 0.02 | -0.03 | -0.03 | 0.02 | -0.20 | -0.08 | -0.15 | -0.16 | -0.10 | -0.19 | -0.15 | -0.09 | -0.13 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.08 | -0.03 | -0.39 | -0.03 | -0.39 | -0.03 | -0.39 |
| 2014 | -0.24 | 1.16 | 0.49 | 1.16 | 0.49 | 1.16 | 0.49 |
| 2015 | 0.16 | 0.47 | -0.32 | 0.47 | -0.32 | 0.47 | -0.32 |
| 2016 | 0.36 | 0.48 | -0.23 | 0.48 | -0.23 | 0.48 | -0.23 |
| 2017 | 0.17 | 1.09 | 0.43 | 1.09 | 0.43 | 1.09 | 0.43 |
| 2018 | 0.31 | 0.86 | 0.15 | 0.86 | 0.15 | 0.86 | 0.15 |
| 2019 | -0.09 | 0.20 | -0.54 | 0.20 | -0.54 | 0.20 | -0.54 |
| 2020 | 0.11 | 0.66 | 0.06 | 0.66 | 0.06 | 0.66 | 0.06 |
| 2021 | -0.01 | 0.77 | -0.11 | 0.77 | -0.11 | 0.77 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.63

- Top 1% of name-days: 50% of the gross P&L (23% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 4.51% against 4.84%).
- Against the market: long side 2.30% a year (Sharpe 0.38), short side 2.63% (Sharpe 0.42; positive = its names lagged the market); long share 47%. Raw: long 5.79%, short -0.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | -25% | -1.21% | -0.25 | 0.11 |
| high | 125% | 6.04% | 0.93 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPLK@2012-04-19 | SPLK | 0.626% | 12.9% | 65 |
| NVDA@2004-01-02 | NVDA | -0.522% | -10.8% | 85 |
| SFIX@2017-11-17 | SFIX | 0.481% | 9.9% | 1 |
| ATHN@2007-09-20 |  | 0.474% | 9.8% | 88 |
| FOSL@2004-01-02 | FOSL | 0.440% | 9.1% | 48 |
| FD@2004-01-02 | M | -0.436% | -9.0% | 38 |
| BBY@2004-01-02 | BBY | -0.435% | -9.0% | 26 |
| URBN@2004-01-02 | URBN | -0.353% | -7.3% | 39 |
| TLRY@2018-07-19 | TLRY | -0.327% | -6.8% | 6 |
| RETA@2016-05-26 | RETA | 0.310% | 6.4% | 19 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-27 | STNE@2018-10-25 | STNE | 0.17800 | 27.4% | 4.8734% | 10.1% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | 0.12238 | 39.2% | 4.8022% | 9.9% |  |
| 2016-08-11 | FD@2004-01-02 | M | -0.20338 | 17.1% | -3.4754% | -7.2% |  |
| 2016-11-11 | NVDA@2004-01-02 | NVDA | -0.10908 | 29.8% | -3.2513% | -6.7% |  |
| 2019-11-12 | DXC@2017-04-03 | DXC | -0.16319 | 19.9% | -3.2472% | -6.7% |  |
| 2020-06-03 | AEOS@2004-01-02 | AEO | 0.19311 | 14.7% | 2.8338% | 5.9% |  |
| 2018-08-10 | PANL@2004-01-02 | OLED | -0.20675 | 13.5% | -2.8003% | -5.8% |  |
| 2020-05-29 | ZS@2018-03-16 | ZS | -0.09360 | 29.4% | -2.7523% | -5.7% |  |
| 2016-08-10 | SPWRA@2008-09-30 | SPWR | 0.09031 | -30.2% | -2.7312% | -5.7% |  |
| 2020-08-11 | GEB@2004-01-02 | INO | 0.11238 | -23.0% | -2.5861% | -5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.01 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **62,904**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
