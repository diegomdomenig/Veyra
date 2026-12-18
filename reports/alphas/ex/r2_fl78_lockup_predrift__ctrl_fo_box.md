# r2_fl78_lockup_predrift__ctrl_fo_box

FL78 control (undated): -1 on sessions 21-83 after an equity offering's known session (the stretch where 30-120 day follow-on lock-ups end), same events as __fo90; others 0, sessions with no live name NaN.

Family FL, catalogue idea FL78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.20** |
| Sharpe, gross, unsmoothed | -0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.07 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.12 / -0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 420% / 25% / 140% |
| rank IC (1 session ahead), mean | -0.0059 |
| IC information ratio, annualised | -1.04 |
| IC t-stat (Newey-West, 10 lags) | -3.58 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0083 / -2.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -1.28% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.27% / -0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.20 | -0.15 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.27 | -0.18 |
| residual Sharpe after momentum and reversal | 0.07 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | -0.12 | -0.04 |
| rank IC x 100 | -0.59 | -0.23 |
| IC t-stat | -3.58 | -1.61 |
| P&L t-stat, gross, unsmoothed | -0.91 | -0.58 |
| Sharpe, gross, best-net half-life | -0.20 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.20 | **0.07** | -0.36 | -0.08 | 0.27 |
| unsmoothed (h0) | -0.27 | -0.06 | -0.36 | -0.05 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.07 | -0.35 | 0.08 | -0.01 | -0.24 | -0.52 | 0.11 | -0.32 | 0.04 | 0.24 | 0.28 | 0.40 | 0.28 | -0.23 | 0.44 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | -0.27 | -1.99% | 0.81% | 6.4% |
| 2 | -0.62 | -0.36 | -2.09% | 0.61% | 4.9% |
| 5 | -0.63 | -0.40 | -2.13% | 0.54% | 4.3% |
| 10 | -0.61 | -0.39 | -2.06% | 0.49% | 3.9% |
| 20 | -0.54 | -0.33 | -1.79% | 0.44% | 3.5% |
| 40 | -0.45 | -0.25 | -1.45% | 0.40% | 3.2% |
| 60 | -0.40 | -0.20 | -1.28% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.59 | -0.58 | -0.58 | -0.59 | -0.59 | -0.59 | -0.56 | -0.58 | -0.60 | -0.62 | -0.61 | -0.62 | -0.63 | -0.60 | -0.60 | -0.59 | -0.58 | -0.58 | -0.56 | -0.59 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.03 | 0.21 | -0.06 | 0.55 | 0.17 | 0.21 | -0.06 |
| 2013 | -0.83 | 0.12 | -0.14 | -0.90 | -1.32 | 0.12 | -0.14 |
| 2014 | -1.07 | -0.84 | -1.10 | -0.63 | -1.00 | -0.84 | -1.10 |
| 2015 | -0.64 | -0.74 | -0.91 | -0.33 | -0.60 | -0.74 | -0.91 |
| 2016 | -0.18 | 1.74 | 1.50 | 0.96 | 0.61 | 1.74 | 1.50 |
| 2017 | -0.78 | 0.10 | -0.14 | 0.29 | -0.05 | 0.10 | -0.14 |
| 2018 | 0.24 | 0.20 | -0.01 | 0.37 | 0.06 | 0.20 | -0.01 |
| 2019 | 0.19 | -1.01 | -1.22 | -0.98 | -1.31 | -1.01 | -1.22 |
| 2020 | -0.28 | -1.34 | -1.49 | -1.16 | -1.39 | -1.34 | -1.49 |
| 2021 | -1.48 | 0.35 | 0.19 | -0.41 | -0.69 | 0.35 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.20

- Top 1% of name-days: 420% of the gross P&L (25% of the absolute contributions); top 10 names: 140%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.37% against -0.64%).
- Against the market: long side -0.27% a year (Sharpe -0.16), short side -0.37% (Sharpe -0.09; positive = its names lagged the market); long share 42%. Raw: long 7.60%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -109% | 0.70% | 0.45 | 0.30 |
| mid | 80% | -0.52% | -0.25 | 0.37 |
| high | 129% | -0.83% | -0.59 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.194% | 30.2% | 985 |
| TSLA@2010-06-29 | TSLA | -0.166% | 25.7% | 2517 |
| BLUE@2013-06-19 | BLUE | -0.124% | 19.3% | 1868 |
| ITMN@2004-01-02 |  | -0.099% | 15.3% | 691 |
| AVN@2004-01-02 |  | -0.084% | 13.1% | 189 |
| FANG@2012-10-12 | FANG | -0.084% | 13.0% | 2078 |
| GEVA@2011-11-04 |  | -0.080% | 12.4% | 669 |
| ADPT@2014-06-25 | ADPT | 0.080% | -12.4% | 442 |
| AEGR@2010-10-22 | AEGR | -0.078% | 12.1% | 817 |
| TWST@2018-10-31 | TWST | -0.076% | 11.8% | 464 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00714 | 95.9% | -0.6850% | 10.6% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00805 | 72.4% | -0.5826% | 9.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00323 | 170.8% | -0.5523% | 8.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00623 | 87.3% | -0.5436% | 8.4% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00611 | 85.3% | -0.5209% | 8.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00445 | 114.4% | -0.5092% | 7.9% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00581 | 83.9% | -0.4878% | 7.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00332 | 145.0% | -0.4816% | 7.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00411 | 112.2% | -0.4611% | 7.2% |  |
| 2012-01-09 | IDIX@2004-07-22 | IDIX | -0.01242 | 37.0% | -0.4599% | 7.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.27

- Top 1% of name-days: 398% of the gross P&L (33% of the absolute contributions); top 10 names: 123%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -0.71% against -0.93%).
- Against the market: long side -0.56% a year (Sharpe -0.26), short side -0.37% (Sharpe -0.09; positive = its names lagged the market); long share 60%. Raw: long 7.31%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -62% | 0.58% | 0.32 | 0.27 |
| mid | 46% | -0.42% | -0.19 | 0.37 |
| high | 117% | -1.09% | -0.65 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.211% | 22.7% | 2517 |
| GME@2004-01-02 | GME | -0.187% | 20.1% | 2285 |
| NVAX@2004-01-02 | NVAX | -0.171% | 18.4% | 985 |
| ITMN@2004-01-02 |  | -0.164% | 17.6% | 691 |
| PXD@2004-01-02 | PXD | -0.110% | 11.8% | 2517 |
| BHVN@2017-05-04 | BHVN | -0.109% | 11.7% | 925 |
| CRZO@2004-01-02 |  | 0.105% | -11.3% | 2013 |
| OAS@2010-06-17 | OAS | -0.104% | 11.2% | 1907 |
| PRTA@2012-12-21 | PRTA | -0.098% | 10.5% | 1911 |
| PTCT@2013-06-20 | PTCT | -0.097% | 10.4% | 1826 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00613 | 170.8% | -1.0471% | 11.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00771 | 101.1% | -0.7792% | 8.4% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00757 | 86.9% | -0.6579% | 7.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00464 | 134.8% | -0.6254% | 6.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00626 | 95.9% | -0.6004% | 6.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00545 | 99.8% | -0.5441% | 5.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00470 | 112.2% | -0.5272% | 5.7% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00639 | 81.6% | -0.5211% | 5.6% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | -0.00896 | -54.9% | 0.4913% | -5.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00557 | 87.3% | -0.4860% | 5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.49 | -0.57 | -0.76 |

## Trials

Trials in this window, every evaluation counted: **69,148**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
