# r2_in2_buy_vs_pay__ctr0p5_z_fmv_h20

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.5, PAY also counting stock awards reported at a price near the market, decayed over 20 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.32 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -143% / 44% / -102% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.32 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.60 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.45% / 0.78% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.34 | 0.53 |
| residual Sharpe after momentum and reversal | 0.32 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.54 |
| rank IC x 100 | -0.15 | 0.17 |
| IC t-stat | -0.32 | 0.44 |
| P&L t-stat, gross, unsmoothed | 0.51 | 0.79 |
| Sharpe, gross, best-net half-life | 0.13 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.34 | **0.32** | -0.00 | 0.09 | 0.02 |
| unsmoothed (h0) | 0.34 | 0.32 | -0.00 | 0.09 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.20 | 0.00 | 0.12 | -0.02 | 0.12 | -0.16 | -0.12 | 0.04 | -0.05 | -0.09 | -0.12 | -0.11 | -0.06 | 0.01 | 0.09 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | 0.34 | -1.76% | 2.51% | 19.9% |
| 2 | -0.85 | -0.17 | -2.49% | 1.74% | 13.8% |
| 5 | -0.72 | -0.18 | -2.06% | 1.31% | 10.4% |
| 10 | -0.48 | -0.04 | -1.31% | 0.96% | 7.6% |
| 20 | -0.42 | -0.05 | -1.08% | 0.70% | 5.5% |
| 40 | -0.28 | 0.05 | -0.66% | 0.53% | 4.2% |
| 60 | -0.18 | 0.13 | -0.42% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | 0.04 | -0.02 | 0.26 | 0.43 | 0.50 | 0.77 | 0.82 | 0.53 | 0.48 | 0.38 | 0.28 | 0.45 | 0.40 | 0.44 | 0.50 | 0.53 | 0.46 | 0.26 | 0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.69 | -0.23 | -1.11 | -0.23 | -1.11 | -0.33 | -0.65 |
| 2023 | 0.39 | 0.96 | -0.04 | 0.96 | -0.04 | 0.59 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.34

- Top 1% of name-days: -143% of the gross P&L (44% of the absolute contributions); top 10 names: -102%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.08% against 1.00%).
- Against the market: long side 1.36% a year (Sharpe 0.41), short side -0.35% (Sharpe -0.11; positive = its names lagged the market); long share 134%. Raw: long 2.26%, short -1.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.67% | 0.32 | 0.35 |
| mid | -21% | -0.21% | -0.10 | 0.32 |
| high | 53% | 0.53% | 0.30 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RCII@2004-01-02 | UPBD | -0.738% | -74.1% | 501 |
| PLAY@2014-10-10 | PLAY | -0.700% | -70.3% | 501 |
| ZYME@2017-04-28 | ZYME | 0.587% | 59.0% | 501 |
| AEHR@2004-01-02 | AEHR | 0.520% | 52.2% | 501 |
| GMHI@2019-03-25 | LAZR | 0.474% | 47.6% | 400 |
| LBIO@2015-02-26 | IOVA | -0.397% | -39.8% | 458 |
| TPL@2004-01-02 | TPL | -0.389% | -39.1% | 501 |
| SIX@2010-06-21 | SIX | -0.385% | -38.7% | 501 |
| BBIO@2019-06-27 | BBIO | 0.366% | 36.8% | 501 |
| CTRN@2005-05-18 | CTRN | -0.351% | -35.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-10-28 | NGM@2019-04-04 | NGM | 0.03116 | 17.4% | 0.5411% | 27.3% |  |
| 2022-11-10 | CVNA@2017-04-28 | CVNA | 0.01426 | 31.6% | 0.4508% | 22.8% |  |
| 2023-10-16 | OSTK@2004-01-02 | OSTK | 0.02715 | 14.8% | 0.4031% | 20.4% |  |
| 2023-01-09 | NSTG@2013-06-26 | NSTG | -0.01367 | 25.9% | -0.3546% | -17.9% |  |
| 2023-10-18 | AEHR@2004-01-02 | AEHR | -0.03325 | -10.0% | 0.3310% | 16.7% |  |
| 2022-09-20 | PTIE@2004-01-02 | SAVA | 0.01138 | 28.4% | 0.3234% | 16.3% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00401 | -80.4% | -0.3226% | -16.3% | yes |
| 2023-09-12 | VSPR@2020-11-24 | SKIN | 0.01278 | 23.6% | 0.3015% | 15.2% |  |
| 2022-09-22 | PTIE@2004-01-02 | SAVA | 0.00815 | 35.7% | 0.2907% | 14.7% |  |
| 2022-07-28 | VPRT@2005-09-30 | CMPR | 0.02403 | 12.0% | 0.2884% | 14.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.21 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **1,618**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
