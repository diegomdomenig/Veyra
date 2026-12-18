# r2_fq53_multiple_residual_quality__split_plag21_small

Doubt test on __split_small: __split_plag21 outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.51 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.27 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -81% / 15% / -37% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.18 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.43 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.26 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | 0.26 |
| residual Sharpe after momentum and reversal | 0.51 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.20 |
| rank IC x 100 | 0.01 | -0.13 |
| IC t-stat | 0.18 | -1.56 |
| P&L t-stat, gross, unsmoothed | 0.43 | 0.77 |
| Sharpe, gross, best-net half-life | 0.27 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.02 |
| best-net half-life | 40 | 5 |
| style R² | 0.40 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.27 | **0.51** | -0.26 | -0.06 | 0.15 |
| unsmoothed (h0) | 0.16 | 0.50 | -0.26 | -0.17 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | -0.36 | 0.01 | 0.05 | -0.14 | -0.39 | 0.08 | -0.37 | 0.10 | 0.23 | 0.28 | 0.42 | 0.41 | -0.25 | 0.40 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.16 | -0.69% | 0.95% | 7.5% |
| 2 | -0.09 | 0.17 | -0.27% | 0.55% | 4.4% |
| 5 | -0.03 | 0.20 | -0.09% | 0.45% | 3.6% |
| 10 | 0.01 | 0.22 | 0.03% | 0.39% | 3.1% |
| 20 | 0.05 | 0.25 | 0.16% | 0.36% | 2.8% |
| 40 | 0.08 | 0.27 | 0.24% | 0.34% | 2.7% |
| 60 | 0.06 | 0.25 | 0.20% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.00 | 0.01 | -0.00 | -0.02 | -0.02 | -0.01 | -0.02 | 0.00 | -0.02 | -0.03 | -0.03 | -0.02 | 0.01 | -0.01 | -0.02 | -0.03 | -0.03 | -0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 0.77 | 0.54 | 0.99 | 0.47 | 0.77 | 0.54 |
| 2013 | 0.21 | 0.30 | 0.05 | 0.90 | 0.38 | 0.30 | 0.05 |
| 2014 | 0.21 | 1.99 | 1.77 | 1.50 | 1.08 | 1.99 | 1.77 |
| 2015 | -0.11 | 0.77 | 0.53 | 0.68 | 0.24 | 0.77 | 0.53 |
| 2016 | 0.33 | 2.00 | 1.79 | 1.84 | 1.42 | 2.00 | 1.79 |
| 2017 | -0.25 | -0.97 | -1.16 | -0.94 | -1.31 | -0.97 | -1.16 |
| 2018 | -0.03 | 0.05 | -0.14 | 0.06 | -0.32 | 0.05 | -0.14 |
| 2019 | -0.26 | -0.58 | -0.77 | -0.48 | -0.83 | -0.58 | -0.77 |
| 2020 | -0.33 | -1.91 | -2.10 | -2.71 | -3.06 | -1.91 | -2.10 |
| 2021 | 0.12 | 1.13 | 1.00 | 1.00 | 0.73 | 1.13 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.27

- Top 1% of name-days: -81% of the gross P&L (15% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.79% against 0.83%).
- Against the market: long side 0.76% a year (Sharpe 0.27), short side 0.09% (Sharpe 0.03; positive = its names lagged the market); long share 90%. Raw: long 8.61%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.10% | -0.05 | 0.63 |
| mid | 70% | 0.58% | 0.31 | 0.34 |
| high | 41% | 0.34% | 0.42 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.229% | -27.7% | 565 |
| ASF@2004-01-02 | NSP | 0.131% | 15.8% | 2517 |
| FLGT@2016-09-29 | FLGT | -0.123% | -14.9% | 442 |
| BLNK@2018-02-14 | BLNK | -0.120% | -14.5% | 336 |
| GME@2004-01-02 | GME | 0.114% | 13.8% | 1066 |
| USNA@2004-01-02 | USNA | 0.093% | 11.3% | 2466 |
| ECYT@2011-02-04 |  | -0.088% | -10.7% | 985 |
| BOOT@2014-10-30 | BOOT | -0.086% | -10.4% | 1471 |
| ITMN@2004-01-02 |  | 0.083% | 10.1% | 630 |
| MARA@2014-07-28 | MARA | -0.083% | -10.1% | 251 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00628 | 168.1% | -1.0552% | -12.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00545 | 151.2% | -0.8237% | -10.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00386 | 170.8% | 0.6591% | 8.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00721 | 76.3% | -0.5505% | -6.7% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.00965 | 38.4% | -0.3710% | -4.5% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.00681 | 52.5% | -0.3575% | -4.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00261 | 134.8% | 0.3520% | 4.3% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00620 | -55.6% | 0.3443% | 4.2% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00383 | 89.7% | -0.3440% | -4.2% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | -0.00584 | -55.7% | 0.3256% | 3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: -309% of the gross P&L (13% of the absolute contributions); top 10 names: -62%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.58% against 0.51%).
- Against the market: long side 0.98% a year (Sharpe 0.34), short side -0.41% (Sharpe -0.12; positive = its names lagged the market); long share 171%. Raw: long 8.79%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -30% | -0.15% | -0.07 | 0.63 |
| mid | 66% | 0.33% | 0.18 | 0.34 |
| high | 64% | 0.33% | 0.36 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.214% | -42.2% | 562 |
| ASF@2004-01-02 | NSP | 0.109% | 21.6% | 2021 |
| FLGT@2016-09-29 | FLGT | -0.106% | -20.9% | 441 |
| KPTI@2013-11-06 | KPTI | 0.101% | 20.0% | 1688 |
| BLNK@2018-02-14 | BLNK | -0.101% | -19.9% | 333 |
| ZOLT@2004-01-02 |  | -0.101% | -19.8% | 543 |
| BOOT@2014-10-30 | BOOT | -0.083% | -16.4% | 1471 |
| USNA@2004-01-02 | USNA | 0.081% | 15.9% | 2431 |
| CIEN@2004-01-02 | CIEN | 0.081% | 15.9% | 847 |
| ECYT@2011-02-04 |  | -0.080% | -15.7% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00609 | 168.1% | -1.0241% | -20.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00499 | 151.2% | -0.7544% | -14.9% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.01561 | 38.4% | -0.6001% | -11.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00712 | 76.3% | -0.5432% | -10.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00476 | 103.9% | 0.4946% | 9.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00288 | 170.8% | 0.4921% | 9.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00185 | 230.9% | 0.4264% | 8.4% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00673 | -55.6% | 0.3739% | 7.4% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.00696 | 52.5% | -0.3653% | -7.2% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00431 | -81.4% | -0.3506% | -6.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.05 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **68,728**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
