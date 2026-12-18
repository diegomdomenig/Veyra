# r2_ps45_rule201_trigger_daily__1530_exp_plac

Placebo for __1530_exp: -1 on names whose day t-1 low was 8.5-10% below the close of t-2 (just short of the Rule 201 trigger) and not triggered by 15:30 of t.

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.22** |
| Sharpe, gross, unsmoothed | -0.73 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.29 / -0.68 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.31 / -0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -146% / 24% / 44% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.06 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0060 / 0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 6.0% |
| cost-model cost a year | 4.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.51% / 1.27% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 61% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.06 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.73 | -0.68 |
| residual Sharpe after momentum and reversal | 0.29 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.16 |
| rank IC x 100 | -0.02 | 0.16 |
| IC t-stat | -0.06 | 0.70 |
| P&L t-stat, gross, unsmoothed | -2.30 | -2.13 |
| Sharpe, gross, best-net half-life | 0.22 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.22 | **0.29** | 0.01 | -0.09 | 0.01 |
| unsmoothed (h0) | -0.73 | -0.68 | 0.06 | -0.20 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.22 | -0.38 | 0.11 | 0.04 | -0.30 | -0.04 | 0.09 | 0.03 | 0.18 | -0.02 | -0.01 | 0.21 | 0.11 | -0.05 | 0.24 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.21 | -0.73 | -19.59% | 12.95% | 102.8% |
| 2 | -1.04 | -0.22 | -5.54% | 4.12% | 32.7% |
| 5 | -0.65 | -0.06 | -2.47% | 1.99% | 15.8% |
| 10 | -0.47 | -0.03 | -1.64% | 1.29% | 10.3% |
| 20 | -0.29 | 0.07 | -0.98% | 0.95% | 7.6% |
| 40 | -0.16 | 0.14 | -0.55% | 0.79% | 6.3% |
| 60 | -0.07 | 0.22 | -0.26% | 0.76% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.24 | -0.46 | -0.87 | -0.78 | -0.67 | -0.58 | -0.83 | -0.47 | -0.18 | -0.64 | -0.44 | -0.10 | -0.88 | -0.65 | -0.64 | -0.59 | -0.47 | -0.34 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.42 | 1.09 | 0.77 | -0.91 | -2.11 | 1.09 | 0.77 |
| 2013 | 0.36 | 1.19 | 0.84 | -0.88 | -2.66 | 1.19 | 0.84 |
| 2014 | 0.92 | 0.33 | 0.08 | 0.94 | -0.95 | 0.33 | 0.08 |
| 2015 | -1.49 | 0.04 | -0.26 | -0.98 | -2.34 | 0.04 | -0.26 |
| 2016 | 0.58 | -0.65 | -0.96 | -0.11 | -2.10 | -0.65 | -0.96 |
| 2017 | -1.41 | -0.63 | -0.89 | -0.85 | -2.68 | -0.63 | -0.89 |
| 2018 | -0.03 | 0.01 | -0.31 | -2.72 | -4.42 | 0.01 | -0.31 |
| 2019 | 1.78 | -0.12 | -0.47 | -0.76 | -1.67 | -0.12 | -0.47 |
| 2020 | 0.91 | -0.98 | -1.46 | -0.39 | -2.48 | -0.98 | -1.46 |
| 2021 | -1.26 | 1.28 | 1.08 | -0.41 | -2.01 | 1.28 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.22

- Top 1% of name-days: -146% of the gross P&L (24% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.03% against 0.75%).
- Against the market: long side -0.51% a year (Sharpe -0.25), short side 1.27% (Sharpe 0.29; positive = its names lagged the market); long share -67%. Raw: long 7.35%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 0.66% | 0.37 | 0.35 |
| mid | 6% | 0.05% | 0.02 | 0.36 |
| high | 5% | 0.04% | 0.02 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOXC@2016-11-15 | MOXC | 0.520% | 69.6% | 85 |
| ZAGG@2009-11-10 | ZAGG | -0.206% | -27.6% | 1087 |
| BCEI@2011-12-15 |  | 0.145% | 19.4% | 1589 |
| CNAC@2017-08-10 | DMTK | 0.133% | 17.8% | 213 |
| FTSV@2018-06-28 |  | -0.130% | -17.4% | 62 |
| TNDM@2013-11-14 | TNDM | -0.126% | -16.8% | 903 |
| GERN@2004-01-02 | GERN | 0.125% | 16.7% | 78 |
| PBYI@2012-10-19 | PBYI | -0.123% | -16.5% | 1946 |
| BLNK@2018-02-14 | BLNK | -0.118% | -15.8% | 335 |
| LIVE@2008-02-01 | LIVE | 0.113% | 15.1% | 18 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-04 | MOXC@2016-11-15 | MOXC | -0.07417 | -35.6% | 2.6433% | 35.4% |  |
| 2017-11-02 | ZAGG@2009-11-10 | ZAGG | -0.10697 | 20.1% | -2.1463% | -28.8% |  |
| 2021-08-03 | MOXC@2016-11-15 | MOXC | -0.07406 | -24.7% | 1.8312% | 24.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00389 | 295.4% | -1.1501% | -15.4% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.01680 | -62.9% | 1.0569% | 14.2% |  |
| 2012-03-05 | BVSN@2004-01-02 | BVSN | -0.07163 | 12.9% | -0.9227% | -12.4% |  |
| 2021-11-03 | UUUU@2013-12-04 | UUUU | -0.06258 | 14.3% | -0.8929% | -12.0% |  |
| 2014-02-05 | XONE@2013-02-07 | XONE | -0.07428 | -11.2% | 0.8338% | 11.2% |  |
| 2015-04-29 | IG@2004-01-02 | IG | -0.02104 | -34.6% | 0.7276% | 9.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00482 | 145.0% | -0.6981% | -9.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.73

- Top 1% of name-days: 136% of the gross P&L (55% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe -0.74 (return a year -5.38% against -6.48%).
- Against the market: long side 1.21% a year (Sharpe 0.35), short side -7.70% (Sharpe -0.77; positive = its names lagged the market); long share -19%. Raw: long 5.93%, short -12.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | -3.30% | -0.53 | 0.22 |
| mid | 48% | -3.13% | -0.64 | 0.22 |
| high | 1% | -0.05% | -0.01 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DERM@2014-10-03 |  | -1.241% | 19.2% | 489 |
| MMR@2004-01-02 | MMR | -0.688% | 10.6% | 180 |
| AMC@2013-12-18 | AMC | -0.616% | 9.5% | 988 |
| SPPI@2004-01-02 | SPPI | 0.606% | -9.4% | 929 |
| SRNE@2013-10-25 | SRNE | -0.409% | 6.3% | 659 |
| OMER@2009-10-08 | OMER | -0.376% | 5.8% | 1221 |
| PAMT@2012-03-22 | HEAR | 0.376% | -5.8% | 665 |
| YELL@2004-01-02 | YRCW | -0.326% | 5.0% | 844 |
| ARIA@2004-01-02 | ARIA | 0.321% | -5.0% | 706 |
| TACX@2004-01-27 | HMNY | -0.300% | 4.6% | 50 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.13170 | 84.4% | -11.1098% | 17.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.07820 | 87.0% | -6.8034% | 10.5% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.09053 | -60.0% | 5.4319% | -8.4% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.07206 | 72.0% | -5.1904% | 8.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.05146 | 95.2% | -4.9000% | 7.6% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.11466 | 28.1% | -3.2187% | 5.0% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | -0.05879 | -54.7% | 3.2165% | -5.0% |  |
| 2012-02-10 | AMRS@2010-09-28 | AMRS | -0.09488 | -28.2% | 2.6720% | -4.1% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.06003 | -44.4% | 2.6682% | -4.1% |  |
| 2015-07-30 | LPSN@2004-01-02 | LPSN | -0.12145 | 20.3% | -2.4597% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.20 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **47,812**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
