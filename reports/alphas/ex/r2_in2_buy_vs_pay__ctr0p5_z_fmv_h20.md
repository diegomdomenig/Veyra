# r2_in2_buy_vs_pay__ctr0p5_z_fmv_h20

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.5, PAY also counting stock awards reported at a price near the market, decayed over 20 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 121% / 43% / 33% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.68 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.91% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 0.62% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.69 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.77 | 0.64 |
| residual Sharpe after momentum and reversal | 0.77 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.65 |
| rank IC x 100 | 0.11 | 0.05 |
| IC t-stat | 0.68 | 0.37 |
| P&L t-stat, gross, unsmoothed | 2.52 | 2.15 |
| Sharpe, gross, best-net half-life | 0.76 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.77** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.77 | 0.77 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | -0.03 | -0.03 | 0.02 | 0.00 | 0.04 | -0.05 | 0.06 | 0.07 | 0.01 | -0.07 | -0.05 | -0.04 | 0.01 | 0.02 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.77 | -0.57% | 2.50% | 19.8% |
| 2 | -0.16 | 0.57 | -0.44% | 1.72% | 13.6% |
| 5 | -0.13 | 0.50 | -0.32% | 1.30% | 10.3% |
| 10 | -0.03 | 0.50 | -0.07% | 0.95% | 7.6% |
| 20 | 0.16 | 0.59 | 0.33% | 0.68% | 5.4% |
| 40 | 0.33 | 0.69 | 0.69% | 0.50% | 4.0% |
| 60 | 0.44 | 0.76 | 0.91% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.08 | 0.12 | 0.11 | 0.11 | 0.13 | 0.10 | 0.06 | 0.09 | 0.05 | 0.04 | 0.02 | -0.01 | -0.09 | -0.09 | -0.12 | -0.13 | -0.17 | -0.27 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.91 | 0.55 | -0.13 | 0.55 | -0.13 | 0.58 | 0.40 |
| 2013 | -0.49 | 0.63 | -0.44 | 0.63 | -0.44 | -0.35 | -0.76 |
| 2014 | 0.36 | 0.30 | -0.85 | 0.30 | -0.85 | 1.00 | 0.58 |
| 2015 | 0.55 | -1.11 | -2.14 | -1.11 | -2.14 | 1.16 | 0.79 |
| 2016 | -0.10 | 0.49 | -0.40 | 0.49 | -0.40 | 1.27 | 0.90 |
| 2017 | -0.65 | 2.00 | 0.83 | 2.00 | 0.83 | 1.28 | 0.90 |
| 2018 | 0.19 | 2.07 | 0.88 | 2.07 | 0.88 | -0.35 | -0.73 |
| 2019 | -0.04 | 0.91 | -0.15 | 0.91 | -0.15 | 1.10 | 0.76 |
| 2020 | 0.38 | 0.83 | -0.06 | 0.83 | -0.06 | 1.95 | 1.59 |
| 2021 | -0.05 | 1.37 | 0.42 | 1.37 | 0.42 | 0.07 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: 121% of the gross P&L (43% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.88% against 2.17%).
- Against the market: long side 1.44% a year (Sharpe 0.50), short side 0.72% (Sharpe 0.27; positive = its names lagged the market); long share 67%. Raw: long 9.33%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 1.67% | 0.91 | 0.33 |
| mid | 37% | 0.80% | 0.37 | 0.32 |
| high | -14% | -0.29% | -0.19 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.296% | 13.6% | 2314 |
| AXK@2004-01-02 | AXDX | 0.291% | 13.4% | 1296 |
| BAS@2005-12-09 | BAS | -0.145% | -6.7% | 1378 |
| KOD@2018-10-04 | KOD | 0.120% | 5.5% | 495 |
| AA@2004-01-02 | HWM | -0.120% | -5.5% | 2503 |
| WGO@2004-01-02 | WGO | -0.116% | -5.3% | 2000 |
| GTHX@2017-05-17 | GTHX | 0.109% | 5.0% | 852 |
| KMRT@2004-01-02 | SHLD | 0.099% | 4.6% | 1485 |
| MDCA@2004-01-02 | MDCA | 0.097% | 4.4% | 687 |
| RLYP@2013-11-15 |  | 0.092% | 4.3% | 421 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01551 | 199.7% | 3.0988% | 14.3% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.01442 | 67.6% | 0.9749% | 4.5% |  |
| 2019-10-22 | ATNX@2017-06-14 | ATNX | -0.03446 | 19.8% | -0.6820% | -3.1% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | -0.02941 | 22.9% | -0.6743% | -3.1% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | -0.02054 | -32.3% | 0.6643% | 3.1% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | 0.01306 | 44.1% | 0.5756% | 2.7% |  |
| 2013-10-23 | ZONA@2004-01-02 | RPRX | -0.01991 | -27.7% | 0.5521% | 2.5% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.01106 | 46.6% | 0.5151% | 2.4% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00816 | -62.3% | -0.5084% | -2.3% |  |
| 2016-08-02 | EIGI@2013-10-25 | EIGI | -0.02143 | -23.3% | 0.5000% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.22 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **24,208**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
