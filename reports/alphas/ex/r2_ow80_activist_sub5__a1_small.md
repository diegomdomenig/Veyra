# r2_ow80_activist_sub5__a1_small

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; A1, less liquid half.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.20 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.18 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1085% / 28% / 134% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.24 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0020 / -0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.04 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / -0.56% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.21 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.01 | 0.12 |
| residual Sharpe after momentum and reversal | 0.20 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.14 |
| rank IC x 100 | 0.04 | -0.35 |
| IC t-stat | 0.24 | -2.22 |
| P&L t-stat, gross, unsmoothed | 0.04 | 0.40 |
| Sharpe, gross, best-net half-life | 0.23 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.03 |
| best-net half-life | 40 | 40 |
| style R² | 0.05 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.23 | **0.20** | -0.01 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.01 | 0.09 | -0.01 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.04 | 0.05 | -0.07 | 0.12 | -0.00 | -0.05 | -0.05 | 0.00 | -0.00 | -0.07 | -0.02 | -0.09 | 0.04 | 0.04 | 0.05 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.01 | -0.82% | 0.60% | 4.8% |
| 2 | -0.35 | -0.05 | -0.84% | 0.47% | 3.7% |
| 5 | -0.34 | -0.06 | -0.81% | 0.42% | 3.4% |
| 10 | -0.26 | 0.01 | -0.61% | 0.39% | 3.1% |
| 20 | -0.12 | 0.14 | -0.28% | 0.35% | 2.8% |
| 40 | -0.03 | 0.23 | -0.06% | 0.32% | 2.6% |
| 60 | -0.03 | 0.23 | -0.07% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.01 | -0.01 | -0.01 | -0.01 | 0.03 | 0.04 | 0.06 | 0.05 | 0.04 | 0.05 | 0.07 | 0.07 | 0.07 | 0.06 | 0.08 | 0.09 | 0.08 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 0.10 | -0.18 | 0.85 | 0.51 | 0.10 | -0.18 |
| 2013 | -0.10 | 1.26 | 1.00 | 1.35 | 0.98 | 1.26 | 1.00 |
| 2014 | 0.38 | 1.16 | 0.94 | -0.23 | -0.53 | 1.16 | 0.94 |
| 2015 | -0.11 | -1.10 | -1.37 | -1.25 | -1.61 | -1.10 | -1.37 |
| 2016 | -0.60 | 0.18 | -0.10 | -0.85 | -1.23 | 0.18 | -0.10 |
| 2017 | 0.06 | 0.87 | 0.61 | 0.74 | 0.37 | 0.87 | 0.61 |
| 2018 | -0.38 | 0.53 | 0.23 | 0.63 | 0.27 | 0.53 | 0.23 |
| 2019 | 0.67 | 1.60 | 1.34 | 1.43 | 1.10 | 1.60 | 1.34 |
| 2020 | -0.14 | -0.53 | -0.77 | -0.50 | -0.84 | -0.53 | -0.77 |
| 2021 | 0.37 | -1.47 | -1.74 | -1.71 | -2.05 | -1.47 | -1.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.23

- Top 1% of name-days: 1085% of the gross P&L (28% of the absolute contributions); top 10 names: 134%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.37% against 0.51%).
- Against the market: long side 1.08% a year (Sharpe 0.44), short side -0.56% (Sharpe -0.44; positive = its names lagged the market); long share 206%. Raw: long 8.93%, short -8.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -30% | -0.15% | -0.09 | 0.49 |
| mid | 329% | 1.68% | 0.92 | 0.37 |
| high | -200% | -1.02% | -0.93 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITMN@2004-01-02 |  | 0.190% | 37.2% | 691 |
| PETD@2004-01-02 | PDCE | 0.116% | 22.8% | 2517 |
| VG@2006-05-24 | VG | 0.107% | 21.0% | 1490 |
| PVAC@2016-12-28 | PVAC | -0.107% | -20.9% | 440 |
| MAKO@2008-02-14 |  | 0.103% | 20.1% | 503 |
| ALNY@2004-05-28 | ALNY | 0.096% | 18.8% | 2517 |
| OTEX@2004-01-02 | OTEX | 0.095% | 18.7% | 2517 |
| WTW@2004-01-02 | WW | -0.094% | -18.5% | 2411 |
| MYOK@2015-10-29 |  | 0.090% | 17.5% | 797 |
| CUTR@2004-03-31 | CUTR | 0.089% | 17.5% | 1007 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00899 | 170.8% | 1.5359% | 30.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00492 | 146.0% | 0.7179% | 14.1% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00858 | 82.2% | 0.7048% | 13.8% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00679 | 92.8% | 0.6301% | 12.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00694 | 86.9% | 0.6027% | 11.8% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | 0.00769 | 72.4% | 0.5567% | 10.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00577 | 87.7% | 0.5058% | 9.9% |  |
| 2020-05-11 | MYOK@2015-10-29 | MYOK | 0.00819 | 58.6% | 0.4800% | 9.4% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.00727 | -65.9% | -0.4790% | -9.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00409 | 110.5% | 0.4519% | 8.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: 19576% of the gross P&L (32% of the absolute contributions); top 10 names: 2588%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.09% against 0.03%).
- Against the market: long side 0.92% a year (Sharpe 0.34), short side -0.87% (Sharpe -0.64; positive = its names lagged the market); long share 1917%. Raw: long 8.76%, short -8.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1796% | -0.55% | -0.28 | 0.49 |
| mid | 5343% | 1.64% | 0.78 | 0.38 |
| high | -3447% | -1.06% | -1.02 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITMN@2004-01-02 |  | 0.164% | 533.6% | 691 |
| FOLD@2007-05-31 | FOLD | 0.137% | 446.5% | 1783 |
| PETD@2004-01-02 | PDCE | 0.134% | 434.7% | 2517 |
| TSAI@2004-01-02 | ACIW | 0.126% | 409.5% | 2517 |
| ALLK@2018-07-19 | ALLK | 0.120% | 391.1% | 610 |
| BODY@2010-10-15 | BODY | -0.114% | -371.7% | 399 |
| BLDR@2005-06-22 | BLDR | 0.113% | 368.4% | 1595 |
| HTI@2004-11-01 | HALO | 0.110% | 358.2% | 2517 |
| YELL@2004-01-02 | YRCW | 0.104% | 337.9% | 1386 |
| LQDT@2006-02-23 | LQDT | -0.099% | -320.6% | 1046 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00933 | 170.8% | 1.5938% | 519.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00863 | 110.5% | 0.9540% | 310.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00705 | 103.9% | 0.7324% | 238.6% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00812 | 82.2% | 0.6671% | 217.3% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00768 | 86.9% | 0.6670% | 217.3% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00797 | 76.6% | 0.6102% | 198.8% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | 0.00839 | 72.4% | 0.6073% | 197.9% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00599 | 92.8% | 0.5553% | 180.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00625 | 87.7% | 0.5487% | 178.8% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.00693 | -73.5% | -0.5096% | -166.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.20 | -0.40 |

## Trials

Trials in this window, every evaluation counted: **71,976**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
