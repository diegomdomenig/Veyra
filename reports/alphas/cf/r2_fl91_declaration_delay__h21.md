# r2_fl91_declaration_delay__h21

FL91 dividend declaration delay: for regular payers (>= 6 dated regular declarations in the last 630 sessions, SD of year-over-year date shifts under 6 days), E = the same quarter's declaration date last year + 364 days; with no new dividend record known, -1 from the first session after E + 7 days and -2 after E + 30, ending when a record is known or 21 sessions after the flag starts; members only, others 0, sessions with no live name NaN.

Family FL, catalogue idea FL91; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.83 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 50% / 95% |
| rank IC (1 session ahead), mean | 0.0103 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 1.39 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0049 / 0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.02 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 1.15% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 0.96% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.38.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.85 | 0.52 |
| residual Sharpe after momentum and reversal | 0.83 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.31 |
| rank IC x 100 | 1.03 | -0.26 |
| IC t-stat | 1.39 | -0.70 |
| P&L t-stat, gross, unsmoothed | 1.02 | 0.62 |
| Sharpe, gross, best-net half-life | 0.68 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.26 |
| best-net half-life | 40 | 2 |
| style R² | 0.09 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.85 | **0.83** | 0.15 | 0.05 | 0.01 |
| unsmoothed (h0) | 0.85 | 0.83 | 0.15 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | 0.02 | 0.09 | -0.08 | -0.10 | 0.11 | -0.05 | 0.09 | 0.04 | -0.23 | -0.06 | 0.07 | 0.02 | 0.05 | 0.09 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.26 | 0.85 | 2.17% | 4.73% | 37.6% |
| 2 | 0.26 | 0.62 | 2.03% | 2.53% | 20.1% |
| 5 | 0.11 | 0.41 | 0.71% | 1.63% | 12.9% |
| 10 | 0.36 | 0.63 | 1.76% | 1.10% | 8.7% |
| 20 | 0.32 | 0.58 | 1.21% | 0.73% | 5.8% |
| 40 | 0.41 | 0.68 | 1.15% | 0.49% | 3.9% |
| 60 | 0.41 | 0.69 | 0.96% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.03 | 0.61 | 0.66 | 0.87 | 0.99 | 1.26 | 0.86 | 0.68 | 0.85 | 1.69 | 1.14 | 1.17 | 0.47 | 0.14 | 0.49 | 0.73 | 0.73 | 0.60 | 0.59 | 0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 2.08 | 1.22 | 0.41 | 1.22 | 0.41 | 0.15 | -0.22 |
| 2023 | -0.06 | 0.68 | 0.19 | 0.68 | 0.19 | 1.03 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.85

- Top 1% of name-days: 66% of the gross P&L (50% of the absolute contributions); top 10 names: 95%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 5.45% against 7.14%).
- Against the market: long side 1.50% a year (Sharpe 0.43), short side 5.08% (Sharpe 0.58; positive = its names lagged the market); long share 23%. Raw: long -0.82%, short 7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.19% | 0.04 | 0.26 |
| mid | 38% | 2.72% | 0.64 | 0.30 |
| high | 59% | 4.23% | 0.61 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | 6.103% | 85.5% | 304 |
| BLI@2004-01-02 | BIG | -2.610% | -36.6% | 430 |
| PKG@2004-01-02 | PKG | 2.329% | 32.6% | 469 |
| CWH@2016-10-07 | CWH | 2.016% | 28.2% | 469 |
| BRKS@2004-01-02 | AZTA | 1.774% | 24.9% | 469 |
| CTL@2004-01-02 | LUMN | 1.082% | 15.2% | 270 |
| PRA@2004-01-02 | PRA | -1.044% | -14.6% | 469 |
| FCNCA@2004-01-02 | FCNCA | -0.996% | -14.0% | 469 |
| BER@2004-01-02 | WRB | -0.993% | -13.9% | 469 |
| HE@2004-01-02 | HE | -0.906% | -12.7% | 469 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-04-25 | FRC@2010-12-09 | FRC | -0.10588 | -49.4% | 5.2279% | 36.8% |  |
| 2023-04-28 | FRC@2010-12-09 | FRC | -0.08899 | -43.3% | 3.8529% | 27.1% |  |
| 2023-04-26 | FRC@2010-12-09 | FRC | -0.09767 | -29.8% | 2.9061% | 20.5% |  |
| 2023-05-01 | FRC@2010-12-09 |  | -0.08735 | -30.0% | 2.6204% | 18.5% |  |
| 2023-06-06 | BLI@2004-01-02 | BIG | -0.08310 | 26.8% | -2.2253% | -15.7% |  |
| 2022-09-16 | PKG@2004-01-02 | PKG | -0.18392 | -11.0% | 2.0252% | 14.3% |  |
| 2022-02-25 | FL@2004-01-02 | FL | -0.06083 | -29.8% | 1.8126% | 12.8% |  |
| 2023-12-13 | ABM@2004-01-02 | ABM | -0.09497 | 17.9% | -1.6999% | -12.0% |  |
| 2022-09-20 | PKG@2004-01-02 | PKG | -0.41298 | -3.8% | 1.5607% | 11.0% |  |
| 2022-12-15 | NUE@2004-01-02 | NUE | -0.16472 | -9.3% | 1.5400% | 10.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.22 | 0.42 | 0.72 |

## Trials

Trials in this window, every evaluation counted: **5,622**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
