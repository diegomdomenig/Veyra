# r2_pr2_lowrisk_short_leg_kink__half_s

Main score in the less liquid half only (ranks 1,001-2,000).

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -45% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.55 |
| IC t-stat (Newey-West, 10 lags) | 4.97 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 5.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.10 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 5.2% |
| cost-model cost a year | 2.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.46% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.52.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.30 |
| residual Sharpe after momentum and reversal | 0.49 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.42 |
| rank IC x 100 | 0.43 | 0.60 |
| IC t-stat | 4.97 | 5.26 |
| P&L t-stat, gross, unsmoothed | 2.10 | 0.91 |
| Sharpe, gross, best-net half-life | 0.56 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.01 |
| best-net half-life | 20 | 60 |
| style R² | 0.39 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.49** | -0.04 | 0.22 | 0.16 |
| unsmoothed (h0) | 0.72 | 0.49 | -0.04 | 0.22 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.10 | -0.33 | -0.07 | 0.14 | -0.40 | -0.23 | -0.12 | -0.04 | -0.06 | 0.16 | 0.19 | 0.30 | 0.16 | -0.20 | 0.39 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | 0.72 | -1.40% | 2.69% | 21.3% |
| 2 | -0.13 | 0.69 | -0.27% | 1.48% | 11.7% |
| 5 | 0.05 | 0.68 | 0.11% | 1.08% | 8.6% |
| 10 | 0.15 | 0.66 | 0.31% | 0.84% | 6.7% |
| 20 | 0.16 | 0.56 | 0.36% | 0.65% | 5.2% |
| 40 | 0.14 | 0.47 | 0.34% | 0.51% | 4.1% |
| 60 | 0.13 | 0.42 | 0.32% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.41 | 0.39 | 0.37 | 0.35 | 0.37 | 0.35 | 0.34 | 0.34 | 0.31 | 0.28 | 0.28 | 0.27 | 0.27 | 0.25 | 0.26 | 0.24 | 0.24 | 0.24 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.81 | 2.57 | 0.74 | 2.57 | 0.74 | 1.66 | 1.14 |
| 2013 | 0.40 | -0.56 | -2.59 | -0.56 | -2.59 | 0.50 | -0.04 |
| 2014 | 0.05 | 0.10 | -1.86 | 0.10 | -1.86 | 0.06 | -0.43 |
| 2015 | 0.37 | 0.53 | -1.08 | 0.53 | -1.08 | 0.44 | -0.01 |
| 2016 | 0.58 | 0.36 | -1.13 | 0.36 | -1.13 | 0.50 | 0.08 |
| 2017 | 0.38 | 0.01 | -1.53 | 0.01 | -1.53 | 0.40 | -0.02 |
| 2018 | 0.15 | 0.66 | -0.91 | 0.66 | -0.91 | 1.11 | 0.66 |
| 2019 | 0.57 | 1.85 | 0.31 | 1.85 | 0.31 | 0.69 | 0.27 |
| 2020 | 0.27 | 0.56 | -0.22 | 0.56 | -0.22 | -0.54 | -0.83 |
| 2021 | 0.74 | 1.42 | 0.17 | 1.42 | 0.17 | 1.52 | 1.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: -45% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.66% against 1.54%).
- Against the market: long side 0.95% a year (Sharpe 0.43), short side 0.58% (Sharpe 0.30; positive = its names lagged the market); long share 62%. Raw: long 8.83%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 117% | 1.80% | 0.89 | 0.65 |
| mid | -17% | -0.26% | -0.19 | 0.35 |
| high | 0% | 0.00% | 0.20 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VECO@2004-01-02 | VECO | 0.058% | 3.8% | 2169 |
| BKE@2004-01-02 | BKE | 0.052% | 3.4% | 2427 |
| ZGNX@2010-11-23 | ZGNX | -0.052% | -3.4% | 1290 |
| SCS@2004-01-02 | SCS | 0.050% | 3.3% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.049% | -3.2% | 1368 |
| AEL@2004-01-02 | AEL | 0.049% | 3.2% | 2448 |
| UNT@2004-01-02 | UNT | -0.046% | -3.0% | 1929 |
| TSRA@2004-01-02 | XPER | 0.046% | 3.0% | 2517 |
| MED@2004-01-02 | MED | -0.042% | -2.7% | 2074 |
| UCO@2004-01-02 | AROC | -0.042% | -2.7% | 1746 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00684 | 57.0% | 0.3895% | 2.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00348 | 99.8% | 0.3469% | 2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00178 | 193.5% | -0.3450% | -2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00162 | 168.1% | -0.2718% | -1.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00215 | 112.4% | -0.2417% | -1.6% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00264 | 89.7% | 0.2370% | 1.5% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00266 | -81.4% | -0.2166% | -1.4% | yes |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00246 | 83.9% | 0.2061% | 1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00111 | 172.2% | -0.1918% | -1.2% |  |
| 2021-06-02 | CNST@2018-07-19 | CNST | 0.00260 | 65.9% | 0.1710% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.41 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **7,800**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
