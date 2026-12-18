# r2_ps14_liq_matched_horizon_rev__slowh_z2

-Z_2 to t-1 only in the slower half (slow >= 1/2).

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.14** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.94 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.16 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 15% / 6% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.11 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.68 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.61 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 13.8% |
| cost-model cost a year | 3.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.37% / 0.50% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.97 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.97 | 0.76 |
| residual Sharpe after momentum and reversal | 0.94 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 1.16 | 0.99 |
| rank IC x 100 | 0.09 | 0.14 |
| IC t-stat | 1.11 | 1.27 |
| P&L t-stat, gross, unsmoothed | 2.68 | 2.24 |
| Sharpe, gross, best-net half-life | 0.68 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.10 |
| best-net half-life | 40 | 60 |
| style R² | 0.64 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.14 | **0.94** | -0.02 | 0.61 | 0.73 |
| unsmoothed (h0) | 0.97 | 0.60 | -0.01 | 0.45 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.28 | -0.12 | -0.12 | 0.09 | 0.13 | -0.60 | -0.39 | -0.26 | -0.24 | 0.31 | 0.36 | 0.30 | 0.27 | -0.19 | 0.64 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.21 | 0.97 | -10.08% | 12.15% | 96.4% |
| 2 | -1.61 | 1.14 | -4.32% | 7.14% | 56.7% |
| 5 | -0.82 | 1.07 | -2.21% | 4.84% | 38.4% |
| 10 | -0.37 | 1.02 | -0.99% | 3.48% | 27.6% |
| 20 | -0.12 | 0.90 | -0.32% | 2.46% | 19.5% |
| 40 | -0.05 | 0.68 | -0.14% | 1.74% | 13.8% |
| 60 | -0.06 | 0.54 | -0.17% | 1.44% | 11.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.14 | 0.07 | -0.12 | 0.01 | 0.04 | 0.03 | -0.09 | -0.10 | 0.02 | 0.10 | 0.12 | -0.00 | -0.08 | 0.01 | 0.05 | 0.07 | -0.03 | -0.06 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 2.06 | -3.31 | 3.23 | -6.67 | 1.80 | 0.69 |
| 2013 | 0.01 | 1.96 | -4.59 | 1.47 | -10.39 | 1.14 | -0.24 |
| 2014 | 0.26 | 0.45 | -4.10 | 0.60 | -8.13 | 0.79 | -0.42 |
| 2015 | 0.27 | 1.90 | -2.81 | 1.91 | -6.99 | -0.68 | -1.49 |
| 2016 | -0.20 | -0.30 | -4.75 | 0.32 | -7.71 | 1.51 | 0.36 |
| 2017 | 0.06 | 1.57 | -3.41 | 1.40 | -8.57 | 0.25 | -0.78 |
| 2018 | 0.06 | 0.97 | -3.22 | 0.71 | -6.97 | -0.33 | -1.16 |
| 2019 | -0.15 | 1.07 | -3.44 | -0.80 | -8.91 | 2.36 | 1.45 |
| 2020 | 0.63 | 2.21 | 1.08 | 2.26 | 0.16 | 0.58 | 0.25 |
| 2021 | -0.35 | 0.65 | -2.00 | -0.64 | -5.95 | 1.03 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.14

- Top 1% of name-days: 64% of the gross P&L (15% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 3.09% against 3.06%).
- Against the market: long side 1.88% a year (Sharpe 0.81), short side 1.19% (Sharpe 0.39; positive = its names lagged the market); long share 61%. Raw: long 9.75%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.79% | 0.63 | 0.39 |
| mid | 34% | 1.03% | 0.89 | 0.29 |
| high | 41% | 1.25% | 1.19 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVI@2007-10-23 | CVI | -0.051% | -1.7% | 2292 |
| FARO@2004-01-02 | FARO | 0.038% | 1.2% | 2256 |
| ASBC@2004-01-02 | ASB | 0.036% | 1.2% | 2517 |
| NPO@2004-01-02 | NPO | 0.035% | 1.1% | 2517 |
| SC@2014-01-23 | SC | 0.034% | 1.1% | 1730 |
| HOLI@2008-08-01 | HOLI | 0.033% | 1.1% | 2272 |
| AMG@2004-01-02 | AMG | 0.033% | 1.1% | 2517 |
| COKE@2004-01-02 | COKE | -0.031% | -1.0% | 2517 |
| KAMNA@2004-01-02 | KAMN | 0.031% | 1.0% | 2517 |
| LAZ@2005-05-05 | LAZ | 0.030% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00230 | 71.5% | 0.1645% | 0.5% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.00316 | -48.7% | -0.1539% | -0.5% |  |
| 2019-06-27 | HHCw@2010-11-05 | HHC | 0.00331 | 41.8% | 0.1382% | 0.5% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | 0.00217 | -62.3% | -0.1351% | -0.4% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00201 | 62.9% | -0.1262% | -0.4% |  |
| 2014-11-03 | SAPE@2004-01-02 | SAPE | -0.00287 | 42.0% | -0.1207% | -0.4% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00146 | 82.0% | 0.1193% | 0.4% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | -0.00220 | 51.2% | -0.1128% | -0.4% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00258 | 42.1% | -0.1087% | -0.4% |  |
| 2015-08-07 | TNGO@2011-07-27 | TNGO | 0.00340 | -31.5% | -0.1072% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.97

- Top 1% of name-days: 51% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 2.35% against 2.32%).
- Against the market: long side 1.27% a year (Sharpe 0.53), short side 1.06% (Sharpe 0.36; positive = its names lagged the market); long share 55%. Raw: long 9.15%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 1.18% | 0.98 | 0.39 |
| mid | 17% | 0.40% | 0.36 | 0.29 |
| high | 32% | 0.74% | 0.76 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KAMNA@2004-01-02 | KAMN | 0.047% | 2.0% | 2453 |
| PBCT@2007-05-14 | PBCT | 0.036% | 1.5% | 2351 |
| CVI@2007-10-23 | CVI | -0.032% | -1.4% | 1200 |
| CNO@2004-01-02 | CNO | 0.031% | 1.3% | 2083 |
| NPO@2004-01-02 | NPO | 0.031% | 1.3% | 1994 |
| COKE@2004-01-02 | COKE | -0.030% | -1.3% | 1799 |
| MORN@2005-05-03 | MORN | -0.030% | -1.3% | 2517 |
| BPOP@2004-01-02 | BPOP | -0.029% | -1.3% | 1756 |
| NSC@2004-01-02 | NSC | 0.028% | 1.2% | 2486 |
| WERN@2004-01-02 | WERN | 0.028% | 1.2% | 2150 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-27 | GSM@2009-07-30 | GSM | 0.00253 | -62.3% | -0.1576% | -0.7% |  |
| 2019-06-06 | EROS@2013-11-13 | EROS | 0.00255 | -49.2% | -0.1253% | -0.5% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00144 | 71.5% | 0.1032% | 0.4% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00301 | 33.8% | -0.1018% | -0.4% |  |
| 2019-06-27 | HHCw@2010-11-05 | HHC | 0.00232 | 41.8% | 0.0969% | 0.4% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | -0.00164 | 57.8% | -0.0951% | -0.4% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00197 | 47.2% | -0.0931% | -0.4% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00147 | 62.9% | -0.0926% | -0.4% |  |
| 2014-11-03 | SAPE@2004-01-02 | SAPE | -0.00215 | 42.0% | -0.0903% | -0.4% |  |
| 2013-12-16 | AER@2006-11-21 | AER | -0.00259 | 33.1% | -0.0857% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.03 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **10,698**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
