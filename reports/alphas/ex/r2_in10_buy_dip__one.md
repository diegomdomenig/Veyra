# r2_in10_buy_dip__one

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); 1 per event with Z <= -2 (the depth of the fall does not weigh), L = 10, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.11** |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.00 / -0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.07 / -0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -402% / 24% / -155% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.36 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0039 / 0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.88% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.51% / 0.18% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 29% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.11 | -0.04 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | -0.34 | -0.17 |
| residual Sharpe after momentum and reversal | -0.00 | -0.20 |
| Sharpe, gross, returns clipped at ±30% | -0.07 | 0.02 |
| rank IC x 100 | 0.12 | -0.32 |
| IC t-stat | 0.36 | -1.21 |
| P&L t-stat, gross, unsmoothed | -1.04 | -0.58 |
| Sharpe, gross, best-net half-life | -0.11 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.19 |
| best-net half-life | 60 | 20 |
| style R² | 0.38 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.11 | **-0.00** | -0.30 | 0.07 | 0.26 |
| unsmoothed (h0) | -0.34 | -0.44 | -0.07 | 0.10 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.14 | -0.23 | -0.06 | 0.03 | -0.02 | -0.47 | -0.11 | -0.28 | 0.00 | 0.30 | 0.36 | 0.34 | 0.37 | -0.22 | 0.38 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | -0.34 | -1.50% | 0.80% | 6.4% |
| 2 | -0.73 | -0.38 | -1.48% | 0.62% | 5.0% |
| 5 | -0.80 | -0.48 | -1.70% | 0.59% | 4.6% |
| 10 | -0.74 | -0.44 | -1.77% | 0.58% | 4.6% |
| 20 | -0.43 | -0.18 | -1.18% | 0.50% | 4.0% |
| 40 | -0.40 | -0.19 | -1.12% | 0.37% | 3.0% |
| 60 | -0.33 | -0.11 | -0.88% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.25 | 0.27 | 0.06 | -0.13 | -0.16 | -0.05 | 0.12 | 0.16 | 0.23 | 0.15 | 0.16 | 0.28 | 0.38 | 0.52 | 0.59 | 0.75 | 0.66 | 0.53 | 0.64 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.49 | 0.21 | -1.69 | -2.25 | 0.49 | 0.21 |
| 2013 | 1.80 | 1.23 | 0.88 | -0.72 | -1.10 | 1.23 | 0.88 |
| 2014 | 0.73 | -0.90 | -1.15 | 0.20 | -0.30 | -0.90 | -1.15 |
| 2015 | 0.39 | -0.40 | -0.60 | -0.87 | -1.41 | -0.40 | -0.60 |
| 2016 | -1.55 | 0.73 | 0.50 | 0.70 | 0.11 | 0.73 | 0.50 |
| 2017 | 0.21 | -1.00 | -1.26 | 0.26 | -0.18 | -1.00 | -1.26 |
| 2018 | -0.86 | -0.41 | -0.65 | -0.18 | -0.87 | -0.41 | -0.65 |
| 2019 | 0.64 | -0.09 | -0.30 | -0.70 | -1.41 | -0.09 | -0.30 |
| 2020 | 0.56 | -0.87 | -1.04 | -1.23 | -1.42 | -0.87 | -1.04 |
| 2021 | 1.75 | 0.77 | 0.67 | 0.75 | 0.48 | 0.77 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.11

- Top 1% of name-days: -402% of the gross P&L (24% of the absolute contributions); top 10 names: -155%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.19% against -0.31%).
- Against the market: long side -0.51% a year (Sharpe -0.17), short side 0.18% (Sharpe 0.11; positive = its names lagged the market); long share 153%. Raw: long 5.48%, short -5.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -137% | 0.42% | 0.28 | 0.34 |
| mid | 89% | -0.28% | -0.20 | 0.30 |
| high | 148% | -0.46% | -0.40 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMHC@2004-01-02 | TVTY | 0.149% | -48.0% | 2272 |
| DRNA@2014-01-30 |  | 0.141% | -45.6% | 545 |
| FOSL@2004-01-02 | FOSL | 0.112% | -36.3% | 2019 |
| EXXI@2007-08-01 | EXXI | -0.096% | 31.1% | 699 |
| ARNA@2004-01-02 | ARNA | 0.096% | -31.1% | 1305 |
| COMM@2013-10-25 | COMM | -0.095% | 30.5% | 1586 |
| FTAI@2015-05-15 | FTAI | 0.094% | -30.3% | 231 |
| AMRX@2018-05-07 | AMRX | -0.089% | 28.9% | 42 |
| IG@2004-01-02 | TLGT | 0.084% | -27.1% | 221 |
| INSY@2013-05-02 | INSY | 0.083% | -27.0% | 1166 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.01707 | 78.7% | 1.3437% | -43.5% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00932 | 80.4% | 0.7489% | -24.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00679 | 87.7% | 0.5959% | -19.3% |  |
| 2019-07-10 | AMRX@2018-05-07 | AMRX | 0.01182 | -36.0% | -0.4253% | 13.8% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00577 | -72.3% | -0.4170% | 13.5% |  |
| 2015-07-24 | IG@2004-01-02 | IG | 0.02141 | 19.0% | 0.4073% | -13.2% |  |
| 2017-03-01 | BW@2015-07-01 | BW | 0.01074 | -37.4% | -0.4016% | 13.0% |  |
| 2021-10-28 | CREE@2004-01-02 | WOLF | 0.01206 | 33.2% | 0.4002% | -12.9% |  |
| 2018-02-02 | PI@2016-07-21 | PI | 0.00819 | -46.8% | -0.3835% | 12.4% |  |
| 2014-01-16 | AVII@2004-01-02 | SRPT | 0.00940 | 40.1% | 0.3773% | -12.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.34

- Top 1% of name-days: 5% of the gross P&L (40% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -0.52% against -0.63%).
- Against the market: long side -0.64% a year (Sharpe -0.25), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 102%. Raw: long 0.69%, short -1.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | -0.20% | -0.19 | 0.10 |
| mid | 25% | -0.16% | -0.14 | 0.10 |
| high | 42% | -0.27% | -0.29 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | -0.134% | 21.4% | 631 |
| OAS@2010-06-17 | OAS | -0.106% | 16.9% | 599 |
| CRC@2014-12-01 | CRC | 0.098% | -15.5% | 361 |
| VVI@2004-01-02 | VVI | -0.086% | 13.7% | 732 |
| LPI@2011-12-15 | LPI | 0.078% | -12.4% | 505 |
| APC@2004-01-02 |  | -0.077% | 12.2% | 617 |
| IVC@2004-01-02 | IVC | -0.073% | 11.6% | 550 |
| MRC@2012-04-12 | MRC | -0.070% | 11.2% | 594 |
| GTT@2013-06-17 | GTT | 0.070% | -11.1% | 325 |
| SCTY@2012-12-13 |  | 0.068% | -10.8% | 247 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00792 | -64.1% | -0.5076% | 8.1% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00776 | -61.3% | -0.4756% | 7.6% |  |
| 2019-11-13 | PRTY@2015-04-16 | PRTY | 0.01943 | -22.2% | -0.4318% | 6.9% |  |
| 2014-12-17 | CRK@2004-01-02 | CRK | 0.01791 | 23.6% | 0.4236% | -6.7% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00813 | -51.4% | -0.4178% | 6.7% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00794 | -52.5% | -0.4172% | 6.6% |  |
| 2019-09-16 | CRC@2014-12-01 | CRC | 0.01081 | 38.0% | 0.4105% | -6.5% |  |
| 2014-11-28 | OAS@2010-06-17 | OAS | 0.01487 | -27.2% | -0.4040% | 6.4% |  |
| 2014-12-19 | CRK@2004-01-02 | CRK | 0.01700 | 22.5% | 0.3832% | -6.1% |  |
| 2014-12-17 | BCEI@2011-12-15 | BCEI | 0.01792 | 17.5% | 0.3131% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | -0.02 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **39,958**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
