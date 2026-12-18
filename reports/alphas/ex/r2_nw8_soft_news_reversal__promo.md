# r2_nw8_soft_news_reversal__promo

As main where every non-LIST article of k carries a promotional channel (trading ideas, long ideas, penny stocks, small cap, options; variant b).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.25** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.23 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.09 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 126% / 21% / 130% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -0.27 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0042 / -0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.05 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 1.1% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.26% / 1.17% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.29 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | -0.02 | 0.29 |
| residual Sharpe after momentum and reversal | 0.23 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | 0.29 |
| rank IC x 100 | -0.06 | -0.00 |
| IC t-stat | -0.27 | -0.01 |
| P&L t-stat, gross, unsmoothed | -0.05 | 1.08 |
| Sharpe, gross, best-net half-life | 0.25 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.24 |
| best-net half-life | 40 | 40 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.25 | **0.23** | -0.03 | 0.04 | 0.00 |
| unsmoothed (h0) | -0.02 | -0.06 | -0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | -0.00 | 0.02 | -0.02 | 0.01 | -0.04 | -0.03 | -0.02 | -0.01 | 0.02 | 0.03 | 0.03 | 0.04 | 0.04 | 0.01 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | -0.02 | -0.34% | 0.31% | 2.5% |
| 2 | 0.11 | 0.25 | 0.18% | 0.23% | 1.8% |
| 5 | -0.02 | 0.10 | -0.03% | 0.18% | 1.4% |
| 10 | 0.11 | 0.16 | 0.35% | 0.14% | 1.1% |
| 20 | 0.16 | 0.20 | 0.53% | 0.13% | 1.0% |
| 40 | 0.20 | 0.25 | 0.72% | 0.14% | 1.1% |
| 60 | -0.01 | 0.05 | -0.03% | 0.16% | 1.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.10 | 0.07 | 0.42 | -0.33 | -0.47 | -0.53 | 0.01 | 0.06 | 0.37 | 0.14 | -0.25 | -0.11 | -0.66 | -0.08 | 0.24 | -0.14 | 0.16 | -0.11 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.44 | 0.66 | 0.58 | -0.73 | -1.08 | 0.66 | 0.58 |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.66 | 0.88 | 0.83 | 1.31 | 0.83 | 0.88 | 0.83 |
| 2015 | -1.49 | -0.63 | -0.76 | -0.93 | -1.17 | -0.63 | -0.76 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2019 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2020 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2021 | -0.49 | -0.13 | -0.28 | -0.91 | -1.23 | -0.13 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.25

- Top 1% of name-days: 126% of the gross P&L (21% of the absolute contributions); top 10 names: 130%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.25% against 0.90%).
- Against the market: long side -0.26% a year (Sharpe -0.11), short side 1.17% (Sharpe 0.34; positive = its names lagged the market); long share -29%. Raw: long 0.98%, short -0.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -41% | -0.37% | -0.47 | 0.02 |
| mid | -11% | -0.10% | -0.06 | 0.05 |
| high | 152% | 1.37% | 0.41 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.903% | 100.1% | 36 |
| QSC@2004-01-02 | QCOR | 0.244% | 27.1% | 88 |
| DISH@2004-01-02 | DISH | 0.176% | 19.5% | 82 |
| LOAK@2020-05-28 | DNMR | -0.163% | -18.1% | 74 |
| SLW@2005-07-06 | SLW | 0.161% | 17.8% | 210 |
| FTNT@2009-11-18 | FTNT | -0.160% | -17.7% | 115 |
| ANET@2014-06-06 | ANET | 0.139% | 15.4% | 91 |
| CRK@2004-01-02 | CRK | -0.121% | -13.4% | 56 |
| HEES@2006-01-31 | HEES | -0.114% | -12.6% | 162 |
| AMHC@2004-01-02 | HWAY | 0.110% | 12.1% | 84 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.07921 | -92.8% | 7.3476% | 81.6% | yes |
| 2012-09-19 | QSC@2004-01-02 | QCOR | -0.05870 | -47.8% | 2.8083% | 31.2% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.04820 | 51.2% | -2.4704% | -27.4% |  |
| 2012-07-10 | QSC@2004-01-02 | QCOR | -0.08432 | -21.8% | 1.8388% | 20.4% |  |
| 2012-09-24 | QSC@2004-01-02 | QCOR | -0.04440 | -36.7% | 1.6284% | 18.1% |  |
| 2021-11-01 | LOAK@2020-05-28 | DNMR | 0.07698 | 20.4% | 1.5698% | 17.4% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.02794 | -55.0% | 1.5367% | 17.1% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.02592 | -51.9% | 1.3441% | 14.9% |  |
| 2012-07-09 | QSC@2004-01-02 | QCOR | -0.08519 | 14.8% | -1.2567% | -13.9% |  |
| 2021-11-04 | DISH@2004-01-02 | DISH | -0.07500 | -13.9% | 1.0461% | 11.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: -1555% of the gross P&L (11% of the absolute contributions); top 10 names: -220%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.03% against -0.03%).
- Against the market: long side -0.17% a year (Sharpe -0.13), short side 0.15% (Sharpe 0.11; positive = its names lagged the market); long share 1041%. Raw: long 0.30%, short -0.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 906% | -0.23% | -0.36 | 0.00 |
| mid | -1266% | 0.32% | 0.35 | 0.00 |
| high | 460% | -0.12% | -0.12 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VUZI@2015-01-28 | VUZI | -0.160% | 625.1% | 2 |
| PDLI@2004-01-02 | PDLI | 0.150% | -586.8% | 1 |
| SN@2011-12-14 | SN | 0.131% | -511.3% | 7 |
| RIMM@2004-01-02 | BBRY | 0.090% | -350.4% | 6 |
| NXPI@2010-08-06 | NXPI | -0.086% | 335.1% | 7 |
| SPAQ@2018-10-02 | FSR | 0.086% | -334.1% | 5 |
| VIA.B@2004-01-02 | VIAC | 0.083% | -322.8% | 1 |
| VNDA@2006-04-12 | VNDA | -0.082% | 320.9% | 3 |
| FTNT@2009-11-18 | FTNT | -0.078% | 304.1% | 7 |
| PYPL@2015-07-20 | PYPL | -0.077% | 300.1% | 9 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-03-16 | VUZI@2015-01-28 | VUZI | 0.10800 | -14.8% | -1.5943% | 623.1% |  |
| 2014-09-17 | PDLI@2004-01-02 | PDLI | -0.12385 | -12.1% | 1.5016% | -586.8% |  |
| 2021-12-03 | SPAQ@2018-10-02 | FSR | -0.11655 | -7.2% | 0.8409% | -328.6% |  |
| 2014-12-26 | SN@2011-12-14 | SN | -0.16190 | -5.1% | 0.8332% | -325.6% |  |
| 2014-12-24 | SN@2011-12-14 | SN | -0.12372 | -6.7% | 0.8271% | -323.3% |  |
| 2021-03-24 | VIA.B@2004-01-02 | VIAC | -0.03564 | -23.2% | 0.8260% | -322.8% |  |
| 2021-03-09 | SQ@2015-11-19 | SQ | 0.06561 | 11.5% | 0.7547% | -295.0% |  |
| 2021-03-09 | AYX@2017-03-24 | AYX | 0.08737 | 8.4% | 0.7340% | -286.9% |  |
| 2014-10-16 | VNDA@2006-04-12 | VNDA | -0.08946 | 8.1% | -0.7235% | 282.7% |  |
| 2014-10-07 | HEES@2006-01-31 | HEES | 0.15880 | -4.5% | -0.7205% | 281.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.16 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **63,695**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
