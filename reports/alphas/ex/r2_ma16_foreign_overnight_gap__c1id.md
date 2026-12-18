# r2_ma16_foreign_overnight_gap__c1id

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: close form split: six-country exposures times the country ETFs' open-to-close moves of t-1 (US hours, purged of SPY's), orthogonal to the stock's residual return of t-1.

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.74 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 11% / 14% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 2.05 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 2.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.80 |
| Sharpe, net of 5 bps/side, best-gross half-life | -9.27 |
| Sharpe, net, traded one session later | -1.13 |
| Sharpe, net of the cost model ($100M) | -2.77 |
| annual return, net of 5 bps | -1.25% |
| daily turnover | 15.1% |
| cost-model cost a year | 5.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.51 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.74 | 0.16 |
| residual Sharpe after momentum and reversal | 0.77 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.49 |
| rank IC x 100 | 0.18 | 0.06 |
| IC t-stat | 2.05 | 0.49 |
| P&L t-stat, gross, unsmoothed | 2.34 | 0.55 |
| Sharpe, gross, best-net half-life | 0.58 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.80 | -0.51 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.74 | **0.77** | 0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.74 | 0.77 | 0.00 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | 0.10 | -0.07 | 0.01 | -0.04 | 0.31 | 0.09 | 0.22 | 0.01 | -0.14 | -0.23 | -0.12 | -0.17 | 0.14 | 0.15 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.27 | 0.74 | -15.03% | 15.95% | 126.5% |
| 2 | -5.71 | 0.66 | -9.21% | 10.00% | 79.4% |
| 5 | -3.74 | 0.48 | -5.97% | 6.48% | 51.4% |
| 10 | -2.67 | 0.36 | -4.20% | 4.52% | 35.8% |
| 20 | -1.75 | 0.44 | -2.74% | 3.18% | 25.2% |
| 40 | -1.14 | 0.48 | -1.79% | 2.29% | 18.2% |
| 60 | -0.80 | 0.58 | -1.25% | 1.91% | 15.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.18 | 0.04 | -0.02 | -0.06 | -0.16 | 0.05 | -0.02 | 0.12 | -0.04 | -0.10 | -0.01 | 0.02 | -0.03 | 0.07 | 0.03 | 0.07 | -0.05 | -0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.68 | -13.41 | 0.68 | -13.41 | 0.41 | -1.68 |
| 2013 | -0.03 | -0.06 | -15.27 | -0.06 | -15.27 | 0.84 | -0.21 |
| 2014 | 0.15 | 0.87 | -14.66 | 0.87 | -14.66 | 1.46 | 0.02 |
| 2015 | -0.02 | 0.32 | -9.20 | 0.32 | -9.20 | 2.43 | 1.19 |
| 2016 | 0.60 | 1.72 | -6.39 | 1.72 | -6.39 | -0.44 | -2.29 |
| 2017 | 0.01 | 0.45 | -10.97 | 0.45 | -10.97 | 0.60 | -0.91 |
| 2018 | 0.42 | 1.24 | -11.12 | 1.24 | -11.12 | -0.41 | -1.97 |
| 2019 | 0.39 | 1.14 | -9.27 | 1.14 | -9.27 | 0.77 | -0.53 |
| 2020 | -0.31 | -0.73 | -7.13 | -0.73 | -7.13 | 0.48 | -0.66 |
| 2021 | 0.41 | 2.29 | -6.87 | 2.29 | -6.87 | -0.10 | -1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.74

- Top 1% of name-days: 34% of the gross P&L (11% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.14% against 1.16%).
- Against the market: long side 1.02% a year (Sharpe 0.85), short side 0.15% (Sharpe 0.13; positive = its names lagged the market); long share 87%. Raw: long 8.90%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.20% | 0.24 | 0.30 |
| mid | 63% | 0.73% | 0.91 | 0.32 |
| high | 20% | 0.23% | 0.26 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | 0.033% | 2.9% | 2517 |
| LE@2014-04-07 | LE | 0.033% | 2.8% | 1383 |
| NVAX@2004-01-02 | NVAX | 0.028% | 2.4% | 984 |
| ALNY@2004-05-28 | ALNY | -0.026% | -2.3% | 2517 |
| ALK@2004-01-02 | ALK | 0.024% | 2.1% | 2517 |
| AVGO@2009-08-06 | AVGO | 0.024% | 2.1% | 2517 |
| NTGR@2004-01-02 | NTGR | 0.024% | 2.0% | 2517 |
| OXM@2004-01-02 | OXM | -0.024% | -2.0% | 2517 |
| MANH@2004-01-02 | MANH | 0.024% | 2.0% | 2517 |
| CVLT@2006-09-22 | CVLT | 0.023% | 2.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00116 | 171.6% | -0.1998% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00083 | 230.9% | -0.1918% | -1.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00100 | 120.1% | 0.1196% | 1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00061 | 172.2% | 0.1047% | 0.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00112 | 92.7% | -0.1035% | -0.9% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00118 | -73.9% | 0.0873% | 0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00064 | 134.8% | -0.0857% | -0.7% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00089 | 92.8% | -0.0830% | -0.7% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00117 | -69.2% | -0.0806% | -0.7% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00113 | 69.6% | -0.0789% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.28 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **34,400**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
