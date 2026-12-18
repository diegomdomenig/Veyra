# r2_sh26_svr_deretailed_proxy__1530_vol_offx

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; as __1530_vol, dsv from the regression on the off-exchange share only.

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.40** |
| Sharpe, gross, unsmoothed | 2.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.33 / 2.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.60 / 2.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 28% / -3% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.79 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | 0.0114 / 8.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 7.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.16 |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -1.47 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 7.9% |
| cost-model cost a year | 2.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / -0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.40 | 2.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.40 | 2.37 |
| residual Sharpe after momentum and reversal | 2.33 | 2.31 |
| Sharpe, gross, returns clipped at ±30% | 2.60 | 2.55 |
| rank IC x 100 | 0.19 | 0.22 |
| IC t-stat | 1.79 | 2.16 |
| P&L t-stat, gross, unsmoothed | 7.03 | 6.98 |
| Sharpe, gross, best-net half-life | 0.45 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.40 | **2.33** | -0.01 | 0.08 | 0.01 |
| unsmoothed (h0) | 2.40 | 2.33 | -0.01 | 0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.13 | -0.14 | 0.04 | 0.02 | -0.07 | -0.05 | -0.23 | 0.03 | 0.10 | -0.05 | 0.03 | 0.04 | 0.05 | 0.03 | 0.13 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.16 | 2.40 | -12.68% | 18.33% | 145.4% |
| 2 | -2.41 | 1.55 | -4.42% | 7.01% | 55.6% |
| 5 | -1.45 | 1.05 | -2.35% | 3.81% | 30.3% |
| 10 | -1.00 | 0.75 | -1.53% | 2.43% | 19.3% |
| 20 | -0.72 | 0.55 | -1.06% | 1.62% | 12.9% |
| 40 | -0.49 | 0.44 | -0.75% | 1.17% | 9.3% |
| 60 | -0.34 | 0.45 | -0.54% | 1.00% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | -0.00 | 0.09 | -0.04 | -0.03 | 0.03 | 0.03 | -0.04 | -0.11 | 0.02 | 0.02 | -0.12 | 0.16 | -0.08 | 0.07 | -0.02 | -0.10 | -0.05 | 0.09 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 5.02 | -4.07 | 5.02 | -4.07 | 2.02 | 0.96 |
| 2013 | 0.46 | 2.89 | -6.71 | 2.89 | -6.71 | 0.34 | -0.66 |
| 2014 | 0.36 | 3.13 | -5.76 | 3.13 | -5.76 | 2.70 | 1.60 |
| 2015 | 0.69 | 4.17 | -3.73 | 4.17 | -3.73 | 0.67 | -0.29 |
| 2016 | 0.02 | 3.25 | -4.47 | 3.25 | -4.47 | 1.00 | 0.02 |
| 2017 | 0.38 | 3.08 | -4.55 | 3.08 | -4.55 | 1.09 | -0.02 |
| 2018 | 0.43 | 2.28 | -6.39 | 2.28 | -6.39 | 1.22 | 0.22 |
| 2019 | -0.30 | 2.08 | -5.25 | 2.08 | -5.25 | 0.01 | -0.71 |
| 2020 | 0.34 | 1.56 | -3.99 | 1.56 | -3.99 | -0.49 | -0.96 |
| 2021 | -0.67 | -1.41 | -7.73 | -1.41 | -7.73 | -1.21 | -1.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.40

- Top 1% of name-days: 64% of the gross P&L (28% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 2.60 (return a year 6.07% against 5.90%).
- Against the market: long side 4.33% a year (Sharpe 2.14), short side 1.56% (Sharpe 0.75; positive = its names lagged the market); long share 73%. Raw: long 12.21%, short -6.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 1.75% | 1.09 | 0.36 |
| mid | 46% | 2.71% | 1.73 | 0.34 |
| high | 24% | 1.44% | 1.09 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.106% | -1.8% | 2110 |
| STRP@2013-08-01 |  | -0.101% | -1.7% | 527 |
| GSM@2009-07-30 | GSM | 0.076% | 1.3% | 1742 |
| MLNX@2007-02-08 |  | 0.072% | 1.2% | 2093 |
| CONN@2004-01-02 | CONN | 0.070% | 1.2% | 1937 |
| TGI@2004-01-02 | TGI | -0.069% | -1.2% | 2517 |
| IMGN@2004-01-02 | IMGN | 0.068% | 1.2% | 1474 |
| GCO@2004-01-02 | GCO | -0.065% | -1.1% | 2516 |
| AMC@2013-12-18 | AMC | -0.063% | -1.1% | 1425 |
| FLXN@2014-02-12 |  | -0.062% | -1.1% | 1198 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00694 | 151.2% | -1.0494% | -1.8% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | -0.01030 | -49.5% | 0.5094% | 0.9% |  |
| 2020-11-30 | APPN@2017-05-25 | APPN | -0.01830 | -27.8% | 0.5085% | 0.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00538 | 92.4% | -0.4972% | -0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00283 | 170.8% | -0.4839% | -0.8% |  |
| 2015-12-28 | MVSN@2004-01-02 | ROVI | -0.04071 | 11.7% | -0.4749% | -0.8% |  |
| 2020-11-30 | MSTR@2004-01-02 | MSTR | 0.01794 | 26.4% | 0.4728% | 0.8% |  |
| 2017-11-27 | SQ@2015-11-19 | SQ | -0.02897 | -16.0% | 0.4648% | 0.8% |  |
| 2019-12-26 | RAD@2004-01-02 | RAD | 0.02455 | 18.9% | 0.4639% | 0.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00614 | 74.6% | -0.4581% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.35 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **64,990**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
