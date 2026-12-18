# r2_ow67_13d_first_fast__fund

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; main reporting person not IN or CO (variant d).

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.16** |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.08 / -0.32 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.13 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -190% / 52% / -150% |
| rank IC (1 session ahead), mean | 0.0079 |
| IC information ratio, annualised | 1.11 |
| IC t-stat (Newey-West, 10 lags) | 2.67 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.11 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -1.98 |
| annual return, net of 5 bps | -3.15% |
| daily turnover | 13.9% |
| cost-model cost a year | 13.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.91% / -0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 65% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.16 | -0.19 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.35 | -0.39 |
| residual Sharpe after momentum and reversal | -0.08 | -0.21 |
| Sharpe, gross, returns clipped at ±30% | -0.13 | -0.18 |
| rank IC x 100 | 0.79 | 0.11 |
| IC t-stat | 2.67 | 0.58 |
| P&L t-stat, gross, unsmoothed | -1.11 | -1.22 |
| Sharpe, gross, best-net half-life | -0.16 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.39 |
| best-net half-life | 5 | 5 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.16 | **-0.08** | -0.22 | -0.09 | 0.02 |
| unsmoothed (h0) | -0.35 | -0.32 | -0.08 | -0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | -0.06 | 0.04 | -0.00 | -0.04 | -0.12 | 0.02 | -0.03 | 0.05 | 0.05 | 0.04 | -0.01 | 0.04 | -0.06 | 0.03 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | -0.35 | -7.53% | 4.10% | 32.5% |
| 2 | -0.86 | -0.50 | -7.30% | 2.82% | 22.4% |
| 5 | -0.44 | -0.16 | -3.15% | 1.75% | 13.9% |
| 10 | -0.50 | -0.26 | -2.92% | 1.14% | 9.0% |
| 20 | -0.66 | -0.46 | -3.22% | 0.74% | 5.9% |
| 40 | -0.95 | -0.76 | -3.89% | 0.55% | 4.4% |
| 60 | -1.09 | -0.89 | -4.17% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.79 | 0.72 | 0.68 | 0.84 | 0.42 | 0.28 | 0.23 | 0.20 | 0.29 | 0.49 | 0.57 | 0.52 | 0.61 | 0.77 | 0.55 | 0.48 | 0.64 | 0.56 | 0.48 | 0.67 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.91 | -0.31 | -0.63 | -1.82 | -2.23 | -0.31 | -0.63 |
| 2013 | 1.19 | -0.81 | -1.19 | -0.43 | -0.75 | -0.81 | -1.19 |
| 2014 | 0.84 | -0.35 | -0.71 | -1.15 | -1.92 | -0.35 | -0.71 |
| 2015 | 1.28 | 0.73 | 0.42 | 0.10 | -0.50 | 0.73 | 0.42 |
| 2016 | -0.37 | 2.36 | 2.10 | 0.71 | 0.17 | 2.36 | 2.10 |
| 2017 | -0.92 | 0.19 | -0.16 | 0.31 | -0.18 | 0.19 | -0.16 |
| 2018 | 0.52 | 0.59 | 0.27 | 0.65 | 0.12 | 0.59 | 0.27 |
| 2019 | 0.35 | -1.30 | -1.55 | -1.38 | -1.96 | -1.30 | -1.55 |
| 2020 | 2.21 | -0.77 | -0.94 | -1.04 | -1.32 | -0.77 | -0.94 |
| 2021 | 3.69 | -2.17 | -2.47 | 0.65 | 0.11 | -2.17 | -2.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.16

- Top 1% of name-days: -190% of the gross P&L (52% of the absolute contributions); top 10 names: -150%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.94% against -1.16%).
- Against the market: long side -0.91% a year (Sharpe -0.13), short side -0.15% (Sharpe -0.05; positive = its names lagged the market); long share 86%. Raw: long 7.96%, short -9.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -99% | 1.15% | 0.23 | 0.32 |
| mid | 166% | -1.93% | -0.36 | 0.33 |
| high | 33% | -0.39% | -0.11 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 1.154% | -99.3% | 1274 |
| PDX@2004-01-02 | MD | -0.736% | 63.3% | 2402 |
| OLN@2004-01-02 | OLN | -0.675% | 58.1% | 2402 |
| SWIR@2004-01-02 | SWIR | 0.570% | -49.0% | 1805 |
| HTWR@2009-02-25 |  | 0.428% | -36.8% | 1109 |
| TERP@2014-07-18 |  | 0.356% | -30.6% | 1236 |
| NCS@2004-01-02 | CNR | -0.340% | 29.2% | 678 |
| BSFT@2010-06-16 |  | 0.335% | -28.8% | 1479 |
| EPZM@2013-05-31 | EPZM | 0.329% | -28.3% | 1713 |
| DESP@2017-09-20 | DESP | 0.326% | -28.1% | 426 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.17950 | 24.4% | 4.3731% | -37.7% |  |
| 2019-09-12 | MW@2004-01-02 | TLRD | 0.12853 | -29.8% | -3.8363% | 33.0% |  |
| 2020-04-17 | SWIR@2004-01-02 | SWIR | 0.15937 | 22.6% | 3.6070% | -31.1% |  |
| 2020-03-16 | BLI@2004-01-02 | BIG | 0.12426 | -24.6% | -3.0558% | 26.3% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.07738 | 37.4% | 2.8971% | -25.0% |  |
| 2020-03-17 | BLI@2004-01-02 | BIG | 0.10034 | 28.5% | 2.8574% | -24.6% |  |
| 2020-03-12 | BLI@2004-01-02 | BIG | 0.13140 | -21.7% | -2.8544% | 24.6% |  |
| 2016-04-06 | CWEI@2004-01-02 | CWEI | 0.12515 | 22.5% | 2.8188% | -24.3% |  |
| 2012-08-01 | DRIV@2004-01-02 | DRIV | 0.13521 | -20.1% | -2.7134% | 23.4% |  |
| 2014-11-05 | BSFT@2010-06-16 | BSFT | 0.15083 | 17.8% | 2.6795% | -23.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.35

- Top 1% of name-days: 67% of the gross P&L (56% of the absolute contributions); top 10 names: 61%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -2.88% against -3.28%).
- Against the market: long side -3.72% a year (Sharpe -0.38), short side 0.47% (Sharpe 0.13; positive = its names lagged the market); long share 114%. Raw: long 0.39%, short -3.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | 0.14% | 0.02 | 0.22 |
| mid | 132% | -4.32% | -0.71 | 0.22 |
| high | -28% | 0.91% | 0.16 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -1.109% | 33.9% | 1624 |
| ARIA@2004-01-02 |  | -0.785% | 24.0% | 809 |
| DRIV@2004-01-02 |  | -0.620% | 18.9% | 507 |
| CUTR@2004-03-31 | CUTR | 0.599% | -18.3% | 645 |
| BNFT@2013-09-18 | BNFT | -0.527% | 16.1% | 918 |
| BLI@2004-01-02 | BIG | -0.494% | 15.1% | 1624 |
| CWEI@2004-01-02 |  | 0.472% | -14.4% | 875 |
| MW@2004-01-02 | TLRD | 0.466% | -14.2% | 1266 |
| BWLD@2004-01-02 |  | 0.447% | -13.7% | 1013 |
| DVN@2004-01-02 | DVN | -0.439% | 13.4% | 1624 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.23966 | -44.4% | -10.6515% | 32.6% |  |
| 2020-02-20 | PDX@2004-01-02 | MD | 0.35214 | -21.2% | -7.4561% | 22.8% |  |
| 2012-08-01 | DRIV@2004-01-02 | DRIV | 0.34505 | -20.1% | -6.9243% | 21.2% |  |
| 2020-06-11 | BNFT@2013-09-18 | BNFT | 0.29357 | -19.4% | -5.6906% | 17.4% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | 0.32374 | 17.3% | 5.5942% | -17.1% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.14808 | 37.4% | 5.5443% | -16.9% |  |
| 2020-03-12 | BLI@2004-01-02 | BIG | 0.22741 | -21.7% | -4.9402% | 15.1% |  |
| 2020-04-24 | GTT@2013-06-17 | GTT | 0.28646 | 15.3% | 4.3773% | -13.4% |  |
| 2020-03-18 | WPXw@2011-12-12 | WPX | 0.14779 | -27.5% | -4.0630% | 12.4% |  |
| 2020-03-16 | OXY@2004-01-02 | OXY | 0.24503 | -15.7% | -3.8490% | 11.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.53 | 0.93 |

## Trials

Trials in this window, every evaluation counted: **53,202**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
