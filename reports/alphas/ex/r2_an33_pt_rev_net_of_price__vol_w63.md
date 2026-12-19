# r2_an33_pt_rev_net_of_price__vol_w63

As vol over the last 63 sessions.

Family AN, catalogue idea AN33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.87 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.86 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 110% / 30% / 69% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.15 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 2.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.56 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.81% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.70% / 1.11% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.88 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.88 |
| residual Sharpe after momentum and reversal | 0.87 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.90 |
| rank IC x 100 | 0.10 | 0.08 |
| IC t-stat | 2.15 | 1.52 |
| P&L t-stat, gross, unsmoothed | 2.56 | 2.66 |
| Sharpe, gross, best-net half-life | 0.87 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.60 |
| best-net half-life | 5 | 10 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.87 | **0.87** | -0.04 | 0.04 | 0.00 |
| unsmoothed (h0) | 0.74 | 0.71 | -0.04 | 0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.10 | 0.03 | 0.02 | -0.02 | -0.00 | -0.03 | -0.05 | -0.01 | -0.08 | -0.01 | 0.06 | 0.03 | 0.02 | -0.04 | 0.02 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.33 | 0.74 | 1.18% | 1.25% | 9.9% |
| 2 | 0.50 | 0.84 | 1.76% | 0.91% | 7.2% |
| 5 | 0.56 | 0.87 | 1.81% | 0.76% | 6.0% |
| 10 | 0.54 | 0.85 | 1.55% | 0.64% | 5.1% |
| 20 | 0.45 | 0.77 | 1.08% | 0.53% | 4.2% |
| 40 | 0.37 | 0.69 | 0.77% | 0.43% | 3.4% |
| 60 | 0.28 | 0.61 | 0.54% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.08 | 0.09 | 0.07 | 0.07 | 0.06 | 0.07 | 0.06 | 0.03 | 0.03 | 0.02 | 0.02 | -0.01 | 0.01 | 0.03 | 0.03 | 0.04 | 0.03 | 0.03 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.70 | 0.28 | 0.85 | 0.26 | 0.70 | 0.28 |
| 2013 | 0.13 | -0.88 | -1.63 | -0.45 | -1.56 | -0.88 | -1.63 |
| 2014 | -0.06 | 0.14 | -0.37 | 0.86 | 0.18 | 0.14 | -0.37 |
| 2015 | 0.28 | 0.88 | 0.49 | 1.15 | 0.66 | 0.88 | 0.49 |
| 2016 | -0.02 | 0.08 | -0.29 | -0.06 | -0.57 | 0.08 | -0.29 |
| 2017 | 0.21 | 2.11 | 1.95 | 1.03 | 0.80 | 2.11 | 1.95 |
| 2018 | 0.07 | 2.09 | 1.75 | 1.58 | 1.04 | 2.09 | 1.75 |
| 2019 | 0.17 | 0.01 | -0.52 | 0.30 | -0.44 | 0.01 | -0.52 |
| 2020 | -0.03 | 0.09 | -0.37 | 1.04 | 0.44 | 0.09 | -0.37 |
| 2021 | 0.19 | 1.40 | 0.84 | 1.85 | 1.08 | 1.40 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.87

- Top 1% of name-days: 110% of the gross P&L (30% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 2.39% against 2.82%).
- Against the market: long side 1.70% a year (Sharpe 0.56), short side 1.11% (Sharpe 0.46; positive = its names lagged the market); long share 61%. Raw: long 9.58%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.75% | 0.40 | 0.15 |
| mid | 18% | 0.52% | 0.28 | 0.29 |
| high | 55% | 1.55% | 0.59 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | 0.729% | 25.9% | 2517 |
| NKTR@2004-01-02 | NKTR | 0.477% | 17.0% | 2226 |
| ZYNE@2015-08-05 | ZYNE | 0.303% | 10.8% | 444 |
| FOSL@2004-01-02 | FOSL | 0.193% | 6.9% | 1841 |
| SM@2004-01-02 | SM | -0.173% | -6.1% | 2307 |
| BLUE@2013-06-19 | BLUE | 0.145% | 5.1% | 1765 |
| GM@2010-11-18 | GM | 0.135% | 4.8% | 2517 |
| SOLR@2008-07-24 |  | 0.129% | 4.6% | 422 |
| AVII@2004-01-02 | SRPT | -0.118% | -4.2% | 2318 |
| BAS@2005-12-09 | BAS | 0.114% | 4.0% | 1336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.10661 | 51.7% | 5.5123% | 19.6% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.04284 | 52.5% | 2.2494% | 8.0% |  |
| 2017-10-27 | LJPC@2004-01-02 | LJPC | -0.17645 | 7.4% | -1.3097% | -4.7% |  |
| 2017-08-09 | OMER@2009-10-08 | OMER | -0.08595 | 14.6% | -1.2584% | -4.5% |  |
| 2017-11-02 | ALNY@2004-05-28 | ALNY | 0.09534 | 10.3% | 0.9842% | 3.5% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.01947 | 50.0% | -0.9742% | -3.5% |  |
| 2018-01-09 | NKTR@2004-01-02 | NKTR | 0.04964 | 18.5% | 0.9192% | 3.3% |  |
| 2017-09-22 | LJPC@2004-01-02 | LJPC | -0.15604 | 5.8% | -0.9098% | -3.2% |  |
| 2017-09-20 | LJPC@2004-01-02 | LJPC | -0.18307 | 4.8% | -0.8765% | -3.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00928 | 87.7% | 0.8138% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: 84% of the gross P&L (20% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 2.28% against 2.68%).
- Against the market: long side 1.89% a year (Sharpe 0.54), short side 0.79% (Sharpe 0.30; positive = its names lagged the market); long share 71%. Raw: long 9.49%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.21% | -0.12 | 0.15 |
| mid | 15% | 0.40% | 0.18 | 0.29 |
| high | 93% | 2.49% | 0.78 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | 0.882% | 32.9% | 1509 |
| NKTR@2004-01-02 | NKTR | 0.559% | 20.9% | 882 |
| MTH@2004-01-02 | MTH | -0.376% | -14.0% | 986 |
| LJPC@2004-01-02 | LJPC | -0.309% | -11.5% | 48 |
| ZYNE@2015-08-05 | ZYNE | 0.237% | 8.9% | 175 |
| OMER@2009-10-08 | OMER | -0.221% | -8.3% | 318 |
| TOL@2004-01-02 | TOL | 0.209% | 7.8% | 454 |
| SNI@2008-07-01 | SNI | 0.169% | 6.3% | 611 |
| FOSL@2004-01-02 | FOSL | 0.151% | 5.6% | 472 |
| VSI@2009-10-28 | VSI | -0.135% | -5.0% | 527 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.14623 | 51.7% | 7.5609% | 28.3% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | 0.10871 | 21.2% | 2.3059% | 8.6% |  |
| 2017-08-09 | OMER@2009-10-08 | OMER | -0.14306 | 14.6% | -2.0945% | -7.8% |  |
| 2017-10-27 | LJPC@2004-01-02 | LJPC | -0.19839 | 7.4% | -1.4725% | -5.5% |  |
| 2017-11-02 | BKHM@2004-09-20 | OCLR | 0.04851 | -25.7% | -1.2461% | -4.7% |  |
| 2017-08-09 | VSI@2009-10-28 | VSI | 0.02785 | -36.5% | -1.0155% | -3.8% |  |
| 2017-11-02 | ALNY@2004-05-28 | ALNY | 0.09521 | 10.3% | 0.9829% | 3.7% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.01922 | 50.0% | -0.9617% | -3.6% |  |
| 2018-01-09 | NKTR@2004-01-02 | NKTR | 0.05143 | 18.5% | 0.9525% | 3.6% |  |
| 2017-07-28 | DRQ@2004-01-02 | DRQ | 0.08001 | -11.7% | -0.9340% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.04 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **91,891**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
