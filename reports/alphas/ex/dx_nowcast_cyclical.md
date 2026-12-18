# dx_nowcast_cyclical

GDPNow revisions summed over 21 sessions (scaled by their RMS over the last 987 sessions) x 252-session beta of the SIC2-relative return on XLI minus XLP (from 2014-05 only) [w=21, rank].

Family D, catalogue idea R10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.30 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.41 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 14% / 9% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.62 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.25 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 7.1% |
| cost-model cost a year | 2.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 68% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.42 | **0.30** | -0.04 | 0.16 | 0.04 |
| unsmoothed (h0) | 0.42 | 0.30 | -0.04 | 0.16 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.06 | -0.02 | 0.02 | 0.08 | -0.03 | -0.05 | 0.09 | -0.07 | -0.03 | -0.03 | -0.05 | -0.06 | 0.05 | 0.03 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.42 | -0.70% | 1.78% | 14.1% |
| 2 | -0.45 | 0.11 | -1.27% | 1.37% | 10.9% |
| 5 | -0.19 | 0.24 | -0.53% | 1.02% | 8.1% |
| 10 | -0.07 | 0.32 | -0.20% | 0.89% | 7.1% |
| 20 | -0.24 | 0.10 | -0.65% | 0.73% | 5.8% |
| 40 | -0.33 | -0.03 | -0.84% | 0.58% | 4.6% |
| 60 | -0.29 | -0.02 | -0.76% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | -0.02 | -0.02 | 0.13 | 0.13 | 0.05 | 0.05 | -0.03 | -0.08 | -0.19 | -0.06 | -0.01 | -0.08 | -0.13 | -0.19 | -0.24 | -0.23 | -0.24 | -0.26 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -0.20 | -0.08 | -1.61 | -0.08 | -1.61 | 1.39 | 0.77 |
| 2015 | -0.35 | 0.23 | -0.58 | 0.23 | -0.58 | -0.31 | -0.73 |
| 2016 | -0.42 | -0.82 | -1.46 | -0.82 | -1.46 | -0.01 | -0.43 |
| 2017 | 0.12 | 0.18 | -1.32 | 0.18 | -1.32 | 0.33 | -0.28 |
| 2018 | 0.18 | -0.03 | -1.47 | -0.03 | -1.47 | -0.83 | -1.59 |
| 2019 | 0.23 | 0.53 | -0.94 | 0.53 | -0.94 | -0.72 | -1.48 |
| 2020 | 0.14 | 0.62 | 0.34 | 0.62 | 0.34 | 1.23 | 0.98 |
| 2021 | 1.14 | 2.06 | 1.68 | 2.06 | 1.68 | 1.02 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.42

- Top 1% of name-days: 56% of the gross P&L (14% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.19% against 1.27%).
- Against the market: long side 0.84% a year (Sharpe 0.49), short side 0.41% (Sharpe 0.26; positive = its names lagged the market); long share 67%. Raw: long 6.16%, short -4.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.11% | -0.10 | 0.25 |
| mid | 48% | 0.61% | 0.43 | 0.25 |
| high | 61% | 0.78% | 0.54 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.073% | 5.8% | 445 |
| AMC@2013-12-18 | AMC | -0.048% | -3.8% | 1371 |
| GEB@2004-01-02 | INO | -0.045% | -3.5% | 1185 |
| TRGP@2010-12-07 | TRGP | 0.044% | 3.5% | 1910 |
| PBYI@2012-10-19 | PBYI | 0.043% | 3.4% | 1831 |
| TWOU@2014-03-28 | TWOU | 0.041% | 3.2% | 1475 |
| CLNE@2007-05-25 | CLNE | 0.039% | 3.1% | 529 |
| AXSM@2015-11-19 | AXSM | -0.038% | -3.0% | 575 |
| GERN@2004-01-02 | GERN | 0.037% | 2.9% | 41 |
| MPET@2004-01-02 | TELL | -0.036% | -2.8% | 402 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00574 | 95.2% | -0.5465% | -4.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00233 | 151.2% | 0.3523% | 2.8% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00404 | 73.9% | 0.2986% | 2.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00260 | 103.9% | -0.2700% | -2.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00088 | 295.4% | 0.2594% | 2.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00340 | 70.5% | -0.2397% | -1.9% |  |
| 2021-05-27 | AMC@2013-12-18 | AMC | -0.00547 | 35.6% | -0.1945% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00104 | 171.6% | 0.1783% | 1.4% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00279 | -62.9% | 0.1754% | 1.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00180 | 96.0% | 0.1732% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.23 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **71,003**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
