# r2_nw7_large_move_no_news_reversal__ctrl_news

Contrast: minus z[k] where |z[k]| >= 2.5 and k had a non-LIST article (the thesis says these revert less), decayed over k+1 .. k+10.

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.02 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.19 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 256% / 30% / 71% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.47 |
| IC t-stat (Newey-West, 10 lags) | -1.26 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.22 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.59 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -1.20 |
| annual return, net of 5 bps | -1.01% |
| daily turnover | 6.6% |
| cost-model cost a year | 2.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -0.34% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.07 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.07 | -0.12 |
| residual Sharpe after momentum and reversal | 0.02 | -0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.07 |
| rank IC x 100 | -0.08 | -0.14 |
| IC t-stat | -1.26 | -2.11 |
| P&L t-stat, gross, unsmoothed | 0.22 | -0.37 |
| Sharpe, gross, best-net half-life | 0.04 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 | -0.46 |
| best-net half-life | 20 | 20 |
| style R² | 0.40 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.20 | **0.02** | -0.17 | 0.28 | 0.21 |
| unsmoothed (h0) | 0.07 | -0.28 | -0.12 | 0.62 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.29 | -0.04 | -0.08 | 0.03 | 0.19 | -0.48 | -0.22 | -0.11 | -0.23 | 0.23 | 0.26 | 0.19 | 0.19 | -0.11 | 0.40 | -1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | 0.07 | -5.79% | 5.92% | 47.0% |
| 2 | -0.74 | 0.17 | -2.82% | 3.23% | 25.7% |
| 5 | -0.59 | 0.20 | -1.68% | 2.02% | 16.0% |
| 10 | -0.50 | 0.17 | -1.14% | 1.29% | 10.2% |
| 20 | -0.50 | 0.04 | -1.01% | 0.83% | 6.6% |
| 40 | -0.57 | -0.15 | -1.15% | 0.60% | 4.8% |
| 60 | -0.59 | -0.22 | -1.24% | 0.52% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.09 | -0.08 | -0.06 | -0.05 | -0.04 | -0.06 | -0.03 | -0.10 | -0.10 | -0.06 | -0.01 | 0.00 | 0.01 | 0.01 | 0.01 | 0.02 | 0.05 | 0.04 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.52 | -0.55 | 0.62 | -1.08 | 0.52 | -0.12 |
| 2013 | -0.11 | -1.96 | -3.18 | -2.20 | -4.03 | -1.18 | -1.94 |
| 2014 | -0.27 | -0.54 | -1.57 | -2.19 | -3.90 | -0.34 | -1.00 |
| 2015 | -0.38 | -0.86 | -1.88 | -0.27 | -1.72 | -0.85 | -1.48 |
| 2016 | 0.14 | -0.35 | -1.25 | -0.24 | -1.64 | 0.65 | 0.03 |
| 2017 | -0.08 | -0.80 | -1.88 | -0.35 | -1.89 | -1.39 | -2.03 |
| 2018 | 0.34 | 0.36 | -0.56 | 1.47 | -0.21 | -0.27 | -0.88 |
| 2019 | -0.13 | 0.06 | -0.84 | 0.12 | -1.18 | 0.12 | -0.46 |
| 2020 | -0.00 | 1.41 | 0.97 | 0.60 | -0.13 | 1.42 | 1.11 |
| 2021 | -0.31 | 1.57 | 0.91 | 1.28 | 0.36 | -0.10 | -0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.20

- Top 1% of name-days: 256% of the gross P&L (30% of the absolute contributions); top 10 names: 71%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.54% against 0.58%).
- Against the market: long side 0.61% a year (Sharpe 0.25), short side -0.03% (Sharpe -0.01; positive = its names lagged the market); long share 105%. Raw: long 8.49%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.10% | 0.07 | 0.30 |
| mid | -3% | -0.02% | -0.01 | 0.34 |
| high | 85% | 0.50% | 0.30 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARCT@2017-11-16 | ARCT | 0.164% | 28.1% | 287 |
| GME@2004-01-02 | GME | -0.108% | -18.5% | 2184 |
| CCXI@2012-02-08 | CCXI | 0.097% | 16.7% | 294 |
| MNTA@2004-06-22 |  | 0.092% | 15.7% | 2224 |
| HRTX@2014-01-23 | HRTX | 0.091% | 15.6% | 1579 |
| ITCI@2014-01-31 | ITCI | 0.090% | 15.5% | 1584 |
| SYNA@2004-01-02 | SYNA | -0.085% | -14.5% | 2517 |
| MSTR@2004-01-02 | MSTR | 0.082% | 14.0% | 2517 |
| PLUG@2004-01-02 | PLUG | -0.081% | -13.9% | 400 |
| HAQ.U@2005-07-29 | ALT | 0.073% | 12.5% | 286 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-07 | ARCT@2017-11-16 | ARCT | 0.03043 | 35.6% | 1.0848% | 18.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00793 | 96.0% | 0.7614% | 13.1% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.01465 | -49.5% | -0.7248% | -12.4% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | -0.01753 | -38.1% | 0.6672% | 11.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00401 | 134.8% | -0.5402% | -9.3% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.01015 | 51.7% | 0.5247% | 9.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00700 | 74.6% | 0.5222% | 9.0% |  |
| 2014-06-24 | VRTX@2004-01-02 | VRTX | 0.01054 | 40.4% | 0.4259% | 7.3% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | 0.02020 | -21.1% | -0.4253% | -7.3% |  |
| 2020-01-07 | APA@2004-01-02 | APA | -0.01523 | 26.8% | -0.4082% | -7.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: 319% of the gross P&L (17% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.03% against 0.37%).
- Against the market: long side -0.04% a year (Sharpe -0.01), short side 0.42% (Sharpe 0.11; positive = its names lagged the market); long share -11%. Raw: long 8.07%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 391% | 1.46% | 0.57 | 0.29 |
| mid | 64% | 0.24% | 0.08 | 0.33 |
| high | -355% | -1.33% | -0.46 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARCT@2017-11-16 | ARCT | 0.397% | 106.3% | 46 |
| RETA@2016-05-26 | RETA | -0.339% | -90.8% | 113 |
| HRTX@2014-01-23 | HRTX | 0.335% | 89.7% | 213 |
| OSTK@2004-01-02 | OSTK | -0.200% | -53.6% | 298 |
| ITCI@2014-01-31 | ITCI | 0.175% | 46.7% | 154 |
| CYRX@2015-07-24 | CYRX | -0.174% | -46.6% | 62 |
| MNTA@2004-06-22 | MNTA | 0.164% | 43.7% | 276 |
| GBT@2015-08-12 | GBT | 0.160% | 42.8% | 198 |
| RIMM@2004-01-02 | BB | -0.157% | -42.0% | 469 |
| APA@2004-01-02 | APA | -0.149% | -39.9% | 318 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-07 | ARCT@2017-11-16 | ARCT | 0.07815 | 35.6% | 2.7861% | 74.6% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.02348 | 73.9% | -1.7339% | -46.4% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.02677 | 57.0% | -1.5257% | -40.9% |  |
| 2020-01-07 | APA@2004-01-02 | APA | -0.04856 | 26.8% | -1.3012% | -34.9% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | -0.04623 | 27.9% | -1.2918% | -34.6% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | -0.02902 | -38.1% | 1.1042% | 29.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.01089 | 99.8% | 1.0864% | 29.1% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | -0.03776 | -28.7% | 1.0853% | 29.1% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | -0.02641 | -38.4% | 1.0140% | 27.2% |  |
| 2021-04-07 | FGEN@2014-11-14 | FGEN | -0.02345 | -43.0% | 1.0088% | 27.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.11 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **52,460**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
