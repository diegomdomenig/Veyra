# r2_fs88_line_item_withdrawal__newneg_h252_xsw

As __newneg_h252, switch-ins dropped.

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.88 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.02 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -56% / 19% / -12% |
| rank IC (1 session ahead), mean | -0.0028 |
| IC information ratio, annualised | -0.54 |
| IC t-stat (Newey-West, 10 lags) | -1.64 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.52 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.74% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / 1.24% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.87 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.86 | 0.85 |
| residual Sharpe after momentum and reversal | 0.88 | 0.99 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 1.04 |
| rank IC x 100 | -0.28 | -0.08 |
| IC t-stat | -1.64 | -0.50 |
| P&L t-stat, gross, unsmoothed | 2.52 | 2.50 |
| Sharpe, gross, best-net half-life | 0.86 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.57 |
| best-net half-life | 10 | 10 |
| style R² | 0.04 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.86 | **0.88** | 0.02 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.86 | 0.88 | 0.02 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | -0.07 | -0.02 | 0.01 | -0.11 | 0.07 | 0.02 | 0.05 | 0.05 | -0.03 | -0.04 | 0.04 | -0.04 | -0.10 | 0.04 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.50 | 0.86 | 0.69% | 0.29% | 2.3% |
| 2 | 0.52 | 0.85 | 0.71% | 0.26% | 2.1% |
| 5 | 0.54 | 0.86 | 0.74% | 0.25% | 2.0% |
| 10 | 0.54 | 0.86 | 0.74% | 0.25% | 2.0% |
| 20 | 0.53 | 0.85 | 0.73% | 0.24% | 1.9% |
| 40 | 0.51 | 0.82 | 0.70% | 0.23% | 1.9% |
| 60 | 0.49 | 0.81 | 0.68% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.28 | -0.29 | -0.29 | -0.29 | -0.29 | -0.30 | -0.29 | -0.27 | -0.29 | -0.31 | -0.29 | -0.28 | -0.26 | -0.27 | -0.25 | -0.25 | -0.23 | -0.22 | -0.23 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -0.19 | 1.28 | 0.85 | 1.33 | 0.81 | 1.34 | 0.92 |
| 2015 | -0.29 | 2.05 | 1.65 | 2.00 | 1.57 | 2.08 | 1.68 |
| 2016 | -0.77 | 0.04 | -0.34 | 0.10 | -0.31 | -0.04 | -0.41 |
| 2017 | 0.03 | 0.26 | -0.09 | 0.12 | -0.27 | 0.22 | -0.12 |
| 2018 | 0.02 | 1.87 | 1.51 | 1.78 | 1.40 | 1.95 | 1.59 |
| 2019 | -0.09 | -0.63 | -1.02 | -0.67 | -1.09 | -0.55 | -0.92 |
| 2020 | 0.05 | 1.08 | 0.76 | 1.07 | 0.73 | 1.08 | 0.76 |
| 2021 | -0.98 | 1.82 | 1.46 | 1.99 | 1.59 | 1.67 | 1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.86

- Top 1% of name-days: -56% of the gross P&L (19% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 1.30% against 1.19%).
- Against the market: long side -0.05% a year (Sharpe -0.05), short side 1.24% (Sharpe 0.83; positive = its names lagged the market); long share -4%. Raw: long 5.54%, short -4.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 0.78% | 0.79 | 0.25 |
| mid | 9% | 0.10% | 0.10 | 0.28 |
| high | 26% | 0.31% | 0.44 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRX@2004-01-02 |  | -0.093% | -7.8% | 122 |
| KERX@2004-01-02 | KERX | 0.064% | 5.4% | 755 |
| STRP@2013-08-01 |  | -0.063% | -5.2% | 565 |
| PTCT@2013-06-20 | PTCT | -0.058% | -4.9% | 1826 |
| ESPR@2013-06-26 | ESPR | 0.051% | 4.2% | 1762 |
| TSRO@2012-06-28 |  | -0.050% | -4.2% | 1255 |
| AEGR@2010-10-22 | AEGR | 0.049% | 4.1% | 541 |
| ITCI@2014-01-31 | ITCI | -0.048% | -4.0% | 1595 |
| GTLS@2006-07-26 | GTLS | -0.048% | -4.0% | 1990 |
| AGS@2018-01-26 | AGS | 0.047% | 3.9% | 253 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-18 | FRX@2004-01-02 | FRX | -0.02487 | 27.5% | -0.6845% | -5.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00288 | 171.6% | -0.4948% | -4.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00241 | 151.2% | -0.3650% | -3.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00299 | 120.1% | -0.3592% | -3.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00212 | 168.1% | -0.3565% | -3.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00316 | 108.0% | -0.3414% | -2.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00282 | 114.4% | -0.3220% | -2.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00323 | 92.5% | -0.2988% | -2.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00354 | 84.4% | -0.2986% | -2.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00276 | 98.0% | -0.2700% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: -55% of the gross P&L (19% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 1.31% against 1.18%).
- Against the market: long side -0.05% a year (Sharpe -0.05), short side 1.24% (Sharpe 0.83; positive = its names lagged the market); long share -4%. Raw: long 5.54%, short -4.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 0.82% | 0.84 | 0.25 |
| mid | 3% | 0.03% | 0.03 | 0.28 |
| high | 28% | 0.34% | 0.49 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRX@2004-01-02 |  | -0.081% | -6.9% | 122 |
| PTCT@2013-06-20 | PTCT | -0.075% | -6.3% | 1826 |
| KERX@2004-01-02 | KERX | 0.062% | 5.3% | 755 |
| STRP@2013-08-01 |  | -0.058% | -4.9% | 565 |
| GTLS@2006-07-26 | GTLS | -0.050% | -4.2% | 1990 |
| ESPR@2013-06-26 | ESPR | 0.050% | 4.2% | 1762 |
| TSRO@2012-06-28 |  | -0.049% | -4.1% | 1255 |
| AEGR@2010-10-22 | AEGR | 0.048% | 4.1% | 541 |
| ITCI@2014-01-31 | ITCI | -0.048% | -4.0% | 1595 |
| AGS@2018-01-26 | AGS | 0.043% | 3.7% | 253 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-18 | FRX@2004-01-02 | FRX | -0.02139 | 27.5% | -0.5887% | -5.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00284 | 171.6% | -0.4865% | -4.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00300 | 120.1% | -0.3601% | -3.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00212 | 168.1% | -0.3569% | -3.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00235 | 151.2% | -0.3557% | -3.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00316 | 108.0% | -0.3408% | -2.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00276 | 114.4% | -0.3152% | -2.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00364 | 84.4% | -0.3069% | -2.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00203 | 146.0% | -0.2964% | -2.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00312 | 92.5% | -0.2888% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.13 | -0.33 |

## Trials

Trials in this window, every evaluation counted: **50,528**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
