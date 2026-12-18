# r2_fs42_bb_price_anchor__band10_big

__band10 among firms buying at least 1% of market cap a year (buyback_ttm / mcap >= 1%); other names out.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.71 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.48 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 82% / 13% / -12% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.00 |
| IC t-stat (Newey-West, 10 lags) | 0.01 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 56% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.62 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 9.1% |
| cost-model cost a year | 3.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.09% / -0.87% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 10% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.19 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.20 | 0.04 |
| residual Sharpe after momentum and reversal | 0.71 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.24 |
| rank IC x 100 | 0.00 | 0.12 |
| IC t-stat | 0.01 | 0.71 |
| P&L t-stat, gross, unsmoothed | 0.62 | 0.12 |
| Sharpe, gross, best-net half-life | 0.45 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.18 |
| best-net half-life | 5 | 5 |
| style R² | 0.11 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.45 | **0.71** | -0.10 | -0.16 | 0.07 |
| unsmoothed (h0) | 0.20 | 0.37 | -0.09 | -0.10 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.10 | -0.06 | 0.05 | -0.00 | -0.10 | -0.15 | 0.23 | -0.07 | -0.06 | 0.06 | 0.01 | -0.01 | 0.02 | -0.05 | 0.11 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.18 | 0.20 | -3.15% | 3.42% | 27.1% |
| 2 | -0.38 | 0.34 | -1.02% | 1.66% | 13.2% |
| 5 | -0.07 | 0.45 | -0.18% | 1.15% | 9.1% |
| 10 | -0.15 | 0.26 | -0.41% | 0.87% | 6.9% |
| 20 | -0.38 | 0.02 | -0.94% | 0.74% | 5.9% |
| 40 | -0.45 | -0.10 | -1.07% | 0.58% | 4.6% |
| 60 | -0.54 | -0.19 | -1.22% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.03 | 0.21 | 0.03 | -0.05 | -0.07 | 0.03 | 0.10 | 0.11 | 0.13 | 0.05 | 0.19 | 0.22 | 0.26 | 0.30 | 0.23 | 0.28 | 0.33 | 0.23 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 2.25 | 1.61 | 1.69 | 0.08 | 2.25 | 1.61 |
| 2013 | -0.03 | -0.29 | -0.89 | 0.43 | -1.12 | -0.29 | -0.89 |
| 2014 | 0.15 | -0.19 | -0.90 | -0.19 | -1.87 | -0.19 | -0.90 |
| 2015 | -0.12 | -0.03 | -0.64 | -0.25 | -1.83 | -0.03 | -0.64 |
| 2016 | -0.97 | -0.11 | -0.89 | -2.12 | -3.96 | -0.11 | -0.89 |
| 2017 | -0.56 | 0.91 | 0.29 | -0.50 | -2.05 | 0.91 | 0.29 |
| 2018 | -0.46 | -0.41 | -0.94 | -0.90 | -2.38 | -0.41 | -0.94 |
| 2019 | -0.07 | 0.31 | -0.34 | 0.53 | -1.11 | 0.31 | -0.34 |
| 2020 | 0.64 | 0.64 | 0.29 | 0.42 | -0.58 | 0.64 | 0.29 |
| 2021 | 0.91 | 1.16 | 0.73 | 1.79 | 0.50 | 1.16 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.45

- Top 1% of name-days: 82% of the gross P&L (13% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.28% against 1.22%).
- Against the market: long side 2.09% a year (Sharpe 0.69), short side -0.87% (Sharpe -0.33; positive = its names lagged the market); long share 172%. Raw: long 9.97%, short -8.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.68% | 0.52 | 0.19 |
| mid | 17% | 0.21% | 0.13 | 0.30 |
| high | 27% | 0.33% | 0.15 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAWW@2006-05-31 | AAWW | 0.144% | 11.8% | 995 |
| MYGN@2004-01-02 | MYGN | 0.132% | 10.9% | 1055 |
| FII@2004-01-02 | FHI | 0.123% | 10.1% | 661 |
| SYMC@2004-01-02 | NLOK | -0.120% | -9.8% | 1318 |
| LOGM@2009-07-01 | LOGM | -0.112% | -9.2% | 1460 |
| FCNCA@2004-01-02 | FCNCA | -0.108% | -8.8% | 401 |
| ADP@2004-01-02 | ADP | -0.107% | -8.8% | 1522 |
| WFSL@2004-01-02 | WAFD | 0.101% | 8.3% | 1556 |
| WDR@2004-01-02 |  | -0.100% | -8.2% | 2243 |
| NTGR@2004-01-02 | NTGR | -0.097% | -7.9% | 1166 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ALXN@2004-01-02 | ALXN | 0.02410 | 29.2% | 0.7038% | 5.8% |  |
| 2021-01-06 | WFSL@2004-01-02 | WAFD | 0.07343 | 9.5% | 0.6946% | 5.7% |  |
| 2020-03-18 | CRMT@2004-01-02 | CRMT | -0.01748 | -35.2% | 0.6158% | 5.1% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00743 | 76.6% | -0.5687% | -4.7% |  |
| 2020-03-24 | CRMT@2004-01-02 | CRMT | -0.01969 | 25.6% | -0.5042% | -4.1% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | -0.00770 | 57.1% | -0.4400% | -3.6% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.00917 | 46.9% | -0.4301% | -3.5% |  |
| 2020-11-06 | UEIC@2004-01-02 | UEIC | 0.04020 | 10.7% | 0.4293% | 3.5% |  |
| 2021-01-27 | DBX@2018-03-23 | DBX | 0.04382 | 9.3% | 0.4066% | 3.3% |  |
| 2021-01-25 | TR@2004-01-02 | TR | 0.02482 | 15.7% | 0.3887% | 3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: 177% of the gross P&L (13% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.54% against 0.52%).
- Against the market: long side 1.85% a year (Sharpe 0.58), short side -1.33% (Sharpe -0.48; positive = its names lagged the market); long share 355%. Raw: long 9.73%, short -9.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.34% | 0.25 | 0.19 |
| mid | -46% | -0.24% | -0.14 | 0.30 |
| high | 80% | 0.42% | 0.19 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LOGM@2009-07-01 | LOGM | -0.163% | -31.2% | 1346 |
| FII@2004-01-02 | FHI | 0.157% | 30.1% | 608 |
| EBAY@2004-01-02 | EBAY | 0.145% | 27.8% | 1365 |
| HTI@2004-11-01 | HALO | -0.139% | -26.6% | 401 |
| ADBE@2004-01-02 | ADBE | -0.138% | -26.3% | 1820 |
| ALXN@2004-01-02 | ALXN | 0.137% | 26.3% | 582 |
| PRGS@2004-01-02 | PRGS | 0.131% | 25.1% | 1391 |
| WDR@2004-01-02 |  | -0.130% | -24.9% | 2124 |
| LCC@2005-09-27 | AAL | 0.129% | 24.6% | 641 |
| IBOC@2004-01-02 | IBOC | 0.124% | 23.6% | 128 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ALXN@2004-01-02 | ALXN | 0.03385 | 29.2% | 0.9884% | 18.9% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | -0.01906 | 50.4% | -0.9616% | -18.4% |  |
| 2020-12-18 | QLYS@2012-09-28 | QLYS | 0.03547 | 18.7% | 0.6621% | 12.7% |  |
| 2020-03-16 | SWKS@2004-01-02 | SWKS | 0.03589 | -18.2% | -0.6529% | -12.5% |  |
| 2020-03-18 | MHP@2004-01-02 | SPGI | 0.04280 | -15.2% | -0.6502% | -12.4% |  |
| 2015-02-11 | PIR@2004-01-02 | PIR | 0.02648 | -24.3% | -0.6445% | -12.3% |  |
| 2021-01-06 | WFSL@2004-01-02 | WAFD | 0.06584 | 9.5% | 0.6228% | 11.9% |  |
| 2020-03-24 | NUAN@2004-01-02 | NUAN | 0.04844 | 11.0% | 0.5338% | 10.2% |  |
| 2020-03-24 | AAPL@2004-01-02 | AAPL | 0.05096 | 10.0% | 0.5112% | 9.8% |  |
| 2020-03-16 | WLP@2004-01-02 | ANTM | 0.02931 | -17.1% | -0.5021% | -9.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.07 | -0.34 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **21,870**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
