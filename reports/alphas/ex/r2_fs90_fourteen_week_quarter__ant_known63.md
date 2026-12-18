# r2_fs90_fourteen_week_quarter__ant_known63

Both readings of the long quarter, +1: the anticipation window (main) and the 63 sessions from the long quarter's first filing (__known63).

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.55 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 273% / 53% / 45% |
| rank IC (1 session ahead), mean | -0.0037 |
| IC information ratio, annualised | -0.58 |
| IC t-stat (Newey-West, 10 lags) | -2.04 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0037 / -0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 2.00% |
| daily turnover | 7.0% |
| cost-model cost a year | 3.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.37% / -1.25% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.51 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.54 | 0.51 |
| residual Sharpe after momentum and reversal | 0.61 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.52 |
| rank IC x 100 | -0.37 | -0.14 |
| IC t-stat | -2.04 | -0.94 |
| P&L t-stat, gross, unsmoothed | 1.69 | 1.61 |
| Sharpe, gross, best-net half-life | 0.54 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.37 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.54 | **0.61** | -0.05 | -0.11 | 0.01 |
| unsmoothed (h0) | 0.54 | 0.61 | -0.04 | -0.11 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.06 | -0.05 | 0.04 | -0.00 | -0.05 | -0.04 | 0.06 | -0.01 | 0.01 | 0.03 | -0.01 | -0.01 | -0.04 | -0.03 | 0.02 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 0.54 | 1.56% | 1.23% | 9.7% |
| 2 | 0.35 | 0.54 | 2.00% | 0.88% | 7.0% |
| 5 | 0.31 | 0.48 | 1.72% | 0.70% | 5.6% |
| 10 | 0.20 | 0.36 | 0.97% | 0.58% | 4.6% |
| 20 | 0.10 | 0.27 | 0.42% | 0.47% | 3.7% |
| 40 | 0.10 | 0.28 | 0.35% | 0.39% | 3.1% |
| 60 | 0.11 | 0.30 | 0.33% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.37 | -0.40 | -0.42 | -0.34 | -0.37 | -0.36 | -0.47 | -0.50 | -0.45 | -0.45 | -0.37 | -0.37 | -0.34 | -0.28 | -0.26 | -0.27 | -0.23 | -0.34 | -0.40 | -0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | 2.70 | 2.41 | 3.09 | 2.70 | 2.70 | 2.41 |
| 2013 | -0.29 | -1.10 | -1.44 | -0.97 | -1.42 | -1.10 | -1.44 |
| 2014 | 0.22 | 1.45 | 1.20 | 1.27 | 0.94 | 1.45 | 1.20 |
| 2015 | -0.52 | -0.44 | -0.71 | 0.01 | -0.38 | -0.44 | -0.71 |
| 2016 | -0.08 | 1.13 | 0.90 | 1.18 | 0.88 | 1.13 | 0.90 |
| 2017 | -0.50 | 0.26 | 0.12 | 0.14 | -0.06 | 0.26 | 0.12 |
| 2018 | -0.12 | 1.05 | 0.90 | 0.92 | 0.73 | 1.05 | 0.90 |
| 2019 | -1.30 | 0.27 | 0.13 | 0.02 | -0.15 | 0.27 | 0.13 |
| 2020 | -0.21 | 0.63 | 0.41 | 0.64 | 0.36 | 0.63 | 0.41 |
| 2021 | -0.83 | -0.33 | -0.57 | -0.17 | -0.47 | -0.33 | -0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.54

- Top 1% of name-days: 273% of the gross P&L (53% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 3.19% against 3.13%).
- Against the market: long side 4.37% a year (Sharpe 0.71), short side -1.25% (Sharpe -0.49; positive = its names lagged the market); long share 140%. Raw: long 12.30%, short -9.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.24% | 0.28 | 0.32 |
| mid | 35% | 1.10% | 0.34 | 0.31 |
| high | 26% | 0.80% | 0.25 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | 0.578% | 18.5% | 1466 |
| FNSR@2004-01-02 |  | -0.522% | -16.7% | 1944 |
| CREE@2004-01-02 | WOLF | 0.515% | 16.5% | 2512 |
| DLTH@2015-11-20 | DLTH | -0.475% | -15.2% | 811 |
| SYMC@2004-01-02 | NLOK | 0.351% | 11.2% | 2512 |
| GMCR@2004-01-02 |  | 0.350% | 11.2% | 1068 |
| CBRL@2004-01-02 | CBRL | 0.311% | 9.9% | 2512 |
| WGO@2004-01-02 | WGO | 0.309% | 9.9% | 2009 |
| COHR@2004-01-02 | COHR | -0.278% | -8.9% | 2512 |
| UNFI@2004-01-02 | UNFI | 0.260% | 8.3% | 2512 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.18441 | 25.7% | 4.7375% | 15.2% |  |
| 2019-01-09 | SGH@2017-05-24 | SGH | 0.17739 | -25.0% | -4.4417% | -14.2% |  |
| 2017-08-02 | BOOT@2014-10-30 | BOOT | 0.17908 | 17.0% | 3.0457% | 9.7% |  |
| 2017-09-25 | BOOT@2014-10-30 | BOOT | 0.30861 | 8.9% | 2.7377% | 8.8% |  |
| 2017-10-20 | BOOT@2014-10-30 | BOOT | 0.29524 | 7.8% | 2.3006% | 7.4% |  |
| 2014-08-12 | LIZ@2004-01-02 | KATE | 0.08709 | -25.4% | -2.2115% | -7.1% |  |
| 2017-09-01 | BOOT@2014-10-30 | BOOT | 0.30364 | 7.2% | 2.1742% | 7.0% |  |
| 2019-04-05 | DLTH@2015-11-20 | DLTH | 0.08441 | -25.2% | -2.1301% | -6.8% |  |
| 2015-09-11 | FNSR@2004-01-02 | FNSR | 0.10762 | -18.4% | -1.9850% | -6.3% |  |
| 2019-08-13 | SYMC@2004-01-02 | SYMC | 0.28815 | 6.7% | 1.9281% | 6.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: 281% of the gross P&L (53% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 3.08% against 3.03%).
- Against the market: long side 4.31% a year (Sharpe 0.71), short side -1.28% (Sharpe -0.51; positive = its names lagged the market); long share 142%. Raw: long 12.13%, short -9.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 1.17% | 0.28 | 0.31 |
| mid | 39% | 1.19% | 0.37 | 0.30 |
| high | 22% | 0.68% | 0.21 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CREE@2004-01-02 | WOLF | 0.505% | 16.7% | 2468 |
| FNSR@2004-01-02 |  | -0.478% | -15.8% | 1900 |
| DLTH@2015-11-20 | DLTH | -0.447% | -14.7% | 767 |
| SYMC@2004-01-02 | NLOK | 0.349% | 11.5% | 2468 |
| BOOT@2014-10-30 | BOOT | 0.336% | 11.1% | 1422 |
| GMCR@2004-01-02 |  | 0.328% | 10.8% | 1068 |
| WGO@2004-01-02 | WGO | 0.315% | 10.4% | 1965 |
| CBRL@2004-01-02 | CBRL | 0.272% | 9.0% | 2468 |
| SONO@2018-08-02 | SONO | 0.271% | 8.9% | 603 |
| COHR@2004-01-02 | COHR | -0.267% | -8.8% | 2468 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-09 | SGH@2017-05-24 | SGH | 0.18701 | -25.0% | -4.6827% | -15.5% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.16833 | 25.7% | 4.3243% | 14.3% |  |
| 2017-08-02 | BOOT@2014-10-30 | BOOT | 0.20375 | 17.0% | 3.4654% | 11.4% |  |
| 2017-09-01 | BOOT@2014-10-30 | BOOT | 0.30429 | 7.2% | 2.1788% | 7.2% |  |
| 2014-08-12 | LIZ@2004-01-02 | KATE | 0.07821 | -25.4% | -1.9859% | -6.6% |  |
| 2019-10-02 | SFIX@2017-11-17 | SFIX | 0.18298 | -10.8% | -1.9839% | -6.5% |  |
| 2019-04-05 | DLTH@2015-11-20 | DLTH | 0.07842 | -25.2% | -1.9788% | -6.5% |  |
| 2019-08-13 | SYMC@2004-01-02 | SYMC | 0.28815 | 6.7% | 1.9281% | 6.4% |  |
| 2017-08-29 | BOOT@2014-10-30 | BOOT | 0.30435 | -6.0% | -1.8268% | -6.0% |  |
| 2017-09-05 | BOOT@2014-10-30 | BOOT | 0.31712 | -5.8% | -1.8267% | -6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.57 | -0.54 |

## Trials

Trials in this window, every evaluation counted: **62,778**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
