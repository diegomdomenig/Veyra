# r2_nw39_channel_reaction_drift__1530

[1530] composite entered on the news day: FOC group article known by 15:30 of t, |z1530| >= 0.5; sign_g z1530[t] at row t, then sign_g z[t] decayed over t+1 .. t+9.

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.35 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.49 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 0% / 24% / -31% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.09 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.32% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.45 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.19 | 0.32 |
| residual Sharpe after momentum and reversal | 0.35 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.51 |
| rank IC x 100 | 0.00 | 0.06 |
| IC t-stat | 0.09 | 1.38 |
| P&L t-stat, gross, unsmoothed | 0.64 | 0.99 |
| Sharpe, gross, best-net half-life | 0.43 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.35** | 0.18 | -0.03 | 0.11 |
| unsmoothed (h0) | 0.19 | 0.36 | 0.07 | -0.38 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.02 | 0.14 | 0.02 | -0.05 | 0.05 | 0.33 | 0.02 | 0.14 | 0.03 | -0.14 | -0.13 | -0.19 | -0.08 | 0.15 | 0.14 | -0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.19 | -4.97% | 5.98% | 47.4% |
| 2 | -0.62 | 0.12 | -2.98% | 3.31% | 26.3% |
| 5 | -0.53 | 0.10 | -2.02% | 2.16% | 17.1% |
| 10 | -0.43 | 0.12 | -1.33% | 1.45% | 11.5% |
| 20 | -0.24 | 0.21 | -0.63% | 0.95% | 7.5% |
| 40 | 0.01 | 0.39 | 0.03% | 0.66% | 5.3% |
| 60 | 0.09 | 0.43 | 0.22% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.07 | 0.05 | 0.09 | 0.09 | 0.05 | 0.05 | 0.10 | 0.05 | 0.04 | 0.10 | 0.07 | 0.05 | 0.05 | 0.10 | 0.10 | 0.06 | 0.07 | 0.07 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.16 | 0.76 | -0.41 | -1.58 | 1.16 | 0.76 |
| 2013 | 0.19 | 1.18 | 0.75 | 2.15 | 0.80 | 1.18 | 0.75 |
| 2014 | 0.03 | -0.89 | -1.25 | -1.17 | -2.69 | -0.89 | -1.25 |
| 2015 | 0.05 | -0.12 | -0.46 | 0.32 | -0.75 | -0.12 | -0.46 |
| 2016 | -0.01 | -1.35 | -1.82 | -0.65 | -1.59 | -1.35 | -1.82 |
| 2017 | 0.11 | 3.06 | 2.75 | 0.86 | -0.36 | 3.06 | 2.75 |
| 2018 | -0.19 | 0.14 | -0.22 | -1.50 | -2.56 | 0.14 | -0.22 |
| 2019 | -0.06 | 1.79 | 1.41 | 0.66 | -0.22 | 1.79 | 1.41 |
| 2020 | 0.24 | 0.12 | -0.17 | 0.77 | 0.06 | 0.12 | -0.17 |
| 2021 | -0.31 | -0.33 | -0.58 | 0.55 | -0.13 | -0.33 | -0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: 0% of the gross P&L (24% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.11% against 1.04%).
- Against the market: long side 0.69% a year (Sharpe 0.24), short side 0.32% (Sharpe 0.13; positive = its names lagged the market); long share 68%. Raw: long 8.57%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.59% | 0.47 | 0.25 |
| mid | 56% | 0.58% | 0.38 | 0.32 |
| high | -13% | -0.14% | -0.10 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.176% | -17.0% | 1848 |
| MOXC@2016-11-15 | MOXC | -0.160% | -15.5% | 85 |
| IMMU@2004-01-02 |  | 0.141% | 13.6% | 910 |
| ITCI@2014-01-31 | ITCI | -0.115% | -11.1% | 1594 |
| TSLA@2010-06-29 | TSLA | -0.113% | -10.9% | 2517 |
| NTLA@2016-05-06 | NTLA | 0.103% | 9.9% | 1048 |
| X@2004-01-02 | X | -0.093% | -9.0% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.092% | -8.8% | 946 |
| PRTA@2012-12-21 | PRTA | 0.091% | 8.8% | 1894 |
| DVAX@2004-02-19 | DVAX | 0.090% | 8.7% | 896 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00498 | 295.4% | -1.4708% | -14.2% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | 0.03069 | 27.4% | 0.8406% | 8.1% |  |
| 2017-11-02 | NTLA@2016-05-06 | NTLA | -0.04519 | -17.6% | 0.7931% | 7.7% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | 0.02079 | -35.6% | -0.7408% | -7.2% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.01070 | 64.4% | 0.6884% | 6.7% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00690 | 86.9% | -0.5991% | -5.8% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | 0.04598 | 11.2% | 0.5139% | 5.0% |  |
| 2021-08-03 | MOXC@2016-11-15 | MOXC | 0.02072 | -24.7% | -0.5123% | -5.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00417 | 103.9% | 0.4337% | 4.2% |  |
| 2021-01-27 | SRNE@2013-10-25 | SRNE | 0.00937 | 46.2% | 0.4324% | 4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: -78% of the gross P&L (17% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 1.15% against 1.26%).
- Against the market: long side -1.30% a year (Sharpe -0.25), short side 2.53% (Sharpe 0.47; positive = its names lagged the market); long share -106%. Raw: long 6.59%, short -5.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 199% | 2.50% | 0.68 | 0.21 |
| mid | 70% | 0.88% | 0.21 | 0.29 |
| high | -170% | -2.13% | -0.58 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.704% | 56.1% | 106 |
| AVII@2004-01-02 | SRPT | -0.610% | -48.6% | 752 |
| GME@2004-01-02 | GME | -0.523% | -41.7% | 166 |
| CCXI@2012-02-08 | CCXI | 0.411% | 32.7% | 59 |
| MNK@2013-07-01 | MNK | 0.310% | 24.7% | 394 |
| TSLA@2010-06-29 | TSLA | 0.255% | 20.3% | 1900 |
| LCI@2004-01-02 | LCI | 0.225% | 17.9% | 475 |
| SGMS@2004-01-02 | SGMS | 0.219% | 17.4% | 500 |
| MMR@2004-01-02 | MMR | -0.213% | -16.9% | 46 |
| HRTX@2014-01-23 | HRTX | -0.206% | -16.4% | 346 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.03359 | 87.0% | -2.9221% | -23.3% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.04687 | 57.0% | 2.6712% | 21.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.03391 | 73.9% | -2.5044% | -20.0% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.03368 | 72.0% | 2.4260% | 19.4% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.03366 | 68.1% | 2.2911% | 18.3% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.04100 | -49.7% | 2.0369% | 16.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.02050 | 96.0% | 1.9675% | 15.7% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.03064 | -61.9% | 1.8982% | 15.1% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | -0.03429 | -49.6% | 1.7017% | 13.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.01259 | 134.8% | -1.6980% | -13.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.05 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **77,086**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
