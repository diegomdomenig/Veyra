# r2_in1_buy_scaled__cnt

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; 1 per owner-day (count), decayed over 40 sessions (variant c).

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.24 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.31 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 887% / 20% / 119% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 2.00 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -0.70% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / 0.00% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.31 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.14 | 0.31 |
| residual Sharpe after momentum and reversal | 0.24 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.41 |
| rank IC x 100 | 0.26 | 0.03 |
| IC t-stat | 2.00 | 0.27 |
| P&L t-stat, gross, unsmoothed | 0.39 | 0.96 |
| Sharpe, gross, best-net half-life | -0.07 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **0.24** | -0.16 | 0.05 | 0.20 |
| unsmoothed (h0) | 0.14 | 0.24 | -0.16 | 0.05 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.18 | -0.21 | -0.11 | 0.07 | -0.05 | -0.51 | -0.08 | -0.31 | -0.09 | 0.36 | 0.38 | 0.31 | 0.40 | -0.25 | 0.47 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 0.14 | -1.04% | 1.02% | 8.1% |
| 2 | -0.59 | 0.00 | -0.99% | 0.75% | 6.0% |
| 5 | -0.53 | -0.02 | -0.91% | 0.63% | 5.0% |
| 10 | -0.49 | -0.03 | -0.83% | 0.53% | 4.2% |
| 20 | -0.45 | -0.06 | -0.79% | 0.43% | 3.5% |
| 40 | -0.40 | -0.06 | -0.71% | 0.36% | 2.9% |
| 60 | -0.39 | -0.07 | -0.70% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.26 | 0.24 | 0.26 | 0.24 | 0.24 | 0.24 | 0.24 | 0.25 | 0.23 | 0.27 | 0.25 | 0.26 | 0.25 | 0.25 | 0.21 | 0.22 | 0.20 | 0.21 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | -0.30 | -1.18 | -0.30 | -1.18 | 0.02 | -0.39 |
| 2013 | 0.64 | 1.29 | 0.37 | 1.29 | 0.37 | 1.13 | 0.67 |
| 2014 | 0.22 | -1.09 | -1.97 | -1.09 | -1.97 | -1.52 | -1.97 |
| 2015 | -0.13 | -1.43 | -2.14 | -1.43 | -2.14 | -0.75 | -1.05 |
| 2016 | -0.50 | 1.47 | 0.77 | 1.47 | 0.77 | 1.71 | 1.36 |
| 2017 | 0.48 | -0.07 | -0.93 | -0.07 | -0.93 | 0.25 | -0.17 |
| 2018 | 0.49 | 0.45 | -0.41 | 0.45 | -0.41 | -0.75 | -1.11 |
| 2019 | 1.00 | 1.16 | 0.43 | 1.16 | 0.43 | 1.39 | 1.11 |
| 2020 | 0.38 | -0.83 | -1.40 | -0.83 | -1.40 | -1.11 | -1.35 |
| 2021 | -0.04 | 0.98 | 0.26 | 0.98 | 0.26 | -0.45 | -0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: 887% of the gross P&L (20% of the absolute contributions); top 10 names: 119%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.50% against 0.23%).
- Against the market: long side 0.17% a year (Sharpe 0.08), short side 0.04% (Sharpe 0.03; positive = its names lagged the market); long share 80%. Raw: long 8.05%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 198% | 0.45% | 0.46 | 0.35 |
| mid | -30% | -0.07% | -0.07 | 0.33 |
| high | -68% | -0.15% | -0.18 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.085% | 37.1% | 2517 |
| ASPS@2009-08-10 | ASPS | 0.070% | 30.4% | 2223 |
| AXK@2004-01-02 | AXDX | 0.067% | 29.2% | 1302 |
| AAVL@2014-07-31 | ADVM | -0.058% | -25.3% | 650 |
| WD@2010-12-15 | WD | 0.055% | 24.2% | 1616 |
| KMRT@2004-01-02 | SHLD | 0.053% | 23.3% | 1490 |
| SM@2004-01-02 | SM | -0.050% | -21.7% | 2307 |
| SN@2011-12-14 | SN | 0.050% | 21.7% | 1116 |
| KOD@2018-10-04 | KOD | 0.049% | 21.3% | 504 |
| MNK@2013-07-01 | MNK | -0.048% | -21.1% | 1302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00258 | 199.7% | 0.5152% | 22.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00336 | 95.1% | 0.3196% | 14.0% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00486 | -62.3% | -0.3026% | -13.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00366 | -81.2% | -0.2972% | -13.0% | yes |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00421 | -64.0% | -0.2696% | -11.8% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00363 | 62.1% | 0.2254% | 9.9% |  |
| 2021-10-28 | LC@2014-12-11 | LC | 0.00647 | 33.0% | 0.2139% | 9.3% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | 0.00348 | -55.8% | -0.1942% | -8.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00156 | 114.4% | -0.1783% | -7.8% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.00457 | 38.4% | 0.1756% | 7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.29 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **13,358**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
