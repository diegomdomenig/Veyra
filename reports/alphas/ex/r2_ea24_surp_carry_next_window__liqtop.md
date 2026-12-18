# r2_ea24_surp_carry_next_window__liqtop

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; EA1's SZ in W(3), most liquid fifth of the universe (63-session dollar volume rank through t-1): Milian's doubt.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.35 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -89% / 16% / 9% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.39 |
| IC t-stat (Newey-West, 10 lags) | -0.80 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | -0.0029 / -0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 38% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.17.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.45 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | 0.05 | -0.03 |
| residual Sharpe after momentum and reversal | 0.35 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.44 |
| rank IC x 100 | -0.05 | -0.04 |
| IC t-stat | -0.80 | -0.70 |
| P&L t-stat, gross, unsmoothed | 0.17 | -0.11 |
| Sharpe, gross, best-net half-life | 0.40 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.16 |
| best-net half-life | 60 | 2 |
| style R² | 0.10 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.35** | 0.13 | -0.03 | 0.09 |
| unsmoothed (h0) | 0.05 | 0.01 | 0.03 | 0.06 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.09 | -0.02 | 0.05 | 0.03 | 0.02 | 0.24 | 0.06 | 0.12 | 0.07 | -0.17 | -0.17 | -0.09 | -0.13 | 0.15 | 0.10 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | 0.05 | -3.28% | 3.50% | 27.8% |
| 2 | -0.56 | -0.11 | -2.60% | 1.99% | 15.8% |
| 5 | -0.35 | 0.14 | -1.14% | 1.43% | 11.4% |
| 10 | -0.24 | 0.24 | -0.70% | 1.22% | 9.7% |
| 20 | -0.14 | 0.18 | -0.30% | 0.49% | 3.9% |
| 40 | 0.06 | 0.35 | 0.12% | 0.37% | 2.9% |
| 60 | 0.13 | 0.40 | 0.25% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.10 | -0.05 | -0.06 | 0.09 | -0.07 | 0.05 | 0.01 | 0.00 | 0.02 | 0.08 | 0.03 | 0.09 | 0.07 | 0.02 | 0.12 | 0.09 | 0.13 | 0.05 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.09 | -1.38 | -1.62 | 0.23 | -0.14 | -1.38 | -1.62 |
| 2014 | 0.23 | -0.09 | -0.46 | 0.02 | -0.91 | -0.09 | -0.46 |
| 2015 | -0.13 | 1.39 | 1.11 | 0.72 | -0.34 | 1.39 | 1.11 |
| 2016 | -0.27 | -0.24 | -0.48 | -1.96 | -2.48 | -0.24 | -0.48 |
| 2017 | 0.02 | 1.66 | 1.34 | 0.29 | -0.48 | 1.66 | 1.34 |
| 2018 | -0.17 | 0.42 | 0.13 | 0.30 | -0.37 | 0.42 | 0.13 |
| 2019 | 0.19 | -0.00 | -0.32 | 0.83 | 0.09 | -0.00 | -0.32 |
| 2020 | -0.00 | -0.49 | -0.77 | 0.89 | 0.27 | -0.49 | -0.77 |
| 2021 | -0.30 | 2.38 | 2.08 | -0.14 | -0.81 | 2.38 | 2.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: -89% of the gross P&L (16% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.82% against 0.78%).
- Against the market: long side 0.67% a year (Sharpe 0.24), short side 0.14% (Sharpe 0.05; positive = its names lagged the market); long share 83%. Raw: long 6.42%, short -5.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.55 | 0.00 |
| mid | -0% | -0.00% | -0.01 | 0.01 |
| high | 99% | 0.77% | 0.40 | 0.81 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| URI@2004-01-02 | URI | 0.221% | 28.5% | 2004 |
| AMD@2004-01-02 | AMD | -0.218% | -28.0% | 1379 |
| LRCX@2004-01-02 | LRCX | 0.171% | 22.0% | 2064 |
| MELI@2007-08-10 | MELI | -0.159% | -20.5% | 1114 |
| NVDA@2004-01-02 | NVDA | 0.158% | 20.4% | 2054 |
| KLAC@2004-01-02 | KLAC | 0.147% | 18.9% | 1812 |
| PLUG@2004-01-02 | PLUG | -0.130% | -16.7% | 359 |
| ALXN@2004-01-02 |  | 0.130% | 16.7% | 1959 |
| SYK@2004-01-02 | SYK | -0.125% | -16.1% | 2070 |
| SCH@2004-01-02 | SCHW | -0.124% | -16.0% | 2070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MRO@2004-01-02 | MRO | 0.01174 | -46.9% | -0.5498% | -7.1% |  |
| 2013-10-15 | SCH@2004-01-02 | SCHW | -0.09928 | 4.6% | -0.4601% | -5.9% |  |
| 2013-10-23 | CREE@2004-01-02 | CREE | -0.02710 | -16.9% | 0.4576% | 5.9% |  |
| 2016-11-01 | VRX@2004-01-02 | VRX | -0.01335 | 33.7% | -0.4504% | -5.8% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00811 | -50.5% | 0.4093% | 5.3% |  |
| 2020-12-14 | ALXN@2004-01-02 | ALXN | 0.01308 | 29.2% | 0.3819% | 4.9% |  |
| 2015-02-12 | TRIP@2011-12-21 | TRIP | -0.01692 | 22.5% | -0.3805% | -4.9% |  |
| 2014-01-30 | FB@2012-05-18 | FB | 0.02476 | 14.1% | 0.3492% | 4.5% |  |
| 2020-03-18 | ELAN@2018-09-20 | ELAN | 0.02032 | -16.5% | -0.3348% | -4.3% |  |
| 2015-10-14 | TRIP@2011-12-21 | TRIP | -0.01262 | 25.5% | -0.3223% | -4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: 128% of the gross P&L (17% of the absolute contributions); top 10 names: -295%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.39% against 0.29%).
- Against the market: long side -1.28% a year (Sharpe -0.25), short side 1.54% (Sharpe 0.34; positive = its names lagged the market); long share -484%. Raw: long 1.52%, short -1.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 0% | 0.00% | n/a | 0.00 |
| high | 100% | 0.29% | 0.05 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRM@2004-06-23 | CRM | -0.592% | -201.6% | 69 |
| FD@2004-01-02 | M | -0.412% | -140.3% | 51 |
| TWLO@2016-06-23 | TWLO | 0.408% | 139.2% | 56 |
| WFC@2004-01-02 | WFC | 0.376% | 128.3% | 53 |
| ROKU@2017-09-28 | ROKU | 0.345% | 117.6% | 33 |
| Z@2011-07-20 | Z | -0.343% | -116.8% | 59 |
| TWTR@2013-11-07 | TWTR | -0.337% | -114.9% | 115 |
| ADSK@2004-01-02 | ADSK | 0.327% | 111.6% | 65 |
| SCH@2004-01-02 | SCHW | -0.325% | -110.9% | 102 |
| ENDP@2004-01-02 | ENDP | -0.315% | -107.4% | 39 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-06 | ENDP@2004-01-02 | ENDP | 0.08695 | -39.2% | -3.4074% | -116.3% |  |
| 2018-11-07 | TWLO@2016-06-23 | TWLO | 0.09266 | 35.4% | 3.2841% | 112.1% |  |
| 2019-08-08 | ROKU@2017-09-28 | ROKU | 0.15218 | 20.9% | 3.1740% | 108.3% |  |
| 2019-08-08 | Z@2011-07-20 | Z | 0.18332 | -15.3% | -2.8042% | -95.7% |  |
| 2018-08-15 | FD@2004-01-02 | M | 0.16446 | -15.9% | -2.6230% | -89.5% |  |
| 2016-02-05 | LNKD@2011-05-19 | LNKD | 0.05534 | -43.6% | -2.4146% | -82.4% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | -0.06265 | -34.1% | 2.1349% | 72.8% |  |
| 2020-08-07 | AYX@2017-03-24 | AYX | -0.07311 | -28.2% | 2.0600% | 70.3% |  |
| 2018-05-23 | TIF@2004-01-02 | TIF | 0.08696 | 23.3% | 2.0253% | 69.1% |  |
| 2017-05-10 | NVDA@2004-01-02 | NVDA | -0.11066 | 17.8% | -1.9726% | -67.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | -0.08 |

## Trials

Trials in this window, every evaluation counted: **62,036**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
