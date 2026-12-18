# r2_ow67_13d_first_fast__close_h1

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; close clock, H = 1.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.09** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.05 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.03 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -348% / 53% / -608% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.42 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.39 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.59 |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -4.77 |
| annual return, net of 5 bps | -4.48% |
| daily turnover | 28.5% |
| cost-model cost a year | 42.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.52% / -0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 27% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.09 | -0.09 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.12 | -0.10 |
| residual Sharpe after momentum and reversal | -0.05 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | -0.03 |
| rank IC x 100 | 0.19 | 0.09 |
| IC t-stat | 0.42 | 0.31 |
| P&L t-stat, gross, unsmoothed | -0.39 | -0.33 |
| Sharpe, gross, best-net half-life | -0.09 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 | -0.41 |
| best-net half-life | 2 | 2 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.09 | **-0.05** | -0.04 | -0.08 | 0.00 |
| unsmoothed (h0) | -0.12 | -0.10 | -0.05 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | -0.01 | 0.00 | 0.05 | -0.03 | -0.04 | 0.02 | -0.02 | 0.03 | 0.01 | 0.01 | -0.01 | -0.00 | 0.02 | 0.01 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | -0.12 | -7.38% | 6.49% | 51.5% |
| 2 | -0.59 | -0.09 | -4.48% | 3.58% | 28.5% |
| 5 | -0.71 | -0.40 | -4.09% | 1.55% | 12.3% |
| 10 | -0.78 | -0.55 | -3.61% | 0.83% | 6.6% |
| 20 | -0.90 | -0.68 | -3.64% | 0.63% | 5.0% |
| 40 | -0.87 | -0.66 | -3.42% | 0.54% | 4.3% |
| 60 | -0.83 | -0.64 | -3.30% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.60 | 1.13 | 0.51 | 0.21 | 0.84 | -0.33 | 0.01 | 0.07 | -0.05 | -0.03 | -0.05 | 0.03 | 0.71 | 0.27 | 0.96 | -0.06 | 0.69 | 0.69 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -2.00 | -1.89 | -2.43 | -1.01 | -2.21 | -1.89 | -2.43 |
| 2013 | 0.70 | -0.12 | -0.59 | -0.50 | -1.02 | -0.12 | -0.59 |
| 2014 | 0.76 | -0.02 | -0.78 | 1.17 | -0.24 | -0.02 | -0.78 |
| 2015 | 1.38 | 1.29 | 0.77 | 0.19 | -1.16 | 1.29 | 0.77 |
| 2016 | 1.03 | 0.68 | 0.14 | 0.38 | -0.60 | 0.68 | 0.14 |
| 2017 | -1.11 | -0.94 | -1.44 | -0.07 | -1.02 | -0.94 | -1.44 |
| 2018 | -0.99 | 1.32 | 0.81 | 1.10 | -0.09 | 1.32 | 0.81 |
| 2019 | 1.21 | -0.96 | -1.48 | -1.26 | -2.32 | -0.96 | -1.48 |
| 2020 | -1.31 | -1.22 | -1.57 | -1.20 | -1.97 | -1.22 | -1.57 |
| 2021 | 2.31 | 0.90 | 0.43 | 0.40 | -0.68 | 0.90 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.09

- Top 1% of name-days: -348% of the gross P&L (53% of the absolute contributions); top 10 names: -608%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.19% against -0.70%).
- Against the market: long side -0.52% a year (Sharpe -0.07), short side -0.14% (Sharpe -0.05; positive = its names lagged the market); long share 79%. Raw: long 6.02%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -62% | 0.43% | 0.09 | 0.26 |
| mid | 382% | -2.66% | -0.47 | 0.28 |
| high | -220% | 1.53% | 0.35 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRSP@2016-10-19 | CRSP | 0.682% | -98.1% | 725 |
| CUTR@2004-03-31 | CUTR | 0.592% | -85.1% | 765 |
| CWEI@2004-01-02 |  | 0.551% | -79.1% | 1073 |
| OCN@2004-01-02 | OCN | 0.536% | -77.1% | 905 |
| TERP@2014-07-18 | TERP | 0.523% | -75.2% | 1021 |
| HTWR@2009-02-25 |  | 0.455% | -65.4% | 938 |
| FD@2004-01-02 | M | 0.452% | -65.1% | 1960 |
| FINL@2004-01-02 |  | 0.420% | -60.4% | 1317 |
| TOH@2007-10-08 |  | 0.406% | -58.4% | 1079 |
| ACHC@2011-11-01 | ACHC | -0.392% | 56.3% | 1780 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.13638 | 37.4% | 5.1063% | -73.5% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.11447 | -44.4% | -5.0875% | 73.2% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.06667 | -73.9% | -4.9264% | 70.9% |  |
| 2020-03-12 | BLI@2004-01-02 | BIG | 0.22060 | -21.7% | -4.7921% | 69.0% |  |
| 2020-03-18 | WPXw@2011-12-12 | WPX | 0.13998 | -27.5% | -3.8484% | 55.4% |  |
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.08182 | 35.5% | 2.9078% | -41.9% |  |
| 2015-02-05 | OCN@2004-01-02 | OCN | 0.21107 | 13.6% | 2.8739% | -41.4% |  |
| 2015-02-06 | OCN@2004-01-02 | OCN | 0.20676 | 13.7% | 2.8357% | -40.8% |  |
| 2012-08-01 | DRIV@2004-01-02 | DRIV | 0.13882 | -20.1% | -2.7857% | 40.1% |  |
| 2020-03-16 | BLI@2004-01-02 | BIG | 0.11191 | -24.6% | -2.7523% | 39.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: -66% of the gross P&L (56% of the absolute contributions); top 10 names: 207%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.52% against -0.83%).
- Against the market: long side -1.87% a year (Sharpe -0.26), short side 1.03% (Sharpe 0.43; positive = its names lagged the market); long share 222%. Raw: long 1.73%, short -2.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | -0.34% | -0.08 | 0.09 |
| mid | 135% | -1.12% | -0.28 | 0.09 |
| high | -76% | 0.63% | 0.14 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | -1.067% | 128.5% | 347 |
| VRTU@2007-08-03 |  | -0.535% | 64.4% | 372 |
| CAKE@2004-01-02 | CAKE | 0.527% | -63.5% | 680 |
| WPXw@2011-12-12 |  | -0.489% | 58.9% | 549 |
| DK@2006-05-04 | DK | -0.462% | 55.7% | 680 |
| OXY@2004-01-02 | OXY | -0.374% | 45.0% | 680 |
| BWLD@2004-01-02 |  | 0.363% | -43.7% | 437 |
| PUMP@2017-03-17 | PUMP | 0.319% | -38.4% | 142 |
| CWEI@2004-01-02 | CWEI | 0.319% | -38.4% | 371 |
| SSW@2005-08-09 | ATCO | -0.317% | 38.2% | 680 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.23966 | -44.4% | -10.6515% | 128.5% |  |
| 2017-05-16 | VRTU@2007-08-03 | VRTU | 0.35796 | -15.5% | -5.5572% | 67.0% |  |
| 2020-04-29 | CAKE@2004-01-02 | CAKE | 0.36671 | 14.2% | 5.2093% | -62.8% |  |
| 2020-03-17 | WPXw@2011-12-12 | WPX | 0.32131 | -14.7% | -4.7113% | 56.8% |  |
| 2020-03-16 | OXY@2004-01-02 | OXY | 0.24503 | -15.7% | -3.8490% | 46.4% |  |
| 2015-12-16 | LXU@2004-01-02 | LXU | 0.25591 | 14.6% | 3.7292% | -45.0% |  |
| 2016-07-27 | BWLD@2004-01-02 | BWLD | 0.37137 | 10.0% | 3.7188% | -44.9% |  |
| 2020-03-23 | DK@2006-05-04 | DK | 0.30304 | -11.9% | -3.6172% | 43.6% |  |
| 2016-03-29 | CWEI@2004-01-02 | CWEI | 0.23370 | 13.7% | 3.2076% | -38.7% |  |
| 2012-08-22 | CAS@2004-01-02 | CAS | 0.25261 | 11.5% | 2.8956% | -34.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.22 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **52,922**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
