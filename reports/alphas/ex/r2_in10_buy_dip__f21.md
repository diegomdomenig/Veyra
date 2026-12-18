# r2_in10_buy_dip__f21

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); events with Z <= -2, x = min(-Z, 4) / 2, L = 21 (variant a), decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.04** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.15 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.01 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -945% / 40% / 425% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 1.21 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0048 / -0.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.11 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -1.54 |
| annual return, net of 5 bps | -0.85% |
| daily turnover | 4.3% |
| cost-model cost a year | 3.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.48% / 0.24% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 25% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.04 | 0.01 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | -0.04 | -0.00 |
| residual Sharpe after momentum and reversal | -0.15 | -0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | 0.02 |
| rank IC x 100 | 0.46 | 0.21 |
| IC t-stat | 1.21 | 0.82 |
| P&L t-stat, gross, unsmoothed | -0.11 | -0.00 |
| Sharpe, gross, best-net half-life | -0.12 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 | -0.16 |
| best-net half-life | 2 | 5 |
| style R² | 0.17 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.04 | **-0.15** | -0.08 | 0.12 | 0.09 |
| unsmoothed (h0) | -0.04 | -0.15 | -0.08 | 0.12 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.12 | -0.10 | -0.05 | 0.04 | 0.10 | -0.21 | -0.26 | -0.11 | 0.03 | 0.12 | 0.19 | 0.23 | 0.17 | -0.05 | 0.17 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | -0.04 | -0.81% | 0.68% | 5.4% |
| 2 | -0.42 | -0.12 | -0.85% | 0.54% | 4.3% |
| 5 | -0.46 | -0.18 | -0.99% | 0.51% | 4.0% |
| 10 | -0.60 | -0.35 | -1.48% | 0.51% | 4.1% |
| 20 | -0.44 | -0.22 | -1.28% | 0.46% | 3.6% |
| 40 | -0.62 | -0.42 | -1.80% | 0.38% | 3.0% |
| 60 | -0.44 | -0.25 | -1.27% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.29 | 0.09 | 0.07 | 0.29 | 0.33 | 0.28 | 0.29 | 0.24 | 0.17 | 0.24 | 0.32 | 0.41 | 0.67 | 0.63 | 0.51 | 0.64 | 0.60 | 0.60 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.35 | -1.26 | -1.70 | -1.26 | -1.70 | -0.48 | -0.85 |
| 2013 | 2.03 | 0.34 | -0.07 | 0.34 | -0.07 | 0.34 | 0.00 |
| 2014 | 1.23 | -0.98 | -1.34 | -0.98 | -1.34 | -0.98 | -1.26 |
| 2015 | 2.10 | -1.53 | -2.02 | -1.53 | -2.02 | -1.48 | -1.85 |
| 2016 | -1.68 | 1.21 | 0.77 | 1.21 | 0.77 | 0.48 | 0.13 |
| 2017 | 0.07 | 0.29 | -0.12 | 0.29 | -0.12 | 0.27 | -0.07 |
| 2018 | -0.20 | 0.97 | 0.31 | 0.97 | 0.31 | 0.52 | 0.05 |
| 2019 | 0.36 | 0.29 | -0.24 | 0.29 | -0.24 | -0.07 | -0.50 |
| 2020 | 0.53 | -0.11 | -0.31 | -0.11 | -0.31 | -0.38 | -0.52 |
| 2021 | 3.89 | 1.53 | 1.35 | 1.53 | 1.35 | 2.15 | 2.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.04

- Top 1% of name-days: -945% of the gross P&L (40% of the absolute contributions); top 10 names: 425%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.01% against -0.07%).
- Against the market: long side -0.40% a year (Sharpe -0.15), short side 0.33% (Sharpe 0.23; positive = its names lagged the market); long share 558%. Raw: long 1.12%, short -1.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -236% | 0.17% | 0.16 | 0.09 |
| mid | 267% | -0.19% | -0.15 | 0.08 |
| high | 69% | -0.05% | -0.05 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | -0.166% | 237.1% | 517 |
| SCTY@2012-12-13 |  | 0.119% | -169.4% | 186 |
| OVAS@2013-04-30 | OVAS | -0.113% | 160.6% | 114 |
| GDP@2004-01-02 | GDP | -0.112% | 159.8% | 153 |
| OAS@2010-06-17 | OAS | -0.091% | 129.7% | 498 |
| EXXI@2007-08-01 | EXXI | -0.090% | 128.9% | 131 |
| AMHC@2004-01-02 | TVTY | -0.083% | 118.8% | 619 |
| LPI@2011-12-15 | LPI | 0.080% | -114.3% | 403 |
| CRC@2014-12-01 | CRC | 0.080% | -113.7% | 320 |
| SM@2004-01-02 | SM | 0.079% | -112.7% | 602 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-29 | OVAS@2013-04-30 | OVAS | 0.02060 | -41.0% | -0.8442% | 120.5% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.01278 | -64.1% | -0.8194% | 117.0% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.01276 | -52.5% | -0.6700% | 95.6% |  |
| 2015-12-16 | SCTY@2012-12-13 | SCTY | 0.01362 | 34.1% | 0.4639% | -66.2% |  |
| 2014-11-28 | GDP@2004-01-02 | GDP | 0.01183 | -34.2% | -0.4049% | 57.8% |  |
| 2014-11-28 | EXXI@2007-08-01 | EXXI | 0.01077 | -36.7% | -0.3947% | 56.3% |  |
| 2019-09-16 | CRC@2014-12-01 | CRC | 0.01003 | 38.0% | 0.3811% | -54.4% |  |
| 2020-03-06 | MTDR@2012-02-02 | MTDR | 0.01331 | -27.9% | -0.3718% | 53.1% |  |
| 2020-04-27 | CMN@2004-01-02 | CMD | 0.01753 | 21.2% | 0.3716% | -53.1% |  |
| 2020-03-10 | CLR@2007-05-15 | CLR | 0.00995 | 33.2% | 0.3303% | -47.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.24 | 0.57 |

## Trials

Trials in this window, every evaluation counted: **39,594**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
