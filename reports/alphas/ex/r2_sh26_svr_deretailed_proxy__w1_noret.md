# r2_sh26_svr_deretailed_proxy__w1_noret

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; w = 1, dsv from the regression on no return terms.

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.44** |
| Sharpe, gross, unsmoothed | 1.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.33 / 1.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.61 / 1.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 11% / -6% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 1.97 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | -11.59 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -2.32 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 11.9% |
| cost-model cost a year | 4.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / -0.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.44 | 1.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.44 | 1.19 |
| residual Sharpe after momentum and reversal | 1.33 | 1.14 |
| Sharpe, gross, returns clipped at ±30% | 1.61 | 1.35 |
| rank IC x 100 | 0.11 | 0.10 |
| IC t-stat | 1.97 | 1.73 |
| P&L t-stat, gross, unsmoothed | 3.88 | 3.34 |
| Sharpe, gross, best-net half-life | 0.62 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 | -0.51 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.44 | **1.33** | 0.01 | 0.04 | 0.02 |
| unsmoothed (h0) | 1.44 | 1.33 | 0.01 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.19 | -0.02 | 0.06 | -0.01 | 0.03 | 0.13 | -0.21 | 0.06 | 0.07 | -0.10 | -0.08 | -0.08 | -0.02 | 0.10 | 0.14 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.59 | 1.44 | -11.78% | 13.00% | 103.2% |
| 2 | -4.68 | 0.89 | -5.14% | 5.87% | 46.6% |
| 5 | -2.73 | 0.67 | -3.09% | 3.60% | 28.5% |
| 10 | -1.77 | 0.61 | -2.08% | 2.55% | 20.2% |
| 20 | -1.18 | 0.57 | -1.47% | 1.94% | 15.4% |
| 40 | -0.75 | 0.59 | -1.04% | 1.61% | 12.8% |
| 60 | -0.53 | 0.62 | -0.80% | 1.50% | 11.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.09 | -0.06 | -0.08 | -0.11 | -0.01 | 0.02 | -0.09 | -0.04 | -0.02 | 0.06 | 0.03 | 0.04 | 0.04 | 0.02 | 0.05 | 0.04 | -0.04 | 0.04 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 3.36 | -11.81 | 3.36 | -11.81 | 0.51 | -1.18 |
| 2013 | 0.13 | 1.79 | -16.01 | 1.79 | -16.01 | 0.98 | -0.53 |
| 2014 | 0.45 | 2.91 | -12.56 | 2.91 | -12.56 | 2.94 | 1.50 |
| 2015 | 0.59 | 3.46 | -11.05 | 3.46 | -11.05 | 0.91 | -0.56 |
| 2016 | 0.13 | 3.10 | -9.94 | 3.10 | -9.94 | -0.43 | -1.71 |
| 2017 | 0.41 | 3.41 | -11.49 | 3.41 | -11.49 | 1.21 | -0.23 |
| 2018 | -0.27 | -0.83 | -14.81 | -0.83 | -14.81 | 1.00 | -0.37 |
| 2019 | -0.36 | -1.16 | -14.05 | -1.16 | -14.05 | 0.06 | -1.14 |
| 2020 | -0.05 | 1.19 | -7.49 | 1.19 | -7.49 | 0.91 | 0.27 |
| 2021 | -0.26 | -1.23 | -12.51 | -1.23 | -12.51 | -0.93 | -1.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.44

- Top 1% of name-days: 37% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.61 (return a year 1.57% against 1.47%).
- Against the market: long side 1.21% a year (Sharpe 1.82), short side 0.26% (Sharpe 0.39; positive = its names lagged the market); long share 82%. Raw: long 9.09%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.15% | 0.21 | 0.33 |
| mid | 46% | 0.67% | 0.99 | 0.33 |
| high | 44% | 0.65% | 1.13 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.041% | -2.8% | 1709 |
| SNTA@2007-02-06 | MDGL | -0.038% | -2.6% | 1219 |
| TLRY@2018-07-19 | TLRY | -0.033% | -2.3% | 554 |
| GB@2004-01-02 | ITGR | 0.032% | 2.2% | 2501 |
| YELL@2004-01-02 | YRCW | -0.029% | -2.0% | 1353 |
| TGI@2004-01-02 | TGI | -0.026% | -1.8% | 2517 |
| HP@2004-01-02 | HP | 0.026% | 1.8% | 2517 |
| MUR@2004-01-02 | MUR | 0.026% | 1.8% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.026% | 1.7% | 1918 |
| GCO@2004-01-02 | GCO | -0.025% | -1.7% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2072% | -1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00061 | 295.4% | 0.1816% | 1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00110 | 145.0% | -0.1596% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00090 | 170.8% | -0.1529% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00098 | 151.2% | -0.1487% | -1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00084 | 168.1% | -0.1405% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00063 | 193.5% | -0.1225% | -0.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00103 | 106.0% | -0.1096% | -0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00071 | 146.0% | -0.1036% | -0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00099 | 99.8% | 0.0987% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.27 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **65,060**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
