# r2_xs11_uncovered_filing__zc

As main with the two-day reaction CAR(t0, t0+1) / (sigma63 sqrt 2), clipped +-3.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.00 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.02 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -191% / 20% / 2187% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.15 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.50 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.21% / 0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | 0.21 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.25 | -0.28 |
| residual Sharpe after momentum and reversal | 0.00 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | 0.22 |
| rank IC x 100 | 0.01 | 0.00 |
| IC t-stat | 0.15 | 0.08 |
| P&L t-stat, gross, unsmoothed | -0.79 | -0.92 |
| Sharpe, gross, best-net half-life | -0.01 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.01 | **0.00** | 0.11 | -0.06 | 0.12 |
| unsmoothed (h0) | -0.25 | 0.01 | -0.02 | -0.30 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.14 | -0.02 | 0.07 | -0.03 | -0.08 | 0.31 | 0.10 | 0.07 | 0.17 | -0.12 | -0.13 | -0.06 | -0.06 | 0.08 | 0.14 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.50 | -0.25 | -5.27% | 4.14% | 32.8% |
| 2 | -1.13 | -0.20 | -3.40% | 2.54% | 20.2% |
| 5 | -0.92 | -0.11 | -2.32% | 1.78% | 14.1% |
| 10 | -0.74 | -0.04 | -1.57% | 1.25% | 9.9% |
| 20 | -0.59 | 0.00 | -1.08% | 0.84% | 6.7% |
| 40 | -0.50 | 0.01 | -0.83% | 0.59% | 4.7% |
| 60 | -0.48 | -0.01 | -0.77% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.00 | 0.02 | 0.01 | 0.01 | 0.00 | 0.04 | 0.08 | 0.05 | 0.05 | 0.03 | 0.00 | 0.01 | 0.02 | 0.01 | 0.05 | 0.02 | 0.04 | 0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.26 | -0.36 | -0.60 | -2.28 | 0.52 | -0.04 |
| 2013 | 0.01 | 0.63 | 0.02 | -0.13 | -1.73 | 0.31 | -0.27 |
| 2014 | -0.12 | 0.25 | -0.32 | 0.26 | -1.11 | -0.04 | -0.56 |
| 2015 | 0.13 | 1.12 | 0.64 | 0.41 | -0.89 | 0.98 | 0.54 |
| 2016 | -0.01 | -0.15 | -0.74 | 0.95 | -0.47 | -0.22 | -0.77 |
| 2017 | 0.11 | -0.42 | -0.99 | -1.08 | -2.16 | -0.30 | -0.84 |
| 2018 | 0.04 | -0.41 | -0.96 | -1.89 | -3.24 | -0.43 | -0.94 |
| 2019 | -0.14 | -0.15 | -0.64 | -0.21 | -1.67 | -0.21 | -0.67 |
| 2020 | -0.20 | -0.27 | -0.65 | -0.54 | -1.43 | -0.12 | -0.49 |
| 2021 | 0.13 | -0.58 | -1.04 | 0.41 | -0.67 | -0.47 | -0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.01

- Top 1% of name-days: -191% of the gross P&L (20% of the absolute contributions); top 10 names: 2187%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.03% against 0.01%).
- Against the market: long side -0.29% a year (Sharpe -0.26), short side 0.31% (Sharpe 0.24; positive = its names lagged the market); long share -1926%. Raw: long 7.57%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2344% | 0.34% | 0.32 | 0.34 |
| mid | 95% | 0.01% | 0.01 | 0.35 |
| high | -2340% | -0.34% | -0.43 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.208% | -1427.9% | 251 |
| BCEI@2011-12-15 |  | 0.098% | 676.1% | 1480 |
| TRNE@2019-05-03 | DM | 0.079% | 542.6% | 224 |
| ANAC@2010-11-24 |  | 0.078% | 535.6% | 568 |
| CDIS@2004-01-02 | HLX | 0.075% | 513.4% | 1968 |
| PTC@2004-01-02 | PAR | 0.073% | 498.6% | 442 |
| TSRA@2004-01-02 | XPER | 0.064% | 441.8% | 2517 |
| KRA@2009-12-17 | KRA | 0.059% | 406.2% | 2517 |
| URGN@2017-05-04 | URGN | 0.059% | 401.8% | 293 |
| IDIX@2004-07-22 | IDIX | -0.058% | -401.0% | 208 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-07 | MARA@2014-07-28 | MARA | -0.01718 | 31.8% | -0.5471% | -376.2% |  |
| 2021-01-06 | MARA@2014-07-28 | MARA | -0.01781 | 24.8% | -0.4416% | -303.7% |  |
| 2021-01-05 | MARA@2014-07-28 | MARA | -0.01814 | 23.4% | -0.4250% | -292.2% |  |
| 2012-01-09 | IDIX@2004-07-22 | IDIX | -0.00898 | 37.0% | -0.3323% | -228.5% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.00763 | 42.4% | -0.3237% | -222.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00106 | 295.4% | 0.3139% | 215.9% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | 0.01563 | -20.0% | -0.3126% | -214.9% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | -0.00511 | 60.6% | -0.3101% | -213.3% |  |
| 2021-01-08 | MARA@2014-07-28 | MARA | -0.01673 | 18.0% | -0.3016% | -207.4% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | 0.00534 | -53.5% | -0.2856% | -196.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: 57% of the gross P&L (15% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.50% against -0.88%).
- Against the market: long side -1.75% a year (Sharpe -0.70), short side 0.84% (Sharpe 0.31; positive = its names lagged the market); long share 193%. Raw: long 6.15%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -19% | 0.17% | 0.07 | 0.34 |
| mid | 112% | -0.99% | -0.44 | 0.35 |
| high | 7% | -0.06% | -0.04 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.253% | 28.6% | 221 |
| PENN@2004-01-02 | PENN | 0.175% | -19.8% | 397 |
| RPTP@2009-10-27 | RPTP | 0.159% | -18.1% | 105 |
| BXC@2004-12-14 | BXC | 0.158% | -17.9% | 47 |
| BCEI@2011-12-15 | BCEI | 0.152% | -17.3% | 345 |
| CLN@2004-01-02 | CLSN | -0.152% | 17.2% | 3 |
| TSRA@2004-01-02 | XPER | 0.150% | -17.0% | 398 |
| CLVS@2011-11-16 | CLVS | -0.148% | 16.8% | 225 |
| NABI@2004-01-02 | VXRT | -0.125% | 14.2% | 99 |
| CDIS@2004-01-02 | HLX | 0.123% | -14.0% | 518 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.01592 | 172.2% | -2.7422% | 31.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.01735 | -81.2% | -1.4079% | 16.0% | yes |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.01918 | -57.8% | -1.1082% | 12.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01161 | 87.7% | -1.0186% | 11.6% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.01109 | -69.4% | 0.7690% | -8.7% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.01208 | -63.6% | -0.7689% | 8.7% |  |
| 2015-09-14 | RPTP@2009-10-27 | RPTP | -0.01944 | -37.5% | 0.7289% | -8.3% |  |
| 2019-11-06 | BXC@2004-12-14 | BXC | -0.01689 | -42.4% | 0.7152% | -8.1% |  |
| 2018-08-01 | HBI@2006-09-06 | HBI | 0.03175 | -19.3% | -0.6133% | 7.0% |  |
| 2015-08-07 | TNGO@2011-07-27 | TNGO | -0.01896 | -31.5% | 0.5973% | -6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.01 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **16,326**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
