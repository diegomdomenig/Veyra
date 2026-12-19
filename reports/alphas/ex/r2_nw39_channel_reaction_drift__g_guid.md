# r2_nw39_channel_reaction_drift__g_guid

Single group GUID (guidance): +z[k] of a FOC article in the group with |z[k]| >= 0.5, not an earnings day (ERNX), decayed over rows k+1 .. k+10 (variant a; the sign is the drift); sessions with fewer than 10 live names empty.

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.28** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.16 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.29 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -45% / 28% / -18% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.19 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.00 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.00% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / -0.08% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.01 | -0.20 |
| residual Sharpe after momentum and reversal | 0.16 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.33 |
| rank IC x 100 | 0.01 | -0.02 |
| IC t-stat | 0.19 | -0.41 |
| P&L t-stat, gross, unsmoothed | -0.02 | -0.60 |
| Sharpe, gross, best-net half-life | 0.28 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.28 | **0.16** | 0.17 | 0.01 | 0.09 |
| unsmoothed (h0) | -0.01 | 0.10 | 0.05 | -0.26 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.02 | 0.03 | 0.06 | -0.01 | 0.03 | 0.27 | -0.05 | 0.10 | 0.10 | -0.14 | -0.07 | -0.11 | -0.02 | 0.11 | 0.11 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | -0.01 | -4.93% | 4.73% | 37.6% |
| 2 | -0.56 | -0.08 | -4.15% | 3.31% | 26.3% |
| 5 | -0.45 | -0.06 | -2.68% | 2.06% | 16.4% |
| 10 | -0.43 | -0.10 | -2.06% | 1.33% | 10.6% |
| 20 | -0.24 | 0.05 | -0.90% | 0.85% | 6.8% |
| 40 | -0.10 | 0.19 | -0.29% | 0.58% | 4.6% |
| 60 | -0.00 | 0.28 | -0.00% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.03 | -0.01 | -0.03 | -0.01 | 0.03 | 0.02 | 0.01 | 0.02 | 0.00 | 0.01 | -0.07 | -0.03 | -0.02 | -0.00 | 0.02 | 0.01 | -0.06 | -0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | -0.34 | -0.65 | -1.00 | -2.00 | -0.34 | -0.65 |
| 2013 | 0.18 | 0.74 | 0.32 | 0.34 | -0.82 | 0.74 | 0.32 |
| 2014 | -0.15 | 0.20 | -0.19 | 0.66 | -0.45 | 0.20 | -0.19 |
| 2015 | 0.09 | 0.05 | -0.26 | -0.10 | -0.93 | 0.05 | -0.26 |
| 2016 | -0.01 | -0.06 | -0.34 | -1.54 | -2.23 | -0.06 | -0.34 |
| 2017 | 0.05 | 1.53 | 1.20 | 1.05 | 0.29 | 1.53 | 1.20 |
| 2018 | 0.04 | -0.47 | -0.70 | 0.44 | -0.14 | -0.47 | -0.70 |
| 2019 | -0.08 | 1.63 | 1.33 | -0.49 | -1.40 | 1.63 | 1.33 |
| 2020 | 0.10 | -0.96 | -1.17 | -0.21 | -0.62 | -0.96 | -1.17 |
| 2021 | 0.05 | 1.69 | 1.46 | 1.34 | 0.95 | 1.69 | 1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.28

- Top 1% of name-days: -45% of the gross P&L (28% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.76% against 0.74%).
- Against the market: long side 0.82% a year (Sharpe 0.36), short side -0.08% (Sharpe -0.04; positive = its names lagged the market); long share 110%. Raw: long 8.69%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.04% | -0.02 | 0.23 |
| mid | 101% | 0.74% | 0.39 | 0.31 |
| high | 5% | 0.03% | 0.02 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MXL@2010-03-24 | MXL | 0.277% | 37.6% | 1507 |
| CASA@2017-12-15 | CASA | 0.187% | 25.4% | 218 |
| TRXC@2014-04-15 | TRXC | -0.156% | -21.1% | 21 |
| WFR@2004-01-02 | SUNE | -0.153% | -20.8% | 513 |
| CMCO@2004-01-02 | CMCO | -0.150% | -20.3% | 433 |
| ICHR@2016-12-09 | ICHR | -0.143% | -19.4% | 996 |
| DXCM@2005-04-14 | DXCM | -0.132% | -17.9% | 2262 |
| DXC@2017-04-03 | DXC | 0.129% | 17.5% | 801 |
| ACLS@2004-01-02 | ACLS | 0.115% | 15.7% | 645 |
| AVRO@2018-06-21 | AVRO | -0.110% | -15.0% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.02191 | -48.4% | -1.0614% | -14.4% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.01124 | 91.1% | 1.0240% | 13.9% |  |
| 2018-10-24 | TRXC@2014-04-15 | TRXC | 0.03619 | -22.1% | -0.7982% | -10.9% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.01090 | 64.4% | 0.7013% | 9.5% |  |
| 2020-03-04 | CDLX@2018-02-09 | CDLX | 0.01859 | -36.7% | -0.6825% | -9.3% |  |
| 2020-04-06 | AVRO@2018-06-21 | AVRO | -0.05776 | 10.9% | -0.6285% | -8.5% |  |
| 2016-02-04 | SPSC@2010-04-22 | SPSC | -0.03100 | -20.2% | 0.6275% | 8.5% |  |
| 2020-03-16 | AXNX@2018-10-31 | AXNX | 0.02950 | -21.0% | -0.6207% | -8.4% |  |
| 2018-09-13 | PI@2016-07-21 | PI | -0.01824 | 33.2% | -0.6052% | -8.2% |  |
| 2019-02-22 | CASA@2017-12-15 | CASA | -0.04407 | -13.5% | 0.5932% | 8.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: 2788% of the gross P&L (16% of the absolute contributions); top 10 names: 4611%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.31% against -0.05%).
- Against the market: long side 0.33% a year (Sharpe 0.07), short side -0.38% (Sharpe -0.07; positive = its names lagged the market); long share -656%. Raw: long 2.71%, short -2.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1557% | 0.76% | 0.20 | 0.12 |
| mid | 348% | -0.17% | -0.04 | 0.16 |
| high | 1309% | -0.64% | -0.16 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UAUA@2006-02-02 | UAL | -0.469% | 964.2% | 218 |
| CAMP@2004-01-02 | CAMP | 0.440% | -905.9% | 39 |
| ANF@2004-01-02 | ANF | -0.405% | 832.7% | 98 |
| AMKR@2004-01-02 | AMKR | -0.399% | 821.8% | 5 |
| MNTA@2004-06-22 | MNTA | -0.398% | 818.7% | 24 |
| MMR@2004-01-02 | MMR | -0.357% | 735.0% | 20 |
| FSLR@2006-11-17 | FSLR | -0.345% | 710.4% | 129 |
| CCMP@2004-01-02 | CCMP | -0.304% | 624.6% | 20 |
| PCG@2004-01-02 | PCG | -0.283% | 581.6% | 21 |
| OKE@2004-01-02 | OKE | 0.278% | -572.3% | 21 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.04358 | 87.0% | -3.7916% | 781.0% |  |
| 2016-07-27 | IMA@2004-01-02 | ALR | 0.13211 | -28.6% | -3.7751% | 777.6% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | -0.08161 | 37.5% | -3.0640% | 631.2% |  |
| 2018-01-03 | SCG@2004-01-02 | SCG | -0.12020 | 22.6% | -2.7150% | 559.3% |  |
| 2018-04-23 | MDR@2004-01-02 | MDR | 0.14869 | 15.7% | 2.3349% | -481.0% |  |
| 2020-03-02 | EXTN@2015-11-04 | EXTN | 0.07373 | 29.4% | 2.1686% | -446.7% |  |
| 2016-02-09 | MRD@2014-06-13 | MRD | -0.19539 | -11.1% | 2.1676% | -446.5% |  |
| 2020-03-16 | DXC@2017-04-03 | DXC | 0.07414 | -28.3% | -2.1008% | 432.7% |  |
| 2021-09-22 | MWK@2019-06-12 | ATER | 0.07317 | 28.6% | 2.0937% | -431.3% |  |
| 2020-07-15 | BE@2018-07-25 | BE | -0.05953 | 34.8% | -2.0738% | 427.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.01 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **76,344**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
