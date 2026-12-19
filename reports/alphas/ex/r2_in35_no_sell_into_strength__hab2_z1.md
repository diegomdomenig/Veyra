# r2_in35_no_sell_into_strength__hab2_z1

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 2 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; (iv) no such sale known in the last 40 sessions; score +1 while all hold, for at most 40 sessions of a run, 0 elsewhere.

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.05** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.32 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.05 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 291% / 35% / -559% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 0.61 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0222 / 2.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.47 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -1.36 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.28% / 0.36% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | -0.16 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.17 | -0.32 |
| residual Sharpe after momentum and reversal | 0.32 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | -0.15 |
| rank IC x 100 | 0.36 | 0.18 |
| IC t-stat | 0.61 | 0.43 |
| P&L t-stat, gross, unsmoothed | -0.47 | -0.95 |
| Sharpe, gross, best-net half-life | 0.05 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.35 |
| best-net half-life | 2 | 2 |
| style R² | 0.24 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.05 | **0.32** | 0.02 | -0.12 | 0.13 |
| unsmoothed (h0) | -0.17 | 0.15 | 0.01 | -0.14 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.29 | -0.28 | -0.04 | 0.08 | -0.02 | -0.28 | 0.05 | 0.34 | -0.03 | 0.10 | -0.02 | -0.13 | -0.10 | -0.13 | -0.05 | 0.24 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | -0.17 | -1.06% | 0.80% | 6.4% |
| 2 | -0.34 | 0.05 | -0.44% | 0.46% | 3.7% |
| 5 | -0.42 | -0.11 | -0.57% | 0.36% | 2.8% |
| 10 | -0.57 | -0.30 | -0.82% | 0.32% | 2.6% |
| 20 | -0.48 | -0.22 | -0.74% | 0.31% | 2.4% |
| 40 | -0.37 | -0.09 | -0.61% | 0.33% | 2.6% |
| 60 | -0.58 | -0.30 | -1.00% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.58 | 0.01 | 0.03 | 0.52 | 0.62 | 0.66 | 0.85 | 0.50 | 0.12 | 0.33 | -0.03 | -0.07 | -0.55 | -0.24 | 0.08 | 0.13 | 0.42 | -0.07 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.36 | 0.24 | -0.41 | -0.62 | -1.68 | 0.24 | -0.41 |
| 2013 | 9.73 | -1.51 | -1.73 | -1.00 | -1.32 | -1.51 | -1.73 |
| 2014 | 1.26 | 1.59 | 0.94 | 1.61 | 0.56 | 1.59 | 0.94 |
| 2015 | -1.13 | 0.30 | -0.43 | 0.75 | -0.77 | 0.30 | -0.43 |
| 2016 | 0.79 | -0.65 | -1.22 | -1.28 | -2.24 | -0.65 | -1.22 |
| 2017 | -0.93 | 0.31 | 0.02 | 0.30 | -0.13 | 0.31 | 0.02 |
| 2018 | -0.88 | 1.75 | 0.96 | 1.30 | 0.08 | 1.75 | 0.96 |
| 2019 | 10.38 | -1.86 | -2.11 | -1.57 | -2.22 | -1.86 | -2.11 |
| 2020 | 1.79 | -0.39 | -0.65 | -1.06 | -1.47 | -0.39 | -0.65 |
| 2021 | -2.39 | 0.73 | 0.56 | 0.42 | 0.09 | 0.73 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.05

- Top 1% of name-days: 291% of the gross P&L (35% of the absolute contributions); top 10 names: -559%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.07% against 0.06%).
- Against the market: long side -0.28% a year (Sharpe -0.18), short side 0.36% (Sharpe 0.34; positive = its names lagged the market); long share -337%. Raw: long 0.54%, short -0.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -147% | -0.09% | -0.13 | 0.05 |
| mid | -118% | -0.07% | -0.10 | 0.05 |
| high | 365% | 0.23% | 0.28 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FOXF@2013-08-08 | FOXF | -0.066% | -104.7% | 168 |
| AKN@2004-11-24 | AKRX | -0.066% | -104.6% | 353 |
| CD@2004-01-02 | CAR | -0.064% | -100.8% | 459 |
| HUM@2004-01-02 | HUM | -0.060% | -95.3% | 459 |
| SLB@2004-01-02 | SLB | -0.051% | -80.2% | 459 |
| TPIC@2016-07-22 | TPIC | -0.046% | -72.5% | 125 |
| ARC@2004-02-12 | HTH | -0.044% | -68.9% | 459 |
| CXO@2007-08-03 | CXO | 0.043% | 67.2% | 447 |
| LBTYK@2005-09-07 | LBTYK | 0.039% | 61.4% | 379 |
| CBG@2004-06-10 | CBRE | -0.038% | -60.7% | 459 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | PXD@2004-01-02 | PXD | 0.02021 | -36.9% | -0.7462% | -117.8% |  |
| 2020-03-13 | GDOT@2010-07-22 | GDOT | 0.01815 | 32.8% | 0.5954% | 94.0% |  |
| 2020-03-12 | GDOT@2010-07-22 | GDOT | 0.01983 | -25.6% | -0.5072% | -80.1% |  |
| 2020-03-09 | PRSP@2004-01-02 | PB | 0.02038 | -22.1% | -0.4512% | -71.3% |  |
| 2020-03-10 | PXD@2004-01-02 | PXD | 0.02022 | 20.4% | 0.4131% | 65.2% |  |
| 2020-03-09 | TPIC@2016-07-22 | TPIC | 0.02041 | -18.3% | -0.3740% | -59.1% |  |
| 2020-05-01 | LBTYK@2005-09-07 | LBTYK | 0.01768 | 17.4% | 0.3071% | 48.5% |  |
| 2020-03-13 | PXD@2004-01-02 | PXD | 0.01810 | 16.5% | 0.2983% | 47.1% |  |
| 2020-03-12 | FLWS@2004-01-02 | FLWS | 0.02027 | -14.3% | -0.2905% | -45.9% |  |
| 2020-03-18 | GDOT@2010-07-22 | GDOT | 0.00966 | -29.7% | -0.2871% | -45.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: -84% of the gross P&L (37% of the absolute contributions); top 10 names: 99%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.22% against -0.22%).
- Against the market: long side -0.42% a year (Sharpe -0.25), short side 0.22% (Sharpe 0.21; positive = its names lagged the market); long share 216%. Raw: long 0.49%, short -0.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -38% | 0.08% | 0.12 | 0.04 |
| mid | 113% | -0.25% | -0.36 | 0.04 |
| high | 25% | -0.05% | -0.06 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SLB@2004-01-02 | SLB | -0.090% | 40.8% | 343 |
| HUM@2004-01-02 | HUM | -0.077% | 34.8% | 343 |
| FOXF@2013-08-08 | FOXF | -0.069% | 31.2% | 128 |
| PXD@2004-01-02 | PXD | -0.061% | 27.5% | 343 |
| CD@2004-01-02 | CAR | -0.060% | 26.9% | 343 |
| CBG@2004-06-10 | CBRE | -0.059% | 26.9% | 343 |
| PE@2014-05-23 | PE | 0.055% | -24.7% | 243 |
| STRA@2004-01-02 | STRA | 0.049% | -22.3% | 343 |
| XOM@2004-01-02 | XOM | 0.047% | -21.2% | 343 |
| LXU@2004-01-02 | LXU | 0.045% | -20.5% | 228 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | PXD@2004-01-02 | PXD | 0.02021 | -36.9% | -0.7462% | 33.8% |  |
| 2020-03-13 | GDOT@2010-07-22 | GDOT | 0.01576 | 32.8% | 0.5171% | -23.4% |  |
| 2020-03-12 | GDOT@2010-07-22 | GDOT | 0.01830 | -25.6% | -0.4682% | 21.2% |  |
| 2020-03-09 | PRSP@2004-01-02 | PB | 0.02038 | -22.1% | -0.4512% | 20.4% |  |
| 2016-12-21 | MACK@2012-03-29 | MACK | 0.02306 | -18.4% | -0.4251% | 19.3% |  |
| 2020-03-09 | TPIC@2016-07-22 | TPIC | 0.02041 | -18.3% | -0.3740% | 16.9% |  |
| 2020-06-11 | KRA@2009-12-17 | KRA | 0.02355 | -14.9% | -0.3505% | 15.9% |  |
| 2015-09-02 | HTWR@2009-02-25 | HTWR | 0.01587 | -20.8% | -0.3296% | 14.9% |  |
| 2016-03-18 | LXU@2004-01-02 | LXU | 0.01597 | 19.6% | 0.3131% | -14.2% |  |
| 2020-03-12 | SLB@2004-01-02 | SLB | 0.01824 | -17.0% | -0.3106% | 14.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.76 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **73,957**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
