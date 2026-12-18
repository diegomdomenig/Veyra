# r2_in1_buy_scaled

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; size ln(1 + bps of market cap) capped at ln 51, linearly decayed over 40 sessions, summed over owners.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.29 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 742% / 20% / 128% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 2.10 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.57 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.07% / -0.00% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.17 | 0.34 |
| residual Sharpe after momentum and reversal | 0.29 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.44 |
| rank IC x 100 | 0.28 | 0.01 |
| IC t-stat | 2.10 | 0.06 |
| P&L t-stat, gross, unsmoothed | 0.50 | 1.05 |
| Sharpe, gross, best-net half-life | -0.02 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.17 | **0.29** | -0.16 | 0.04 | 0.19 |
| unsmoothed (h0) | 0.17 | 0.29 | -0.16 | 0.04 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.18 | -0.20 | -0.11 | 0.06 | -0.04 | -0.51 | -0.08 | -0.31 | -0.09 | 0.36 | 0.38 | 0.30 | 0.40 | -0.24 | 0.46 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.17 | -0.97% | 1.01% | 8.0% |
| 2 | -0.55 | 0.04 | -0.93% | 0.75% | 6.0% |
| 5 | -0.50 | 0.02 | -0.85% | 0.63% | 5.0% |
| 10 | -0.45 | 0.00 | -0.77% | 0.53% | 4.2% |
| 20 | -0.41 | -0.02 | -0.72% | 0.44% | 3.5% |
| 40 | -0.36 | -0.01 | -0.63% | 0.36% | 2.9% |
| 60 | -0.35 | -0.02 | -0.63% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.27 | 0.26 | 0.28 | 0.26 | 0.26 | 0.26 | 0.26 | 0.27 | 0.25 | 0.28 | 0.27 | 0.28 | 0.27 | 0.27 | 0.23 | 0.25 | 0.23 | 0.23 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | -0.27 | -1.13 | -0.27 | -1.13 | 0.03 | -0.36 |
| 2013 | 0.67 | 1.24 | 0.35 | 1.24 | 0.35 | 1.18 | 0.73 |
| 2014 | 0.28 | -1.09 | -1.95 | -1.09 | -1.95 | -1.46 | -1.91 |
| 2015 | -0.10 | -1.39 | -2.09 | -1.39 | -2.09 | -0.73 | -1.03 |
| 2016 | -0.50 | 1.57 | 0.88 | 1.57 | 0.88 | 1.85 | 1.50 |
| 2017 | 0.50 | -0.05 | -0.89 | -0.05 | -0.89 | 0.30 | -0.12 |
| 2018 | 0.50 | 0.46 | -0.39 | 0.46 | -0.39 | -0.76 | -1.12 |
| 2019 | 1.03 | 1.18 | 0.45 | 1.18 | 0.45 | 1.46 | 1.18 |
| 2020 | 0.40 | -0.74 | -1.33 | -0.74 | -1.33 | -1.05 | -1.30 |
| 2021 | -0.02 | 1.02 | 0.31 | 1.02 | 0.31 | -0.51 | -0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.17

- Top 1% of name-days: 742% of the gross P&L (20% of the absolute contributions); top 10 names: 128%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.57% against 0.29%).
- Against the market: long side 0.27% a year (Sharpe 0.12), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 97%. Raw: long 8.15%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 159% | 0.46% | 0.46 | 0.35 |
| mid | -5% | -0.01% | -0.01 | 0.33 |
| high | -55% | -0.16% | -0.19 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.086% | 29.4% | 2517 |
| ASPS@2009-08-10 | ASPS | 0.070% | 24.0% | 2223 |
| AXK@2004-01-02 | AXDX | 0.067% | 22.8% | 1302 |
| AAVL@2014-07-31 | ADVM | -0.059% | -20.1% | 650 |
| WD@2010-12-15 | WD | 0.057% | 19.5% | 1616 |
| KMRT@2004-01-02 | SHLD | 0.055% | 18.9% | 1490 |
| SM@2004-01-02 | SM | -0.051% | -17.3% | 2307 |
| SN@2011-12-14 | SN | 0.050% | 17.2% | 1116 |
| KOD@2018-10-04 | KOD | 0.050% | 17.1% | 504 |
| ARVN@2018-09-27 | ARVN | 0.049% | 16.9% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00271 | 199.7% | 0.5416% | 18.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00357 | 95.1% | 0.3395% | 11.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00390 | -81.2% | -0.3163% | -10.9% | yes |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00484 | -62.3% | -0.3016% | -10.4% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00433 | -64.0% | -0.2775% | -9.5% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00364 | 62.1% | 0.2259% | 7.8% |  |
| 2021-10-28 | LC@2014-12-11 | LC | 0.00652 | 33.0% | 0.2154% | 7.4% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | 0.00351 | -55.8% | -0.1958% | -6.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00161 | 114.4% | -0.1842% | -6.3% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.00478 | 38.4% | 0.1838% | 6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.30 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **13,232**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
