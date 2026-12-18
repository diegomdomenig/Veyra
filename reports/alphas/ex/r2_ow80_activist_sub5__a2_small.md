# r2_ow80_activist_sub5__a2_small

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; A2, less liquid half.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.04 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.12 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4007% / 37% / -764% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.68 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0044 / -1.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.20 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / -0.79% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | 0.03 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | -0.06 | 0.03 |
| residual Sharpe after momentum and reversal | -0.04 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | -0.12 | -0.02 |
| rank IC x 100 | -0.11 | -0.36 |
| IC t-stat | -0.68 | -2.19 |
| P&L t-stat, gross, unsmoothed | -0.20 | 0.09 |
| Sharpe, gross, best-net half-life | -0.05 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.17 |
| best-net half-life | 40 | 40 |
| style R² | 0.03 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.05 | **-0.04** | -0.07 | 0.03 | 0.01 |
| unsmoothed (h0) | -0.06 | -0.03 | -0.07 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | -0.00 | -0.01 | 0.05 | 0.03 | -0.11 | -0.02 | -0.01 | -0.01 | -0.02 | 0.06 | 0.01 | 0.08 | -0.02 | 0.03 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | -0.06 | -1.13% | 0.68% | 5.4% |
| 2 | -0.39 | -0.15 | -1.24% | 0.51% | 4.1% |
| 5 | -0.39 | -0.17 | -1.24% | 0.45% | 3.6% |
| 10 | -0.35 | -0.14 | -1.08% | 0.41% | 3.3% |
| 20 | -0.28 | -0.07 | -0.83% | 0.37% | 2.9% |
| 40 | -0.26 | -0.05 | -0.73% | 0.33% | 2.6% |
| 60 | -0.29 | -0.08 | -0.78% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.13 | -0.11 | -0.11 | -0.09 | -0.08 | -0.07 | -0.04 | -0.03 | -0.04 | -0.05 | -0.00 | 0.00 | 0.02 | -0.02 | -0.00 | -0.02 | -0.06 | -0.06 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.38 | 0.17 | 0.61 | 0.32 | 0.38 | 0.17 |
| 2013 | -0.20 | 0.50 | 0.28 | -0.11 | -0.42 | 0.50 | 0.28 |
| 2014 | 0.15 | 1.03 | 0.81 | 0.02 | -0.32 | 1.03 | 0.81 |
| 2015 | 0.45 | -0.56 | -0.75 | 0.78 | 0.51 | -0.56 | -0.75 |
| 2016 | -0.56 | -0.35 | -0.54 | -0.59 | -0.89 | -0.35 | -0.54 |
| 2017 | 0.11 | -0.77 | -1.01 | -0.33 | -0.63 | -0.77 | -1.01 |
| 2018 | -0.71 | 0.11 | -0.15 | 0.71 | 0.37 | 0.11 | -0.15 |
| 2019 | 0.13 | 1.24 | 1.03 | 0.52 | 0.27 | 1.24 | 1.03 |
| 2020 | -0.83 | -0.47 | -0.64 | -0.44 | -0.68 | -0.47 | -0.64 |
| 2021 | 0.23 | -1.18 | -1.38 | -1.50 | -1.79 | -1.18 | -1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.05

- Top 1% of name-days: -4007% of the gross P&L (37% of the absolute contributions); top 10 names: -764%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.31% against -0.15%).
- Against the market: long side 0.68% a year (Sharpe 0.23), short side -0.79% (Sharpe -0.63; positive = its names lagged the market); long share -591%. Raw: long 8.51%, short -8.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 217% | -0.32% | -0.13 | 0.45 |
| mid | -916% | 1.35% | 0.51 | 0.40 |
| high | 798% | -1.18% | -0.99 | 0.15 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PETD@2004-01-02 | PDCE | 0.244% | -165.0% | 2517 |
| VG@2006-05-24 | VG | 0.235% | -159.4% | 1490 |
| OTEX@2004-01-02 | OTEX | 0.214% | -145.0% | 2517 |
| WTW@2004-01-02 | WW | -0.214% | 144.8% | 2411 |
| KERX@2004-01-02 | KERX | -0.170% | 115.2% | 991 |
| CBIZ@2004-01-02 | CBZ | 0.169% | -114.5% | 2517 |
| ACHC@2011-11-01 | ACHC | 0.167% | -113.1% | 2266 |
| RUBI@2014-04-02 | MGNI | 0.165% | -112.0% | 944 |
| LOPE@2008-11-20 | LOPE | 0.160% | -108.4% | 2517 |
| TSAI@2004-01-02 | ACIW | 0.158% | -107.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.01838 | 86.9% | 1.5968% | -108.2% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01622 | 92.8% | 1.5046% | -102.0% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.01457 | -63.6% | -0.9268% | 62.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00768 | 110.5% | 0.8484% | -57.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.01479 | 55.7% | 0.8237% | -55.8% |  |
| 2015-10-27 | RCII@2004-01-02 | RCII | 0.02253 | -29.9% | -0.6745% | 45.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00592 | 112.4% | 0.6653% | -45.1% |  |
| 2014-09-12 | VCLK@2004-01-02 | CNVR | 0.02151 | 30.3% | 0.6514% | -44.1% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.01032 | 58.6% | 0.6047% | -41.0% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00696 | 83.9% | 0.5841% | -39.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: -3435% of the gross P&L (43% of the absolute contributions); top 10 names: -662%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.32% against -0.20%).
- Against the market: long side 1.05% a year (Sharpe 0.31), short side -1.18% (Sharpe -0.85; positive = its names lagged the market); long share -791%. Raw: long 8.85%, short -9.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | -0.05% | -0.02 | 0.45 |
| mid | -558% | 1.09% | 0.36 | 0.40 |
| high | 633% | -1.24% | -1.10 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PETD@2004-01-02 | PDCE | 0.296% | -151.5% | 2517 |
| TSAI@2004-01-02 | ACIW | 0.239% | -122.6% | 2517 |
| ALLK@2018-07-19 | ALLK | 0.230% | -117.9% | 610 |
| VG@2006-05-24 | VG | 0.210% | -107.5% | 1490 |
| WTW@2004-01-02 | WW | -0.193% | 99.0% | 2411 |
| OTEX@2004-01-02 | OTEX | 0.189% | -96.9% | 2517 |
| RETA@2016-05-26 | RETA | -0.175% | 89.6% | 838 |
| WBMD@2005-09-29 |  | 0.173% | -88.6% | 1447 |
| RUBI@2014-04-02 | MGNI | 0.165% | -84.6% | 944 |
| ABG@2004-01-02 | ABG | 0.158% | -80.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.02298 | 86.9% | 1.9963% | -102.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.01643 | 110.5% | 1.8160% | -93.1% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01349 | 92.8% | 1.2517% | -64.2% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.01747 | 55.7% | 0.9725% | -49.9% |  |
| 2014-09-12 | VCLK@2004-01-02 | CNVR | 0.03190 | 30.3% | 0.9663% | -49.5% |  |
| 2020-05-06 | LPSN@2004-01-02 | LPSN | 0.02187 | 40.3% | 0.8818% | -45.2% |  |
| 2015-10-27 | RCII@2004-01-02 | RCII | 0.02773 | -29.9% | -0.8303% | 42.6% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.01240 | -63.6% | -0.7884% | 40.4% |  |
| 2016-12-15 | PACB@2010-10-27 | PACB | 0.01720 | -43.6% | -0.7501% | 38.5% |  |
| 2021-12-09 | RETA@2016-05-26 | RETA | 0.01476 | -46.5% | -0.6867% | 35.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.34 | -0.50 |

## Trials

Trials in this window, every evaluation counted: **71,927**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
