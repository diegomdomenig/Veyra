# r2_fl91_declaration_delay

FL91 dividend declaration delay: for regular payers (>= 6 dated regular declarations in the last 630 sessions, SD of year-over-year date shifts under 6 days), E = the same quarter's declaration date last year + 364 days; with no new dividend record known, -1 from the first session after E + 7 days and -2 after E + 30, ending when a record is known or 63 sessions after the flag starts; members only, others 0, sessions with no live name NaN.

Family FL, catalogue idea FL91; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.13** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.10 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.17 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 35% / 87% |
| rank IC (1 session ahead), mean | 0.0102 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 1.67 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0555 / 1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.92 |
| Sharpe, net, traded one session later | 0.94 |
| Sharpe, net of the cost model ($100M) | 0.69 |
| annual return, net of 5 bps | 2.94% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 3.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.73 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.64 | 0.32 |
| residual Sharpe after momentum and reversal | 1.10 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 0.70 |
| rank IC x 100 | 1.02 | 0.13 |
| IC t-stat | 1.67 | 0.32 |
| P&L t-stat, gross, unsmoothed | 0.96 | 0.51 |
| Sharpe, gross, best-net half-life | 1.13 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.92 | 0.59 |
| best-net half-life | 60 | 40 |
| style R² | 0.10 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.13 | **1.10** | 0.09 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.64 | 0.62 | 0.15 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.08 | 0.01 | 0.08 | -0.07 | -0.12 | 0.14 | -0.04 | 0.10 | 0.03 | -0.19 | -0.08 | 0.08 | 0.04 | 0.07 | 0.10 | 1.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.64 | 0.65% | 3.75% | 29.8% |
| 2 | 0.24 | 0.59 | 1.57% | 2.00% | 15.9% |
| 5 | 0.31 | 0.57 | 1.84% | 1.34% | 10.7% |
| 10 | 0.38 | 0.60 | 2.03% | 0.95% | 7.5% |
| 20 | 0.54 | 0.75 | 2.45% | 0.67% | 5.3% |
| 40 | 0.86 | 1.06 | 3.10% | 0.49% | 3.9% |
| 60 | 0.92 | 1.13 | 2.94% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.02 | 0.46 | 0.59 | 0.72 | 0.76 | 0.72 | 0.56 | 0.33 | 0.31 | 0.88 | 0.42 | 0.49 | -0.05 | -0.42 | -0.11 | 0.22 | 0.14 | 0.03 | 0.02 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 2.27 | 0.75 | 0.44 | 1.34 | 0.59 | 0.75 | 0.44 |
| 2023 | -0.24 | 1.41 | 1.24 | 0.20 | -0.24 | 1.41 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.13

- Top 1% of name-days: 63% of the gross P&L (35% of the absolute contributions); top 10 names: 87%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 3.66% against 3.61%).
- Against the market: long side 0.40% a year (Sharpe 0.15), short side 3.21% (Sharpe 0.82; positive = its names lagged the market); long share 11%. Raw: long 1.30%, short 2.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 2.03% | 0.79 | 0.29 |
| mid | 10% | 0.35% | 0.24 | 0.31 |
| high | 34% | 1.22% | 0.62 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTL@2004-01-02 | LUMN | 1.412% | 39.2% | 291 |
| BLI@2004-01-02 | BIG | 1.204% | 33.4% | 461 |
| CWH@2016-10-07 | CWH | -0.870% | -24.1% | 501 |
| OMI@2004-01-02 | OMI | 0.798% | 22.1% | 501 |
| INTC@2004-01-02 | INTC | -0.596% | -16.5% | 501 |
| BRKS@2004-01-02 | AZTA | 0.490% | 13.6% | 501 |
| EBIX@2004-01-02 | EBIX | 0.453% | 12.5% | 482 |
| COG@2004-01-02 | CTRA | -0.371% | -10.3% | 501 |
| FRC@2010-12-09 |  | 0.319% | 8.9% | 333 |
| VTRS@2020-11-17 | VTRS | 0.282% | 7.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-02-08 | CTL@2004-01-02 | LUMN | -0.05910 | -20.8% | 1.2317% | 17.2% |  |
| 2023-08-29 | BLI@2004-01-02 | BIG | -0.04485 | 26.8% | -1.1997% | -16.7% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.01748 | 57.7% | -1.0082% | -14.1% |  |
| 2023-08-10 | EBIX@2004-01-02 | EBIX | -0.02869 | -31.9% | 0.9144% | 12.8% |  |
| 2023-11-09 | PRA@2004-01-02 | PRA | -0.03587 | -21.3% | 0.7634% | 10.6% |  |
| 2022-10-12 | OMI@2004-01-02 | OMI | -0.01980 | -35.0% | 0.6926% | 9.7% |  |
| 2023-11-14 | CWH@2016-10-07 | CWH | -0.05875 | 10.5% | -0.6147% | -8.6% |  |
| 2023-04-11 | EBIX@2004-01-02 | EBIX | -0.02644 | 22.1% | -0.5831% | -8.1% |  |
| 2023-08-30 | BLI@2004-01-02 | BIG | -0.04533 | -12.7% | 0.5752% | 8.0% |  |
| 2023-08-09 | EBIX@2004-01-02 | EBIX | -0.02894 | -17.3% | 0.5005% | 7.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.64

- Top 1% of name-days: 59% of the gross P&L (50% of the absolute contributions); top 10 names: 91%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 3.92% against 4.66%).
- Against the market: long side 2.00% a year (Sharpe 0.59), short side 2.37% (Sharpe 0.31; positive = its names lagged the market); long share 46%. Raw: long 1.86%, short 2.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.73% | 0.16 | 0.27 |
| mid | 70% | 3.27% | 0.82 | 0.33 |
| high | 14% | 0.65% | 0.12 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | 2.758% | 59.2% | 332 |
| CWH@2016-10-07 | CWH | 1.588% | 34.1% | 500 |
| PRA@2004-01-02 | PRA | -1.527% | -32.8% | 500 |
| BRKS@2004-01-02 | AZTA | 1.343% | 28.8% | 500 |
| CTL@2004-01-02 | LUMN | 1.004% | 21.6% | 290 |
| BER@2004-01-02 | WRB | -0.948% | -20.4% | 500 |
| PKG@2004-01-02 | PKG | 0.896% | 19.2% | 500 |
| HE@2004-01-02 | HE | -0.890% | -19.1% | 500 |
| NUE@2004-01-02 | NUE | 0.769% | 16.5% | 500 |
| PFG@2004-01-02 | PFG | -0.735% | -15.8% | 500 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-04-25 | FRC@2010-12-09 | FRC | -0.04708 | -49.4% | 2.3245% | 25.1% |  |
| 2023-06-06 | BLI@2004-01-02 | BIG | -0.07535 | 26.8% | -2.0180% | -21.8% |  |
| 2023-08-29 | BLI@2004-01-02 | BIG | -0.07309 | 26.8% | -1.9553% | -21.1% |  |
| 2023-04-28 | FRC@2010-12-09 | FRC | -0.04293 | -43.3% | 1.8585% | 20.1% |  |
| 2022-02-25 | FL@2004-01-02 | FL | -0.05316 | -29.8% | 1.5841% | 17.1% |  |
| 2022-12-15 | NUE@2004-01-02 | NUE | -0.16472 | -9.3% | 1.5400% | 16.6% |  |
| 2023-02-08 | CTL@2004-01-02 | LUMN | -0.06716 | -20.8% | 1.3997% | 15.1% |  |
| 2023-01-11 | CTL@2004-01-02 | LUMN | -0.35508 | 3.9% | -1.3950% | -15.1% |  |
| 2023-12-13 | ABM@2004-01-02 | ABM | -0.07744 | 17.9% | -1.3862% | -15.0% |  |
| 2023-01-10 | CTL@2004-01-02 | LUMN | -0.35425 | 3.9% | -1.3802% | -14.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.03 | 0.42 | 1.06 |

## Trials

Trials in this window, every evaluation counted: **5,594**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
