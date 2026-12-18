# r2_in2_buy_vs_pay__ctr0p5_z_h20

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.5, decayed over 20 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 134% / 43% / 28% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.87 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.49% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.64 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.67 | 0.54 |
| residual Sharpe after momentum and reversal | 0.67 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.60 |
| rank IC x 100 | 0.13 | 0.06 |
| IC t-stat | 0.87 | 0.41 |
| P&L t-stat, gross, unsmoothed | 2.18 | 1.75 |
| Sharpe, gross, best-net half-life | 0.67 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **0.67** | -0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.67 | 0.67 | -0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.00 | -0.05 | -0.04 | 0.02 | 0.00 | -0.02 | -0.06 | 0.02 | 0.06 | 0.05 | -0.02 | -0.02 | 0.01 | -0.01 | 0.02 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.67 | -0.84% | 2.47% | 19.6% |
| 2 | -0.22 | 0.52 | -0.58% | 1.70% | 13.5% |
| 5 | -0.19 | 0.44 | -0.46% | 1.28% | 10.2% |
| 10 | -0.08 | 0.45 | -0.18% | 0.94% | 7.5% |
| 20 | 0.10 | 0.54 | 0.21% | 0.67% | 5.3% |
| 40 | 0.25 | 0.61 | 0.50% | 0.49% | 3.9% |
| 60 | 0.34 | 0.67 | 0.68% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.09 | 0.14 | 0.14 | 0.13 | 0.15 | 0.11 | 0.08 | 0.12 | 0.09 | 0.05 | 0.03 | 0.01 | -0.06 | -0.06 | -0.13 | -0.11 | -0.15 | -0.26 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.86 | 0.65 | -0.02 | 0.65 | -0.02 | 0.35 | 0.17 |
| 2013 | -0.51 | 0.72 | -0.32 | 0.72 | -0.32 | -0.50 | -0.92 |
| 2014 | 0.44 | -0.07 | -1.24 | -0.07 | -1.24 | 1.16 | 0.75 |
| 2015 | 0.45 | -1.45 | -2.47 | -1.45 | -2.47 | 0.45 | 0.08 |
| 2016 | -0.31 | 0.69 | -0.19 | 0.69 | -0.19 | 1.81 | 1.42 |
| 2017 | -0.41 | 1.98 | 0.79 | 1.98 | 0.79 | 1.26 | 0.86 |
| 2018 | 0.17 | 2.23 | 1.04 | 2.23 | 1.04 | -0.55 | -0.95 |
| 2019 | 0.07 | 0.57 | -0.52 | 0.57 | -0.52 | 1.38 | 1.03 |
| 2020 | 0.75 | 0.37 | -0.54 | 0.37 | -0.54 | 1.57 | 1.20 |
| 2021 | -0.18 | 1.40 | 0.42 | 1.40 | 0.42 | 0.01 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: 134% of the gross P&L (43% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.63% against 1.88%).
- Against the market: long side 1.44% a year (Sharpe 0.49), short side 0.43% (Sharpe 0.17; positive = its names lagged the market); long share 77%. Raw: long 9.33%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 1.53% | 0.84 | 0.32 |
| mid | 37% | 0.69% | 0.32 | 0.32 |
| high | -18% | -0.34% | -0.22 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.286% | 15.2% | 2314 |
| AXK@2004-01-02 | AXDX | 0.281% | 15.0% | 1296 |
| BAS@2005-12-09 | BAS | -0.138% | -7.3% | 1378 |
| AA@2004-01-02 | HWM | -0.122% | -6.5% | 2503 |
| KOD@2018-10-04 | KOD | 0.121% | 6.5% | 495 |
| WGO@2004-01-02 | WGO | -0.110% | -5.9% | 2000 |
| GTHX@2017-05-17 | GTHX | 0.109% | 5.8% | 852 |
| KMRT@2004-01-02 | SHLD | 0.100% | 5.3% | 1485 |
| MDCA@2004-01-02 | MDCA | 0.095% | 5.1% | 687 |
| GEB@2004-01-02 | INO | -0.093% | -4.9% | 1291 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01544 | 199.7% | 3.0849% | 16.4% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.01371 | 67.6% | 0.9270% | 4.9% |  |
| 2019-10-22 | ATNX@2017-06-14 | ATNX | -0.03494 | 19.8% | -0.6916% | -3.7% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | -0.02950 | 22.9% | -0.6766% | -3.6% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | -0.01976 | -32.3% | 0.6391% | 3.4% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | 0.01281 | 44.1% | 0.5643% | 3.0% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.01186 | 46.6% | 0.5523% | 2.9% |  |
| 2013-10-23 | ZONA@2004-01-02 | RPRX | -0.01984 | -27.7% | 0.5504% | 2.9% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00791 | -62.3% | -0.4931% | -2.6% |  |
| 2016-08-02 | EIGI@2013-10-25 | EIGI | -0.02110 | -23.3% | 0.4923% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.26 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **23,200**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
