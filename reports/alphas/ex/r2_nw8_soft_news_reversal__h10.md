# r2_nw8_soft_news_reversal__h10

As main, decayed over 10 sessions (variant d).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.07** |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.15 / -0.56 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.10 / -0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -50% / 28% / 253% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.47 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -1.06% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / -0.27% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.07 | -0.11 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | -0.37 | -0.23 |
| residual Sharpe after momentum and reversal | -0.15 | -0.29 |
| Sharpe, gross, returns clipped at ±30% | -0.10 | -0.13 |
| rank IC x 100 | 0.02 | 0.06 |
| IC t-stat | 0.47 | 1.28 |
| P&L t-stat, gross, unsmoothed | -1.35 | -0.86 |
| Sharpe, gross, best-net half-life | -0.09 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 | -0.41 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.07 | **-0.15** | -0.09 | 0.12 | 0.06 |
| unsmoothed (h0) | -0.37 | -0.56 | 0.05 | 0.41 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.10 | -0.01 | -0.05 | -0.01 | 0.09 | -0.16 | -0.13 | -0.04 | -0.15 | 0.06 | 0.11 | 0.08 | 0.09 | -0.02 | 0.08 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.31 | -0.37 | -9.31% | 6.45% | 51.2% |
| 2 | -1.16 | -0.48 | -6.34% | 3.47% | 27.5% |
| 5 | -0.93 | -0.36 | -4.01% | 2.23% | 17.7% |
| 10 | -0.68 | -0.19 | -2.40% | 1.49% | 11.8% |
| 20 | -0.50 | -0.09 | -1.48% | 0.97% | 7.7% |
| 40 | -0.43 | -0.07 | -1.12% | 0.68% | 5.4% |
| 60 | -0.42 | -0.09 | -1.06% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.01 | -0.01 | -0.02 | -0.03 | 0.02 | 0.02 | 0.00 | -0.00 | -0.01 | 0.03 | -0.01 | -0.02 | -0.02 | -0.02 | 0.00 | -0.00 | -0.02 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | -0.19 | -0.54 | -2.04 | -3.06 | -0.02 | -0.34 |
| 2013 | 0.00 | -0.30 | -0.73 | 0.99 | -0.35 | -0.35 | -0.74 |
| 2014 | 0.02 | 0.79 | 0.20 | -2.08 | -3.62 | 1.05 | 0.50 |
| 2015 | 0.07 | -1.05 | -1.45 | -0.52 | -1.55 | -0.97 | -1.36 |
| 2016 | 0.12 | -0.35 | -0.73 | -0.97 | -2.02 | 0.06 | -0.32 |
| 2017 | -0.04 | 0.42 | 0.08 | 0.55 | -0.74 | 0.19 | -0.11 |
| 2018 | 0.00 | -0.36 | -0.75 | -0.76 | -1.80 | -0.59 | -0.95 |
| 2019 | -0.03 | -2.07 | -2.38 | -0.90 | -1.81 | -1.96 | -2.26 |
| 2020 | 0.07 | 0.60 | 0.31 | 1.04 | 0.43 | 0.25 | -0.03 |
| 2021 | 0.05 | 1.52 | 1.17 | -0.25 | -0.95 | 1.32 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.07

- Top 1% of name-days: -50% of the gross P&L (28% of the absolute contributions); top 10 names: 253%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.25% against -0.19%).
- Against the market: long side 0.04% a year (Sharpe 0.01), short side -0.20% (Sharpe -0.08; positive = its names lagged the market); long share -23%. Raw: long 7.88%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | -0.19% | -0.14 | 0.19 |
| mid | -2% | 0.00% | 0.00 | 0.29 |
| high | -3% | 0.01% | 0.00 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BODY@2010-10-15 | BODY | -0.145% | 78.5% | 398 |
| ZM@2019-04-18 | ZM | -0.133% | 72.0% | 442 |
| SPPI@2004-01-02 | SPPI | -0.120% | 64.9% | 1513 |
| NVAX@2004-01-02 | NVAX | 0.120% | -64.8% | 966 |
| CLN@2004-01-02 | CLSN | -0.116% | 62.9% | 12 |
| FSLR@2006-11-17 | FSLR | -0.116% | 62.7% | 2517 |
| AMC@2013-12-18 | AMC | 0.112% | -60.3% | 949 |
| DFNS@2020-03-23 | IRNT | 0.104% | -56.3% | 42 |
| TGTX@2013-05-30 | TGTX | -0.089% | 48.1% | 1063 |
| AVII@2004-01-02 | SRPT | -0.084% | 45.6% | 2227 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.02915 | -48.6% | -1.4155% | 76.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.01426 | -81.2% | -1.1573% | 62.6% | yes |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | -0.02944 | 36.0% | -1.0606% | 57.3% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | 0.04486 | -20.0% | -0.8972% | 48.5% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.03213 | -21.1% | 0.6763% | -36.6% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00918 | 72.7% | 0.6668% | -36.1% |  |
| 2020-02-06 | PRNB@2018-09-14 | PRNB | 0.04607 | 14.2% | 0.6533% | -35.3% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.01156 | -49.5% | -0.5715% | 30.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00429 | 130.4% | 0.5595% | -30.3% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00766 | 72.9% | 0.5583% | -30.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.37

- Top 1% of name-days: 95% of the gross P&L (16% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe -0.45 (return a year -2.92% against -2.61%).
- Against the market: long side -1.55% a year (Sharpe -0.26), short side -1.01% (Sharpe -0.17; positive = its names lagged the market); long share 61%. Raw: long 6.28%, short -8.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | -1.19% | -0.34 | 0.15 |
| mid | -5% | 0.14% | 0.03 | 0.25 |
| high | 60% | -1.56% | -0.33 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 | AIMT | 0.462% | -17.7% | 85 |
| BLUE@2013-06-19 | BLUE | -0.440% | 16.8% | 220 |
| EPZM@2013-05-31 | EPZM | -0.390% | 14.9% | 131 |
| QSC@2004-01-02 | QCOR | -0.307% | 11.8% | 166 |
| CYRX@2015-07-24 | CYRX | -0.304% | 11.6% | 40 |
| GME@2004-01-02 | GME | 0.287% | -11.0% | 142 |
| RIMM@2004-01-02 | BB | -0.280% | 10.7% | 440 |
| ESPR@2013-06-26 | ESPR | -0.277% | 10.6% | 110 |
| TTWO@2004-01-02 | TTWO | 0.271% | -10.4% | 351 |
| AMD@2004-01-02 | AMD | -0.262% | 10.0% | 516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.02417 | 171.6% | 4.1479% | -15.9% |  |
| 2012-09-24 | QSC@2004-01-02 | QCOR | 0.06991 | -36.7% | -2.5640% | 9.8% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.04114 | 62.1% | -2.5550% | 9.8% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.05002 | -49.5% | -2.4743% | 9.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.02534 | 95.2% | -2.4128% | 9.2% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.02486 | 92.6% | 2.3024% | -8.8% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | -0.07032 | 27.9% | -1.9650% | 7.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.01982 | 96.0% | 1.9022% | -7.3% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.03535 | 53.0% | 1.8728% | -7.2% |  |
| 2016-03-01 | PTCT@2013-06-20 | PTCT | 0.05926 | -30.5% | -1.8045% | 6.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | -0.02 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **63,793**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
