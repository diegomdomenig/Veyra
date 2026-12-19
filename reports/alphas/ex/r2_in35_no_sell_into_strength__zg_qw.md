# r2_in35_no_sell_into_strength__zg_qw

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) > 0 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; (iv) no such sale known in the last 40 sessions; (iv) replaced by: no such sale known since the window opened (the WINSTART session); score min(Z, 4) while all hold, for at most 40 sessions of a run, 0 elsewhere; z transform (strength sizes the bet).

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.10** |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.01 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.08 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2062% / 32% / -205% |
| rank IC (1 session ahead), mean | -0.0043 |
| IC information ratio, annualised | -0.77 |
| IC t-stat (Newey-West, 10 lags) | -2.35 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0055 / 1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.84 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.82 |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.12% / -0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.10 | -0.23 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.29 | -0.39 |
| residual Sharpe after momentum and reversal | -0.01 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.08 | -0.19 |
| rank IC x 100 | -0.43 | -0.29 |
| IC t-stat | -2.35 | -2.02 |
| P&L t-stat, gross, unsmoothed | -0.84 | -1.16 |
| Sharpe, gross, best-net half-life | -0.18 | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.53 |
| best-net half-life | 40 | 60 |
| style R² | 0.21 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.10 | **-0.01** | 0.07 | -0.10 | 0.07 |
| unsmoothed (h0) | -0.29 | -0.13 | 0.05 | -0.15 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.24 | -0.11 | 0.05 | 0.01 | -0.22 | 0.31 | 0.15 | 0.11 | 0.16 | -0.11 | -0.18 | -0.04 | -0.08 | 0.01 | 0.21 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.83 | -0.29 | -3.95% | 3.11% | 24.7% |
| 2 | -1.13 | -0.21 | -2.38% | 1.72% | 13.6% |
| 5 | -0.82 | -0.10 | -1.64% | 1.20% | 9.5% |
| 10 | -0.73 | -0.17 | -1.34% | 0.78% | 6.2% |
| 20 | -0.68 | -0.20 | -1.10% | 0.53% | 4.2% |
| 40 | -0.64 | -0.18 | -0.90% | 0.39% | 3.1% |
| 60 | -0.65 | -0.20 | -0.85% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.43 | -0.44 | -0.44 | -0.38 | -0.49 | -0.37 | -0.35 | -0.32 | -0.37 | -0.39 | -0.31 | -0.36 | -0.47 | -0.40 | -0.45 | -0.47 | -0.45 | -0.44 | -0.31 | -0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | -1.00 | -1.70 | -1.62 | -3.21 | -1.31 | -1.82 |
| 2013 | -0.32 | 0.34 | -0.52 | 0.85 | -0.74 | 0.79 | 0.22 |
| 2014 | -0.15 | 1.38 | 0.65 | 0.85 | -0.83 | 0.10 | -0.41 |
| 2015 | -1.52 | 1.32 | 0.55 | 1.17 | -0.43 | 1.32 | 0.86 |
| 2016 | -0.01 | 0.20 | -0.54 | 0.53 | -1.16 | 0.78 | 0.31 |
| 2017 | -0.72 | -1.56 | -2.39 | -1.42 | -3.34 | -0.87 | -1.31 |
| 2018 | -0.60 | 0.84 | 0.07 | 1.63 | 0.00 | -0.49 | -0.95 |
| 2019 | -0.09 | -0.07 | -0.82 | -0.46 | -2.15 | -0.42 | -0.89 |
| 2020 | 0.15 | -1.58 | -2.16 | -2.50 | -3.59 | -1.62 | -1.98 |
| 2021 | -1.80 | -0.02 | -0.68 | -0.81 | -2.25 | 0.56 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.10

- Top 1% of name-days: -2062% of the gross P&L (32% of the absolute contributions); top 10 names: -205%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.17% against -0.20%).
- Against the market: long side -0.03% a year (Sharpe -0.01), short side -0.14% (Sharpe -0.10; positive = its names lagged the market); long share 20%. Raw: long 7.55%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -103% | 0.20% | 0.16 | 0.27 |
| mid | 161% | -0.32% | -0.25 | 0.30 |
| high | 42% | -0.08% | -0.07 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLDR@2005-06-22 | BLDR | 0.130% | -66.0% | 1494 |
| MMSI@2004-01-02 | MMSI | 0.104% | -52.6% | 2414 |
| BIO@2004-01-02 | BIO | 0.102% | -51.5% | 2414 |
| PRFT@2004-01-02 | PRFT | 0.095% | -47.9% | 568 |
| CAG@2004-01-02 | CAG | -0.089% | 45.3% | 2414 |
| CACC@2004-01-02 | CACC | 0.079% | -40.1% | 2041 |
| PANL@2004-01-02 | OLED | -0.079% | 39.8% | 2414 |
| WOR@2004-01-02 | WOR | -0.077% | 39.0% | 2414 |
| HMSY@2004-01-02 |  | 0.070% | -35.5% | 2269 |
| HGG@2007-07-20 | HGG | 0.069% | -35.0% | 814 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-05-13 | DXPE@2004-01-02 | DXPE | 0.01553 | -39.3% | -0.6101% | 30.9% |  |
| 2016-11-10 | CAG@2004-01-02 | CAG | 0.01792 | -28.3% | -0.5072% | 25.7% |  |
| 2017-11-14 | BWLD@2004-01-02 | BWLD | 0.02099 | 24.0% | 0.5030% | -25.5% |  |
| 2018-05-09 | CUTR@2004-03-31 | CUTR | 0.01391 | -30.1% | -0.4192% | 21.3% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00509 | 81.1% | 0.4127% | -20.9% |  |
| 2019-10-28 | TIF@2004-01-02 | TIF | 0.01286 | 31.6% | 0.4068% | -20.6% |  |
| 2020-03-09 | PXD@2004-01-02 | PXD | 0.01085 | -36.9% | -0.4006% | 20.3% |  |
| 2012-10-25 | GDI@2004-01-02 | GDI | 0.01884 | 20.5% | 0.3872% | -19.6% |  |
| 2017-07-20 | AVA@2004-01-02 | AVA | 0.01862 | 20.7% | 0.3847% | -19.5% |  |
| 2017-11-03 | RMAX@2013-10-02 | RMAX | 0.01816 | -21.1% | -0.3825% | 19.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.29

- Top 1% of name-days: -697% of the gross P&L (37% of the absolute contributions); top 10 names: -79%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -0.68% against -0.64%).
- Against the market: long side -0.43% a year (Sharpe -0.17), short side -0.17% (Sharpe -0.12; positive = its names lagged the market); long share 72%. Raw: long 6.65%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | 0.03% | 0.02 | 0.24 |
| mid | 126% | -0.80% | -0.57 | 0.26 |
| high | -21% | 0.13% | 0.11 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VLTR@2004-07-29 |  | 0.127% | -20.0% | 415 |
| BLDR@2005-06-22 | BLDR | 0.081% | -12.7% | 1261 |
| TREE@2008-08-21 | TREE | -0.080% | 12.6% | 1408 |
| KOP@2006-02-01 | KOP | 0.077% | -12.1% | 2121 |
| WWE@2004-01-02 | WWE | 0.077% | -12.1% | 2121 |
| TPIC@2016-07-22 | TPIC | -0.076% | 12.0% | 587 |
| AVA@2004-01-02 | AVA | 0.076% | -11.9% | 2121 |
| CACC@2004-01-02 | CACC | 0.075% | -11.8% | 1778 |
| HGG@2007-07-20 | HGG | 0.073% | -11.5% | 754 |
| FNF@2006-10-25 | FNF | 0.073% | -11.4% | 2121 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-08-15 | VLTR@2004-07-29 | VLTR | 0.02395 | 54.8% | 1.3124% | -20.6% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.01067 | 81.1% | 0.8651% | -13.6% |  |
| 2013-08-21 | INCY@2004-01-02 | INCY | 0.01995 | 33.5% | 0.6681% | -10.5% |  |
| 2014-05-13 | DXPE@2004-01-02 | DXPE | 0.01614 | -39.3% | -0.6340% | 10.0% |  |
| 2014-07-28 | FDO@2004-01-02 | FDO | 0.02234 | 24.9% | 0.5553% | -8.7% |  |
| 2020-07-27 | KOP@2006-02-01 | KOP | 0.02411 | 22.2% | 0.5361% | -8.4% |  |
| 2012-03-12 | ZOLL@2004-01-02 | ZOLL | 0.02237 | 23.8% | 0.5314% | -8.3% |  |
| 2017-07-20 | AVA@2004-01-02 | AVA | 0.02300 | 20.7% | 0.4751% | -7.5% |  |
| 2018-06-19 | FMI@2013-09-25 | FMI | 0.01536 | 28.5% | 0.4372% | -6.9% |  |
| 2017-11-14 | BWLD@2004-01-02 | BWLD | 0.01802 | 24.0% | 0.4319% | -6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.46 | -0.34 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **73,999**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
