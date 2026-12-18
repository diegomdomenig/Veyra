# r2_fs88_line_item_withdrawal__k10

As the main score, withdrawals in 10-Ks only.

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.17 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -918% / 33% / -392% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 2.40 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0025 / -0.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 56% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.11 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.12 | 0.01 |
| residual Sharpe after momentum and reversal | 0.22 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.14 |
| rank IC x 100 | 0.52 | 0.15 |
| IC t-stat | 2.40 | 0.72 |
| P&L t-stat, gross, unsmoothed | 0.39 | 0.03 |
| Sharpe, gross, best-net half-life | 0.13 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.13 | **0.22** | 0.00 | -0.07 | 0.01 |
| unsmoothed (h0) | 0.12 | 0.18 | 0.02 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.00 | 0.07 | -0.01 | -0.04 | -0.03 | 0.02 | 0.14 | 0.12 | -0.01 | -0.02 | -0.08 | -0.12 | -0.08 | 0.03 | 0.06 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.12 | -0.38% | 0.52% | 4.1% |
| 2 | -0.34 | -0.11 | -0.85% | 0.42% | 3.3% |
| 5 | -0.41 | -0.20 | -1.02% | 0.38% | 3.0% |
| 10 | -0.41 | -0.20 | -0.99% | 0.34% | 2.7% |
| 20 | -0.18 | 0.03 | -0.43% | 0.31% | 2.5% |
| 40 | -0.10 | 0.12 | -0.21% | 0.27% | 2.2% |
| 60 | -0.09 | 0.13 | -0.18% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.56 | 0.52 | 0.45 | 0.37 | 0.40 | 0.43 | 0.44 | 0.38 | 0.38 | 0.37 | 0.41 | 0.45 | 0.50 | 0.49 | 0.44 | 0.48 | 0.52 | 0.53 | 0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 2.00 | 0.08 | -0.16 | 0.60 | 0.29 | 0.08 | -0.16 |
| 2015 | -0.25 | 0.54 | 0.26 | 0.11 | -0.20 | 0.54 | 0.26 |
| 2016 | -0.49 | -0.97 | -1.21 | 0.64 | 0.36 | -0.97 | -1.21 |
| 2017 | 0.91 | 1.53 | 1.30 | 1.22 | 0.80 | 1.53 | 1.30 |
| 2018 | 0.48 | -0.71 | -0.98 | -0.96 | -1.29 | -0.71 | -0.98 |
| 2019 | -0.09 | 1.13 | 0.85 | 1.34 | 1.05 | 1.13 | 0.85 |
| 2020 | 1.93 | 0.54 | 0.35 | -0.53 | -0.80 | 0.54 | 0.35 |
| 2021 | 0.24 | -1.23 | -1.50 | -0.58 | -0.94 | -1.23 | -1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.13

- Top 1% of name-days: -918% of the gross P&L (33% of the absolute contributions); top 10 names: -392%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.35% against 0.26%).
- Against the market: long side 0.40% a year (Sharpe 0.39), short side -0.14% (Sharpe -0.06; positive = its names lagged the market); long share 154%. Raw: long 5.70%, short -5.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 265% | 0.70% | 0.52 | 0.22 |
| mid | -76% | -0.20% | -0.14 | 0.25 |
| high | -88% | -0.23% | -0.19 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMI@2004-01-02 | OMI | -0.240% | -91.0% | 1772 |
| SPAR@2004-01-02 | SHYF | -0.153% | -58.1% | 442 |
| OIS@2004-01-02 | OIS | 0.147% | 55.6% | 1537 |
| SGMS@2004-01-02 | SGMS | -0.131% | -49.6% | 1979 |
| HRIw@2016-06-20 | HRI | -0.128% | -48.3% | 1133 |
| BYD@2004-01-02 | BYD | -0.115% | -43.7% | 1979 |
| REGI@2012-01-19 | REGI | -0.112% | -42.4% | 1979 |
| WLP@2004-01-02 | ANTM | -0.105% | -39.7% | 1979 |
| LHCG@2005-06-09 | LHCG | -0.103% | -39.1% | 1538 |
| NTRA@2015-07-02 | NTRA | -0.094% | -35.6% | 838 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00964 | 81.4% | -0.7842% | -29.7% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.01385 | -39.7% | 0.5494% | 20.8% |  |
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.02020 | 25.9% | -0.5226% | -19.8% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | -0.00776 | 65.8% | -0.5106% | -19.4% |  |
| 2020-03-03 | OMER@2009-10-08 | OMER | -0.00872 | 55.4% | -0.4826% | -18.3% |  |
| 2021-03-09 | CLSK@2020-01-24 | CLSK | -0.01869 | 25.8% | -0.4820% | -18.3% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | -0.00987 | 47.3% | -0.4667% | -17.7% |  |
| 2017-05-25 | BCRX@2004-01-02 | BCRX | -0.01438 | 31.2% | -0.4485% | -17.0% |  |
| 2014-10-31 | SGMS@2004-01-02 | SGMS | -0.01945 | 22.2% | -0.4321% | -16.4% |  |
| 2016-11-09 | SCMP@2007-08-02 | SCMP | -0.01299 | 33.0% | -0.4290% | -16.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: -865% of the gross P&L (42% of the absolute contributions); top 10 names: -124%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.33% against 0.29%).
- Against the market: long side 0.94% a year (Sharpe 0.79), short side -0.66% (Sharpe -0.25; positive = its names lagged the market); long share 330%. Raw: long 4.47%, short -4.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 239% | 0.69% | 0.44 | 0.17 |
| mid | -112% | -0.33% | -0.19 | 0.19 |
| high | -27% | -0.08% | -0.05 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CREE@2004-01-02 | WOLF | -0.282% | -97.5% | 1493 |
| ARWR@2004-09-03 | ARWR | 0.178% | 61.5% | 1142 |
| OMI@2004-01-02 | OMI | -0.153% | -52.7% | 1364 |
| MU@2004-01-02 | MU | 0.149% | 51.3% | 1493 |
| GSM@2009-07-30 | GSM | 0.142% | 49.0% | 529 |
| PLCE@2004-01-02 | PLCE | -0.135% | -46.6% | 1493 |
| SGH@2017-05-24 | SGH | -0.132% | -45.6% | 728 |
| AMBA@2012-10-10 | AMBA | -0.129% | -44.4% | 1493 |
| VPRT@2005-09-30 | CMPR | 0.125% | 43.0% | 1493 |
| CMTL@2004-01-02 | CMTL | -0.122% | -42.0% | 1493 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-01 | CMTL@2004-01-02 | CMTL | -0.04816 | 26.1% | -1.2570% | -43.4% |  |
| 2016-01-20 | SYNA@2004-01-02 | SYNA | -0.03913 | 26.6% | -1.0406% | -36.0% |  |
| 2019-01-31 | VPRT@2005-09-30 | CMPR | -0.03608 | -28.3% | 1.0200% | 35.2% |  |
| 2021-09-01 | AMBA@2012-10-10 | AMBA | -0.03670 | 27.4% | -1.0060% | -34.8% |  |
| 2018-11-12 | LITE@2015-08-04 | LITE | -0.02624 | -33.0% | 0.8651% | 29.9% |  |
| 2015-09-30 | SYNA@2004-01-02 | SYNA | -0.03012 | 27.3% | -0.8226% | -28.4% |  |
| 2021-11-08 | TLRY@2018-07-19 | TLRY | -0.04998 | 15.6% | -0.7800% | -27.0% |  |
| 2020-09-14 | TGI@2004-01-02 | TGI | -0.04089 | 18.6% | -0.7611% | -26.3% |  |
| 2017-09-08 | ZUMZ@2005-05-06 | ZUMZ | -0.03112 | 23.5% | -0.7309% | -25.3% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00896 | 81.4% | -0.7291% | -25.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.41 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **49,072**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
