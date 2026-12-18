# r2_nw8_soft_news_reversal__dn_hold21_vsall

Down leg held flat 21 sessions: minus z[k] of SOFTONLY drops (z[k] <= -1) on rows k+1 .. k+21, against every other name at 0 (the drop reverts through k+22).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.00 / -0.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.14 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 980% / 29% / 138% |
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.59 |
| IC t-stat (Newey-West, 10 lags) | -1.99 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0012 / -0.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.66 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / 0.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.51.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | 0.10 |
| residual Sharpe after momentum and reversal | -0.00 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.10 |
| rank IC x 100 | -0.32 | 0.00 |
| IC t-stat | -1.99 | 0.01 |
| P&L t-stat, gross, unsmoothed | 0.49 | 0.31 |
| Sharpe, gross, best-net half-life | 0.10 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.16 | **-0.00** | -0.02 | 0.14 | 0.06 |
| unsmoothed (h0) | 0.16 | -0.00 | -0.02 | 0.14 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.10 | 0.21 | -0.23 | 0.21 | 0.24 | -0.16 | -0.04 | -0.03 | -0.22 | 0.06 | 0.05 | -0.12 | -0.05 | 0.06 | 0.22 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.16 | -1.47% | 1.57% | 12.5% |
| 2 | -0.66 | -0.02 | -1.37% | 1.08% | 8.6% |
| 5 | -0.67 | -0.07 | -1.29% | 0.90% | 7.1% |
| 10 | -0.60 | -0.05 | -1.07% | 0.73% | 5.8% |
| 20 | -0.44 | 0.04 | -0.74% | 0.57% | 4.5% |
| 40 | -0.33 | 0.09 | -0.54% | 0.44% | 3.5% |
| 60 | -0.29 | 0.10 | -0.48% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.36 | -0.33 | -0.34 | -0.34 | -0.33 | -0.31 | -0.30 | -0.29 | -0.28 | -0.27 | -0.30 | -0.32 | -0.35 | -0.29 | -0.31 | -0.33 | -0.33 | -0.31 | -0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -2.30 | -3.26 | -2.30 | -3.26 | -0.67 | -1.05 |
| 2013 | 0.09 | 1.80 | 0.80 | 1.80 | 0.80 | 2.65 | 2.13 |
| 2014 | -0.83 | -0.13 | -1.34 | -0.13 | -1.34 | 1.12 | 0.51 |
| 2015 | -0.52 | -0.87 | -1.83 | -0.87 | -1.83 | -1.52 | -1.97 |
| 2016 | 0.35 | -0.54 | -1.38 | -0.54 | -1.38 | -1.01 | -1.40 |
| 2017 | -0.66 | -0.26 | -1.32 | -0.26 | -1.32 | 0.69 | 0.23 |
| 2018 | -0.34 | -0.06 | -0.92 | -0.06 | -0.92 | -0.64 | -1.05 |
| 2019 | -0.35 | -0.11 | -0.87 | -0.11 | -0.87 | -0.47 | -0.84 |
| 2020 | -0.63 | 2.61 | 2.07 | 2.61 | 2.07 | 1.79 | 1.46 |
| 2021 | -0.08 | -0.20 | -0.87 | -0.20 | -0.87 | -0.39 | -0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.16

- Top 1% of name-days: 980% of the gross P&L (29% of the absolute contributions); top 10 names: 138%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.30% against 0.35%).
- Against the market: long side 0.21% a year (Sharpe 0.08), short side 0.16% (Sharpe 0.11; positive = its names lagged the market); long share 57%. Raw: long 8.06%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.03% | 0.02 | 0.18 |
| mid | -188% | -0.66% | -0.45 | 0.26 |
| high | 280% | 0.99% | 0.61 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.149% | 42.2% | 2517 |
| UAUA@2006-02-02 | UAL | 0.121% | 34.2% | 2517 |
| FB@2012-05-18 | FB | 0.117% | 33.2% | 2162 |
| AIMT@2015-08-06 |  | 0.108% | 30.5% | 945 |
| PCG@2004-01-02 | PCG | 0.098% | 27.7% | 2517 |
| WYNN@2004-01-02 | WYNN | -0.094% | -26.7% | 2517 |
| FSLR@2006-11-17 | FSLR | -0.092% | -26.1% | 2517 |
| GEB@2004-01-02 | INO | 0.084% | 23.9% | 1305 |
| HA@2004-01-02 | HA | -0.083% | -23.5% | 2370 |
| ARIA@2004-01-02 |  | 0.081% | 22.8% | 1257 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00690 | 171.6% | 1.1845% | 33.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00949 | -81.2% | -0.7700% | -21.8% | yes |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00705 | 92.6% | 0.6527% | 18.5% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00827 | 72.9% | 0.6025% | 17.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00771 | 74.6% | 0.5753% | 16.3% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | 0.00784 | 65.4% | 0.5124% | 14.5% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00562 | 71.9% | 0.4045% | 11.5% |  |
| 2012-09-24 | QSC@2004-01-02 | QCOR | 0.01093 | -36.7% | -0.4009% | -11.4% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00791 | -48.6% | -0.3842% | -10.9% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00497 | 76.2% | 0.3788% | 10.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.17 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **65,130**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
