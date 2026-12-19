# r2_nw39_channel_reaction_drift

Composite with the catalogue's fixed signs: for each FOC (one-ticker) non-LIST article of session k in a channel group with |z[k]| >= 0.5, +z[k] for legal, management, contracts, fda, guidance (not earnings days) and offerings/financing, -z[k] for rumours and short-seller items, decayed over rows k+1 .. k+10; signed group scores summed (variant b).

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.37** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.26 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.40 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -21% / 24% / -13% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.57 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 2.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | 0.05% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 0.32% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.41 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.02 | 0.08 |
| residual Sharpe after momentum and reversal | 0.26 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.46 |
| rank IC x 100 | 0.07 | 0.09 |
| IC t-stat | 1.57 | 1.87 |
| P&L t-stat, gross, unsmoothed | -0.07 | 0.23 |
| Sharpe, gross, best-net half-life | 0.37 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.37 | **0.26** | 0.18 | -0.00 | 0.12 |
| unsmoothed (h0) | -0.02 | 0.12 | 0.08 | -0.33 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.02 | 0.15 | -0.02 | -0.03 | 0.07 | 0.34 | -0.00 | 0.13 | 0.03 | -0.16 | -0.13 | -0.18 | -0.09 | 0.15 | 0.15 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.09 | -0.02 | -6.26% | 5.88% | 46.6% |
| 2 | -0.86 | -0.09 | -3.96% | 3.30% | 26.2% |
| 5 | -0.73 | -0.07 | -2.66% | 2.16% | 17.1% |
| 10 | -0.57 | -0.01 | -1.72% | 1.45% | 11.5% |
| 20 | -0.33 | 0.12 | -0.88% | 0.95% | 7.6% |
| 40 | -0.06 | 0.32 | -0.15% | 0.67% | 5.3% |
| 60 | 0.02 | 0.37 | 0.05% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.05 | 0.10 | 0.06 | 0.08 | 0.05 | 0.07 | 0.07 | 0.04 | 0.11 | 0.05 | 0.06 | 0.05 | 0.09 | 0.07 | 0.07 | 0.08 | 0.10 | 0.13 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 1.22 | 0.79 | -0.49 | -1.86 | 1.22 | 0.79 |
| 2013 | 0.18 | 0.85 | 0.39 | 0.69 | -0.79 | 0.85 | 0.39 |
| 2014 | 0.13 | -0.66 | -1.03 | -0.43 | -2.25 | -0.66 | -1.03 |
| 2015 | 0.05 | -0.02 | -0.39 | -0.85 | -2.06 | -0.02 | -0.39 |
| 2016 | 0.20 | -1.45 | -1.92 | -0.16 | -1.26 | -1.45 | -1.92 |
| 2017 | 0.18 | 3.09 | 2.72 | 0.72 | -0.45 | 3.09 | 2.72 |
| 2018 | -0.31 | -0.23 | -0.58 | -1.83 | -2.88 | -0.23 | -0.58 |
| 2019 | 0.09 | 1.35 | 0.99 | 0.02 | -0.91 | 1.35 | 0.99 |
| 2020 | 0.30 | -0.01 | -0.28 | 1.34 | 0.56 | -0.01 | -0.28 |
| 2021 | -0.20 | -0.00 | -0.28 | 0.10 | -0.72 | -0.00 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.37

- Top 1% of name-days: -21% of the gross P&L (24% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.91% against 0.88%).
- Against the market: long side 0.53% a year (Sharpe 0.19), short side 0.32% (Sharpe 0.13; positive = its names lagged the market); long share 62%. Raw: long 8.41%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.42% | 0.34 | 0.25 |
| mid | 71% | 0.62% | 0.41 | 0.32 |
| high | -18% | -0.16% | -0.12 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.166% | -18.9% | 1847 |
| MOXC@2016-11-15 | MOXC | -0.147% | -16.8% | 85 |
| IMMU@2004-01-02 |  | 0.136% | 15.5% | 926 |
| TSLA@2010-06-29 | TSLA | -0.121% | -13.7% | 2517 |
| BYND@2019-05-02 | BYND | 0.109% | 12.5% | 421 |
| NVAX@2004-01-02 | NVAX | -0.105% | -11.9% | 945 |
| IPOC@2020-06-12 | CLOV | 0.098% | 11.1% | 128 |
| X@2004-01-02 | X | -0.098% | -11.1% | 2517 |
| DVAX@2004-02-19 | DVAX | 0.091% | 10.3% | 967 |
| PRTA@2012-12-21 | PRTA | 0.087% | 9.9% | 1893 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00480 | 295.4% | -1.4169% | -16.1% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | 0.02618 | 26.0% | 0.6808% | 7.8% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | 0.01816 | -35.6% | -0.6470% | -7.4% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00969 | 64.4% | 0.6238% | 7.1% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | 0.04819 | 11.2% | 0.5387% | 6.1% |  |
| 2019-09-23 | CPRX@2006-11-08 | CPRX | -0.03125 | -16.8% | 0.5239% | 6.0% |  |
| 2021-01-27 | SRNE@2013-10-25 | SRNE | 0.01048 | 46.2% | 0.4838% | 5.5% |  |
| 2021-08-03 | MOXC@2016-11-15 | MOXC | 0.01910 | -24.7% | -0.4723% | -5.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00296 | 151.2% | 0.4469% | 5.1% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00677 | -61.8% | 0.4184% | 4.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: 2000% of the gross P&L (16% of the absolute contributions); top 10 names: 192%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.07% against -0.13%).
- Against the market: long side -0.56% a year (Sharpe -0.11), short side 0.40% (Sharpe 0.08; positive = its names lagged the market); long share 368%. Raw: long 7.33%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1346% | 1.80% | 0.56 | 0.22 |
| mid | -128% | 0.17% | 0.04 | 0.29 |
| high | 1573% | -2.10% | -0.65 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.642% | -480.5% | 96 |
| AVII@2004-01-02 | SRPT | -0.465% | 347.9% | 717 |
| CCXI@2012-02-08 | CCXI | 0.388% | -290.7% | 59 |
| PTIE@2004-01-02 | SAVA | -0.295% | 221.0% | 60 |
| OMER@2009-10-08 | OMER | -0.252% | 188.8% | 423 |
| MMR@2004-01-02 | MMR | -0.247% | 185.3% | 46 |
| PCG@2004-01-02 | PCG | -0.244% | 183.1% | 518 |
| ITEK@2015-02-18 | RCKT | 0.212% | -158.8% | 121 |
| TSLA@2010-06-29 | TSLA | 0.206% | -154.0% | 1907 |
| LJPC@2004-01-02 | LJPC | -0.200% | 149.8% | 89 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.05435 | 57.0% | 3.0974% | -232.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.03216 | 87.0% | -2.7979% | 209.7% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.03293 | -61.9% | 2.0402% | -152.9% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.02598 | 73.9% | -1.9189% | 143.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.01999 | 96.0% | 1.9182% | -143.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.02266 | 83.4% | 1.8898% | -141.7% |  |
| 2019-11-18 | I@2013-04-18 | I | 0.04612 | -40.1% | -1.8505% | 138.7% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | -0.03562 | -49.6% | 1.7674% | -132.5% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.02706 | 48.9% | 1.3230% | -99.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01071 | 121.7% | 1.3029% | -97.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.03 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **75,504**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
