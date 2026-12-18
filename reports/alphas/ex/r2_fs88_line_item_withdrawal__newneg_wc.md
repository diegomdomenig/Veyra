# r2_fs88_line_item_withdrawal__newneg_wc

As __newneg, working-capital lines only (receivables, inventory stages, allowance, warranty).

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.00 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.08 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 35% / -26% |
| rank IC (1 session ahead), mean | -0.0050 |
| IC information ratio, annualised | -0.74 |
| IC t-stat (Newey-West, 10 lags) | -2.24 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0099 / -2.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.73 |
| Sharpe, net, traded one session later | 0.75 |
| Sharpe, net of the cost model ($100M) | 0.45 |
| annual return, net of 5 bps | 2.08% |
| daily turnover | 2.2% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.59% / 3.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.86 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.74 | 0.78 |
| residual Sharpe after momentum and reversal | 1.00 | 1.08 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 1.04 |
| rank IC x 100 | -0.50 | -0.18 |
| IC t-stat | -2.24 | -0.92 |
| P&L t-stat, gross, unsmoothed | 2.18 | 2.37 |
| Sharpe, gross, best-net half-life | 0.90 | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.73 | 0.73 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.90 | **1.00** | -0.00 | -0.09 | 0.02 |
| unsmoothed (h0) | 0.74 | 0.82 | -0.05 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.01 | -0.10 | 0.08 | -0.06 | -0.10 | 0.01 | 0.13 | -0.01 | 0.06 | 0.01 | 0.03 | 0.13 | 0.04 | -0.17 | 0.08 | 0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.54 | 0.74 | 1.90% | 0.52% | 4.2% |
| 2 | 0.48 | 0.65 | 1.69% | 0.42% | 3.3% |
| 5 | 0.50 | 0.66 | 1.74% | 0.37% | 2.9% |
| 10 | 0.52 | 0.67 | 1.76% | 0.34% | 2.7% |
| 20 | 0.55 | 0.71 | 1.79% | 0.31% | 2.5% |
| 40 | 0.65 | 0.81 | 1.95% | 0.29% | 2.3% |
| 60 | 0.73 | 0.90 | 2.08% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.50 | -0.52 | -0.49 | -0.49 | -0.50 | -0.47 | -0.50 | -0.48 | -0.50 | -0.57 | -0.56 | -0.60 | -0.58 | -0.57 | -0.52 | -0.54 | -0.51 | -0.55 | -0.59 | -0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -0.51 | 0.67 | 0.40 | 0.10 | -0.27 | 0.67 | 0.40 |
| 2015 | -0.81 | 1.26 | 1.01 | 2.04 | 1.73 | 1.26 | 1.01 |
| 2016 | -0.10 | 0.11 | -0.11 | -0.63 | -0.84 | 0.11 | -0.11 |
| 2017 | 0.54 | 1.89 | 1.63 | 1.31 | 1.01 | 1.89 | 1.63 |
| 2018 | -0.00 | 2.43 | 2.21 | 2.53 | 2.29 | 2.43 | 2.21 |
| 2019 | -0.72 | -0.44 | -0.61 | -0.16 | -0.39 | -0.44 | -0.61 |
| 2020 | -0.38 | 1.43 | 1.28 | 0.63 | 0.46 | 1.43 | 1.28 |
| 2021 | -2.04 | 1.23 | 1.09 | 1.58 | 1.34 | 1.23 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.90

- Top 1% of name-days: 5% of the gross P&L (35% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 2.78% against 2.56%).
- Against the market: long side -0.59% a year (Sharpe -0.30), short side 3.17% (Sharpe 0.87; positive = its names lagged the market); long share -23%. Raw: long 4.80%, short -2.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 2.13% | 1.12 | 0.27 |
| mid | 10% | 0.27% | 0.12 | 0.28 |
| high | 6% | 0.16% | 0.12 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BWS@2004-01-02 | CAL | -0.197% | -7.7% | 1982 |
| AGS@2018-01-26 | AGS | 0.176% | 6.9% | 253 |
| ESPR@2013-06-26 | ESPR | 0.175% | 6.8% | 1762 |
| TSRO@2012-06-28 |  | -0.172% | -6.7% | 1247 |
| PTCT@2013-06-20 | PTCT | -0.167% | -6.5% | 1826 |
| FOLD@2007-05-31 | FOLD | -0.166% | -6.5% | 1783 |
| MCRI@2004-01-02 | MCRI | -0.164% | -6.4% | 442 |
| TPGE@2017-06-29 | MGY | 0.151% | 5.9% | 316 |
| BOOT@2014-10-30 | BOOT | -0.148% | -5.8% | 1471 |
| ACAD@2004-05-27 | ACAD | -0.145% | -5.7% | 1982 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00857 | 171.6% | -1.4700% | -5.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.01529 | 84.4% | -1.2896% | -5.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.01273 | 92.5% | -1.1769% | -4.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.01009 | 108.0% | -1.0903% | -4.3% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.01369 | 69.6% | -0.9531% | -3.7% |  |
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.02643 | 25.9% | -0.6836% | -2.7% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.00927 | 72.9% | -0.6758% | -2.6% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | -0.01055 | 63.2% | -0.6670% | -2.6% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00985 | 66.2% | -0.6519% | -2.6% |  |
| 2021-03-09 | CLSK@2020-01-24 | CLSK | -0.02526 | 25.8% | -0.6515% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: -8% of the gross P&L (42% of the absolute contributions); top 10 names: -44%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 3.19% against 2.62%).
- Against the market: long side -0.32% a year (Sharpe -0.15), short side 2.96% (Sharpe 0.70; positive = its names lagged the market); long share -12%. Raw: long 4.89%, short -2.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | 2.77% | 1.21 | 0.26 |
| mid | -16% | -0.43% | -0.15 | 0.28 |
| high | 11% | 0.28% | 0.17 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.405% | -15.4% | 1820 |
| ATKR@2016-06-10 | ATKR | -0.316% | -12.0% | 1149 |
| BWS@2004-01-02 | CAL | -0.262% | -10.0% | 1976 |
| AIMT@2015-08-06 |  | -0.240% | -9.2% | 945 |
| TPGE@2017-06-29 | MGY | 0.234% | 8.9% | 316 |
| AGS@2018-01-26 | AGS | 0.229% | 8.7% | 253 |
| FOLD@2007-05-31 | FOLD | -0.202% | -7.7% | 1777 |
| HP@2004-01-02 | HP | -0.188% | -7.2% | 1976 |
| ESPR@2013-06-26 | ESPR | 0.187% | 7.1% | 1756 |
| ANAC@2010-11-24 |  | -0.180% | -6.9% | 568 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.01591 | 171.6% | -2.7305% | -10.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.01825 | 98.0% | -1.7880% | -6.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.02139 | 83.0% | -1.7741% | -6.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.01996 | 88.3% | -1.7628% | -6.7% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.02047 | 69.6% | -1.4259% | -5.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.01568 | 84.4% | -1.3226% | -5.0% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.01777 | 72.9% | -1.2948% | -4.9% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.01525 | -72.0% | 1.0981% | 4.2% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.02120 | -49.4% | 1.0482% | 4.0% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.01569 | 66.2% | -1.0385% | -4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.37 | -0.33 | -0.60 |

## Trials

Trials in this window, every evaluation counted: **49,940**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
