# r2_fq66_value_remeasured_composite__drop_gpev

As the main score without (gross profit - stock pay) / EV.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.41 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.14 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 12% / -90% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.30 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / -0.24% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.10 | 0.12 |
| residual Sharpe after momentum and reversal | 0.41 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.19 |
| rank IC x 100 | 0.10 | 0.36 |
| IC t-stat | 0.48 | 1.56 |
| P&L t-stat, gross, unsmoothed | 0.30 | 0.36 |
| Sharpe, gross, best-net half-life | 0.10 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.03 |
| best-net half-life | 0 | 0 |
| style R² | 0.80 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.10 | **0.41** | -0.59 | 0.06 | 0.44 |
| unsmoothed (h0) | 0.10 | 0.41 | -0.59 | 0.06 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.12 | -0.41 | -0.02 | 0.07 | -0.15 | -0.62 | -0.05 | -0.50 | 0.04 | 0.47 | 0.49 | 0.61 | 0.41 | -0.42 | 0.80 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.10 | -0.44% | 0.60% | 4.7% |
| 2 | -0.12 | 0.03 | -0.50% | 0.37% | 3.0% |
| 5 | -0.16 | -0.02 | -0.65% | 0.32% | 2.6% |
| 10 | -0.19 | -0.05 | -0.77% | 0.30% | 2.4% |
| 20 | -0.22 | -0.08 | -0.87% | 0.29% | 2.3% |
| 40 | -0.24 | -0.11 | -0.97% | 0.28% | 2.2% |
| 60 | -0.25 | -0.11 | -0.98% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.07 | 0.05 | 0.03 | 0.03 | 0.02 | 0.02 | 0.00 | -0.00 | -0.01 | -0.01 | -0.01 | -0.02 | -0.03 | -0.03 | -0.04 | -0.05 | -0.05 | -0.06 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 0.56 | 0.12 | 0.56 | 0.12 | 0.56 | 0.12 |
| 2013 | 0.72 | 0.83 | 0.40 | 0.83 | 0.40 | 0.83 | 0.40 |
| 2014 | 0.56 | -0.11 | -0.45 | -0.11 | -0.45 | -0.11 | -0.45 |
| 2015 | -0.37 | -0.43 | -0.64 | -0.43 | -0.64 | -0.43 | -0.64 |
| 2016 | 1.39 | 2.35 | 2.13 | 2.35 | 2.13 | 2.35 | 2.13 |
| 2017 | -0.28 | -1.15 | -1.41 | -1.15 | -1.41 | -1.15 | -1.41 |
| 2018 | -0.46 | -0.73 | -0.99 | -0.73 | -0.99 | -0.73 | -0.99 |
| 2019 | -0.65 | -0.25 | -0.46 | -0.25 | -0.46 | -0.25 | -0.46 |
| 2020 | -1.53 | -1.02 | -1.15 | -1.02 | -1.15 | -1.02 | -1.15 |
| 2021 | 1.18 | 1.73 | 1.57 | 1.73 | 1.57 | 1.73 | 1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.10

- Top 1% of name-days: 12% of the gross P&L (12% of the absolute contributions); top 10 names: -90%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.57% against 0.41%).
- Against the market: long side 0.65% a year (Sharpe 0.33), short side -0.24% (Sharpe -0.10; positive = its names lagged the market); long share 159%. Raw: long 8.54%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 248% | 1.01% | 0.70 | 0.31 |
| mid | -132% | -0.54% | -0.30 | 0.33 |
| high | -16% | -0.07% | -0.04 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.061% | -15.0% | 2478 |
| DXCM@2005-04-14 | DXCM | -0.055% | -13.4% | 2479 |
| MPWR@2004-11-19 | MPWR | -0.046% | -11.2% | 2468 |
| DDS@2004-01-02 | DDS | 0.044% | 10.8% | 2517 |
| WST@2004-01-02 | WST | -0.044% | -10.7% | 2517 |
| AMZN@2004-01-02 | AMZN | -0.043% | -10.5% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.042% | -10.3% | 1471 |
| POOL@2004-01-02 | POOL | -0.042% | -10.2% | 2517 |
| AMD@2004-01-02 | AMD | -0.041% | -10.0% | 1532 |
| W@2014-10-02 | W | -0.040% | -9.9% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00109 | 281.1% | -0.3065% | -7.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00111 | 230.9% | -0.2557% | -6.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00108 | 168.1% | -0.1820% | -4.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00195 | 87.7% | 0.1707% | 4.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00099 | 151.2% | -0.1493% | -3.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00130 | 114.4% | -0.1481% | -3.6% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00167 | 75.0% | 0.1254% | 3.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00145 | 83.0% | 0.1203% | 3.0% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00160 | 71.9% | 0.1153% | 2.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00088 | 130.0% | -0.1150% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | -0.07 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **77,002**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
