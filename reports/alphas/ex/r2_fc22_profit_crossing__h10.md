# r2_fc22_profit_crossing__h10

Up-event at the release (t_R) of a quarter with net_income_q > 0 after at least four consecutive losses (each as first reported and public by then), down-event at net_income_q < 0 after at least four profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 10 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.01** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.00 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.00 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 157% / 42% / 50% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 0.40 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0044 / 0.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.16 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | -1.20 |
| annual return, net of 5 bps | 0.80% |
| daily turnover | 5.1% |
| cost-model cost a year | 3.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / 1.36% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 15% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 1.08 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.76 | 0.75 |
| residual Sharpe after momentum and reversal | 1.00 | 1.11 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 1.06 |
| rank IC x 100 | 0.20 | 0.36 |
| IC t-stat | 0.40 | 0.84 |
| P&L t-stat, gross, unsmoothed | 2.16 | 2.17 |
| Sharpe, gross, best-net half-life | 1.01 | 1.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.69 |
| best-net half-life | 2 | 2 |
| style R² | 0.06 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.01 | **1.00** | 0.07 | -0.02 | 0.05 |
| unsmoothed (h0) | 0.76 | 0.73 | 0.07 | -0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.09 | 0.09 | -0.01 | -0.01 | -0.00 | 0.19 | 0.07 | 0.04 | 0.07 | -0.11 | -0.11 | -0.08 | -0.06 | 0.09 | 0.06 | 0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.76 | 0.18% | 0.81% | 6.4% |
| 2 | 0.55 | 1.01 | 0.80% | 0.64% | 5.1% |
| 5 | 0.34 | 0.73 | 0.62% | 0.61% | 4.9% |
| 10 | 0.47 | 0.83 | 1.00% | 0.64% | 5.1% |
| 20 | 0.29 | 0.62 | 0.76% | 0.65% | 5.2% |
| 40 | -0.02 | 0.22 | -0.06% | 0.38% | 3.0% |
| 60 | -0.10 | 0.15 | -0.24% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.69 | 0.58 | 0.28 | -0.08 | -0.29 | 0.04 | 0.07 | 0.33 | -0.08 | 0.31 | 0.01 | 0.16 | 0.07 | 0.50 | 0.06 | -0.12 | -0.08 | -0.64 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 2.09 | 1.60 | 1.75 | 1.18 | 2.09 | 1.60 |
| 2013 | 0.32 | 0.80 | 0.17 | 1.87 | 1.05 | 0.80 | 0.17 |
| 2014 | -1.70 | 0.28 | -0.31 | 0.41 | -0.52 | 0.28 | -0.31 |
| 2015 | -0.03 | 0.89 | 0.31 | 0.51 | -0.30 | 0.89 | 0.31 |
| 2016 | 3.00 | 1.02 | 0.54 | 0.73 | 0.18 | 1.02 | 0.54 |
| 2017 | 2.12 | 2.57 | 2.13 | 3.06 | 2.39 | 2.57 | 2.13 |
| 2018 | -0.56 | -0.35 | -0.85 | -1.00 | -1.58 | -0.35 | -0.85 |
| 2019 | -0.78 | 3.37 | 2.88 | 1.66 | 0.98 | 3.37 | 2.88 |
| 2020 | -1.31 | 0.29 | -0.06 | 0.29 | -0.21 | 0.29 | -0.06 |
| 2021 | 2.64 | -0.81 | -1.34 | -1.68 | -2.24 | -0.81 | -1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.01

- Top 1% of name-days: 157% of the gross P&L (42% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 1.44% against 1.49%).
- Against the market: long side 0.13% a year (Sharpe 0.11), short side 1.36% (Sharpe 0.81; positive = its names lagged the market); long share 9%. Raw: long 0.07%, short 1.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.55% | 0.60 | 0.07 |
| mid | 13% | 0.20% | 0.21 | 0.07 |
| high | 50% | 0.75% | 1.05 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APYw@2018-04-27 | APY | 0.139% | 9.3% | 80 |
| AMHC@2004-01-02 | TVTY | 0.113% | 7.6% | 528 |
| MRO@2004-01-02 | MRO | 0.098% | 6.5% | 515 |
| XEC@2004-01-02 | XEC | 0.091% | 6.1% | 514 |
| ASIXw@2016-09-15 | ASIX | 0.086% | 5.8% | 225 |
| RUBI@2014-04-02 | MGNI | -0.080% | -5.3% | 222 |
| NKTR@2004-01-02 | NKTR | 0.078% | 5.2% | 528 |
| BOOM@2004-01-02 | BOOM | 0.074% | 5.0% | 204 |
| KRA@2009-12-17 | KRA | 0.074% | 5.0% | 528 |
| LTHM@2018-10-11 | LTHM | 0.070% | 4.7% | 124 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MRO@2004-01-02 | MRO | -0.01524 | -46.9% | 0.7138% | 4.8% |  |
| 2020-03-09 | APYw@2018-04-27 | APY | -0.01526 | -44.2% | 0.6741% | 4.5% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | -0.01084 | -37.6% | 0.4076% | 2.7% |  |
| 2020-03-09 | XEC@2004-01-02 | XEC | -0.01064 | -38.2% | 0.4067% | 2.7% |  |
| 2020-03-09 | BOOM@2004-01-02 | BOOM | -0.01520 | -26.2% | 0.3981% | 2.7% |  |
| 2020-03-09 | ASIXw@2016-09-15 | ASIX | -0.01566 | -22.3% | 0.3490% | 2.3% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.00734 | -44.6% | 0.3278% | 2.2% |  |
| 2019-11-18 | EIDX@2018-06-20 | EIDX | 0.01798 | 18.2% | 0.3272% | 2.2% |  |
| 2020-03-10 | MRO@2004-01-02 | MRO | -0.01526 | 21.2% | -0.3236% | -2.2% |  |
| 2017-05-19 | DYN@2012-10-03 | DYN | 0.01256 | 25.6% | 0.3217% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.76

- Top 1% of name-days: 146% of the gross P&L (43% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.01% against 1.02%).
- Against the market: long side 0.23% a year (Sharpe 0.20), short side 0.79% (Sharpe 0.56; positive = its names lagged the market); long share 22%. Raw: long 0.27%, short 0.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.48% | 0.57 | 0.05 |
| mid | -14% | -0.14% | -0.17 | 0.05 |
| high | 67% | 0.69% | 1.14 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRO@2004-01-02 | MRO | 0.077% | 7.5% | 359 |
| HOS@2004-03-26 | HOS | -0.068% | -6.7% | 160 |
| MNK@2013-07-01 | MNK | -0.058% | -5.7% | 199 |
| ASIXw@2016-09-15 | ASIX | 0.057% | 5.6% | 169 |
| XEC@2004-01-02 | XEC | 0.056% | 5.5% | 358 |
| ALJ@2005-07-28 | ALJ | -0.054% | -5.3% | 172 |
| APYw@2018-04-27 | APY | 0.053% | 5.2% | 60 |
| NKTR@2004-01-02 | NKTR | 0.053% | 5.1% | 368 |
| SPWRA@2008-09-30 | SPWR | -0.051% | -5.0% | 347 |
| REGI@2012-01-19 | REGI | 0.048% | 4.7% | 312 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-09 | DXPE@2004-01-02 | DXPE | -0.01442 | 25.5% | -0.3681% | -3.6% |  |
| 2021-05-14 | MARA@2014-07-28 | MARA | 0.01586 | 17.4% | 0.2759% | 2.7% |  |
| 2015-05-11 | ROSE@2006-02-13 | ROSE | -0.00984 | 27.2% | -0.2675% | -2.6% |  |
| 2016-11-15 | CRC@2014-12-01 | CRC | 0.01336 | 19.9% | 0.2661% | 2.6% |  |
| 2015-03-02 | PCRX@2011-02-03 | PCRX | 0.01348 | -19.6% | -0.2639% | -2.6% |  |
| 2013-08-13 | DGIT@2004-01-02 | DGIT | 0.01185 | 22.2% | 0.2632% | 2.6% |  |
| 2015-08-10 | CENX@2004-01-02 | CENX | -0.01152 | 21.8% | -0.2513% | -2.5% |  |
| 2020-03-05 | GCA@2005-09-23 | EVRI | -0.01441 | -17.3% | 0.2486% | 2.4% |  |
| 2020-04-29 | CLB@2004-01-02 | CLB | -0.01428 | 16.4% | -0.2345% | -2.3% |  |
| 2017-05-08 | GIMO@2013-06-12 | GIMO | -0.01315 | 17.7% | -0.2329% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.30 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **68,308**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
