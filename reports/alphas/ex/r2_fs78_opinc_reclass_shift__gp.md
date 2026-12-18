# r2_fs78_opinc_reclass_shift__gp

As the main score with gross profit in place of operating income (cost of revenue moved into operating expenses).

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.52** |
| Sharpe, gross, unsmoothed | -0.63 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.52 / -0.58 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.47 / -0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -51% / 46% / -12% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.06 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0025 / -0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -2.35% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.21% / -0.51% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.52 | -0.52 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.63 | -0.59 |
| residual Sharpe after momentum and reversal | -0.52 | -0.50 |
| Sharpe, gross, returns clipped at ±30% | -0.47 | -0.46 |
| rank IC x 100 | -0.01 | -0.07 |
| IC t-stat | -0.06 | -0.41 |
| P&L t-stat, gross, unsmoothed | -2.06 | -1.98 |
| Sharpe, gross, best-net half-life | -0.52 | -0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 | -0.65 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.52 | **-0.52** | -0.06 | 0.03 | 0.01 |
| unsmoothed (h0) | -0.63 | -0.58 | -0.07 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.03 | -0.10 | -0.06 | 0.07 | -0.07 | -0.10 | -0.04 | -0.05 | -0.01 | 0.05 | 0.02 | 0.08 | 0.03 | -0.04 | 0.03 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | -0.63 | -3.06% | 0.48% | 3.8% |
| 2 | -0.77 | -0.59 | -2.85% | 0.41% | 3.3% |
| 5 | -0.75 | -0.58 | -2.76% | 0.39% | 3.1% |
| 10 | -0.77 | -0.60 | -2.82% | 0.38% | 3.0% |
| 20 | -0.77 | -0.60 | -2.72% | 0.36% | 2.8% |
| 40 | -0.77 | -0.60 | -2.66% | 0.34% | 2.7% |
| 60 | -0.70 | -0.52 | -2.35% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.01 | -0.02 | -0.02 | -0.01 | 0.02 | 0.02 | 0.02 | 0.02 | -0.01 | 0.01 | 0.02 | 0.01 | 0.05 | 0.07 | 0.04 | 0.03 | 0.05 | 0.03 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.74 | -0.94 | -1.11 | -1.18 | -1.38 | -0.94 | -1.11 |
| 2013 | 0.37 | -1.31 | -1.51 | -0.98 | -1.22 | -1.31 | -1.51 |
| 2014 | 0.64 | 1.46 | 1.23 | 1.10 | 0.84 | 1.46 | 1.23 |
| 2015 | 0.13 | -0.60 | -0.80 | -1.13 | -1.37 | -0.60 | -0.80 |
| 2016 | 0.22 | -0.76 | -0.94 | -0.04 | -0.23 | -0.76 | -0.94 |
| 2017 | 0.44 | -1.20 | -1.36 | -0.95 | -1.13 | -1.20 | -1.36 |
| 2018 | -1.02 | -0.41 | -0.60 | -0.71 | -0.90 | -0.41 | -0.60 |
| 2019 | -0.07 | 1.86 | 1.66 | 1.26 | 0.97 | 1.86 | 1.66 |
| 2020 | -1.13 | -0.26 | -0.40 | -0.39 | -0.54 | -0.26 | -0.40 |
| 2021 | -0.42 | -2.27 | -2.41 | -2.38 | -2.54 | -2.27 | -2.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.52

- Top 1% of name-days: -51% of the gross P&L (46% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe -0.47 (return a year -1.54% against -1.76%).
- Against the market: long side -1.21% a year (Sharpe -0.43), short side -0.51% (Sharpe -0.20; positive = its names lagged the market); long share 70%. Raw: long 6.64%, short -8.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | 0.29% | 0.11 | 0.38 |
| mid | 40% | -0.71% | -0.32 | 0.32 |
| high | 76% | -1.34% | -0.81 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.429% | -24.4% | 1884 |
| CVETV@2019-02-05 | CVET | 0.275% | -15.6% | 462 |
| AMHC@2004-01-02 | TVTY | -0.263% | 15.0% | 2466 |
| PRXL@2004-01-02 |  | 0.255% | -14.5% | 1469 |
| BW@2015-07-01 | BW | -0.254% | 14.4% | 252 |
| AVLR@2018-06-15 | AVLR | -0.248% | 14.1% | 652 |
| AQUA@2017-11-02 | AQUA | 0.234% | -13.3% | 769 |
| UNFI@2004-01-02 | UNFI | -0.221% | 12.6% | 2517 |
| PTC@2004-01-02 | PAR | 0.191% | -10.9% | 442 |
| DNDN@2004-01-02 | DNDN | -0.189% | 10.8% | 207 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-10 | BW@2015-07-01 | BW | 0.02320 | -72.3% | -1.6777% | 9.6% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.02357 | 65.4% | -1.5413% | 8.8% |  |
| 2020-04-27 | CVETV@2019-02-05 | CVET | 0.02833 | 32.5% | 0.9205% | -5.2% |  |
| 2012-01-31 | PRXL@2004-01-02 | PRXL | 0.04535 | 17.8% | 0.8068% | -4.6% |  |
| 2017-03-01 | BW@2015-07-01 | BW | 0.02128 | -37.4% | -0.7956% | 4.5% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.03023 | -23.2% | 0.7022% | -4.0% |  |
| 2013-06-12 | CTB@2004-01-02 | CTB | 0.01523 | 41.1% | 0.6262% | -3.6% |  |
| 2020-03-24 | COMM@2013-10-25 | COMM | 0.02512 | 24.5% | 0.6153% | -3.5% |  |
| 2020-03-16 | LOW@2004-01-02 | LOW | 0.02455 | -24.8% | -0.6082% | 3.5% |  |
| 2015-08-20 | STGS@2004-01-02 | SSI | -0.02073 | -29.3% | 0.6071% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.63

- Top 1% of name-days: -5% of the gross P&L (50% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe -0.59 (return a year -2.15% against -2.34%).
- Against the market: long side -0.77% a year (Sharpe -0.25), short side -1.54% (Sharpe -0.56; positive = its names lagged the market); long share 33%. Raw: long 6.94%, short -9.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | -0.30% | -0.11 | 0.38 |
| mid | 34% | -0.80% | -0.32 | 0.31 |
| high | 53% | -1.23% | -0.65 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | -0.358% | 15.3% | 2496 |
| TLRY@2018-07-19 | TLRY | -0.306% | 13.1% | 588 |
| BW@2015-07-01 | BW | -0.296% | 12.7% | 252 |
| CHEF@2011-07-28 | CHEF | 0.268% | -11.5% | 775 |
| CVETV@2019-02-05 | CVET | 0.257% | -11.0% | 462 |
| AMHC@2004-01-02 | TVTY | -0.250% | 10.7% | 2445 |
| PTC@2004-01-02 | PAR | 0.247% | -10.6% | 442 |
| QLYS@2012-09-28 | QLYS | 0.219% | -9.4% | 1741 |
| REGI@2012-01-19 | REGI | -0.217% | 9.3% | 2077 |
| CPAA@2016-09-15 | SMPL | 0.212% | -9.1% | 775 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-10 | BW@2015-07-01 | BW | 0.02863 | -72.3% | -2.0703% | 8.9% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.02741 | 65.4% | -1.7925% | 7.7% |  |
| 2020-11-09 | CHEF@2011-07-28 | CHEF | 0.02406 | 42.7% | 1.0271% | -4.4% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | -0.02534 | -37.6% | 0.9528% | -4.1% |  |
| 2020-03-24 | RNT@2004-01-02 | AAN | 0.02738 | 32.4% | 0.8867% | -3.8% |  |
| 2018-10-10 | ESL@2004-01-02 | ESL | -0.02929 | 30.0% | -0.8780% | 3.8% |  |
| 2020-04-27 | CVETV@2019-02-05 | CVET | 0.02637 | 32.5% | 0.8570% | -3.7% |  |
| 2020-03-24 | AMHC@2004-01-02 | TVTY | -0.02551 | 32.2% | -0.8209% | 3.5% |  |
| 2012-05-03 | VCLK@2004-01-02 | VCLK | 0.03600 | -22.2% | -0.8000% | 3.4% |  |
| 2012-01-31 | PRXL@2004-01-02 | PRXL | 0.04491 | 17.8% | 0.7990% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.20 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **39,188**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
