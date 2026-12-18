# r2_in2_buy_vs_pay__ctr0p5_z_h20_large

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.5, decayed over 20 sessions, z-scored, traded in the more liquid half only.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.56 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.49 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 172% / 27% / 84% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.61 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0020 / 0.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.64% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.71% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.66 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.32 | 0.31 |
| residual Sharpe after momentum and reversal | 0.56 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.60 |
| rank IC x 100 | 0.08 | -0.04 |
| IC t-stat | 0.61 | -0.27 |
| P&L t-stat, gross, unsmoothed | 1.10 | 1.05 |
| Sharpe, gross, best-net half-life | 0.58 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.41 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.58 | **0.56** | -0.04 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.32 | 0.31 | 0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | -0.07 | -0.05 | 0.04 | -0.02 | -0.10 | -0.08 | -0.08 | 0.05 | 0.11 | 0.03 | 0.02 | 0.02 | -0.06 | 0.04 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.32 | -1.69% | 2.55% | 20.3% |
| 2 | -0.43 | 0.22 | -1.31% | 1.72% | 13.6% |
| 5 | -0.35 | 0.19 | -0.99% | 1.29% | 10.2% |
| 10 | -0.22 | 0.23 | -0.58% | 0.95% | 7.5% |
| 20 | -0.01 | 0.37 | -0.01% | 0.67% | 5.3% |
| 40 | 0.19 | 0.51 | 0.44% | 0.48% | 3.8% |
| 60 | 0.28 | 0.58 | 0.64% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.04 | -0.00 | -0.00 | -0.00 | 0.09 | 0.15 | 0.19 | 0.11 | 0.14 | 0.12 | 0.09 | 0.06 | 0.05 | 0.09 | 0.04 | 0.02 | -0.03 | -0.07 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.94 | 0.21 | 0.03 | 1.00 | 0.54 | 0.21 | 0.03 |
| 2013 | -0.12 | 1.03 | 0.68 | 0.93 | -0.02 | 1.03 | 0.68 |
| 2014 | 0.53 | -0.05 | -0.42 | -0.95 | -2.01 | -0.05 | -0.42 |
| 2015 | 0.25 | 0.79 | 0.48 | -0.92 | -1.87 | 0.79 | 0.48 |
| 2016 | -0.27 | 1.75 | 1.48 | 0.33 | -0.49 | 1.75 | 1.48 |
| 2017 | -0.68 | 2.30 | 1.94 | 1.59 | 0.45 | 2.30 | 1.94 |
| 2018 | -0.06 | -0.56 | -0.94 | 1.75 | 0.69 | -0.56 | -0.94 |
| 2019 | -0.21 | 0.95 | 0.60 | -0.90 | -1.88 | 0.95 | 0.60 |
| 2020 | 0.19 | -0.05 | -0.33 | 0.52 | -0.23 | -0.05 | -0.33 |
| 2021 | 0.18 | -0.06 | -0.39 | -0.36 | -1.22 | -0.06 | -0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.58

- Top 1% of name-days: 172% of the gross P&L (27% of the absolute contributions); top 10 names: 84%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.99% against 1.30%).
- Against the market: long side 0.57% a year (Sharpe 0.23), short side 0.71% (Sharpe 0.32; positive = its names lagged the market); long share 45%. Raw: long 8.45%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.05% | 0.29 | 0.01 |
| mid | 51% | 0.67% | 0.37 | 0.34 |
| high | 45% | 0.58% | 0.35 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.275% | 21.2% | 335 |
| MNK@2013-07-01 | MNK | 0.221% | 17.1% | 1301 |
| AVII@2004-01-02 | SRPT | 0.220% | 16.9% | 2327 |
| TDG@2006-03-15 | TDG | 0.179% | 13.8% | 2517 |
| LC@2014-12-11 | LC | -0.176% | -13.6% | 571 |
| OPK@2007-06-13 | OPK | 0.148% | 11.4% | 1141 |
| RRC@2004-01-02 | RRC | -0.135% | -10.4% | 2329 |
| SPWRA@2008-09-30 | SPWR | 0.124% | 9.5% | 2322 |
| SGEN@2004-01-02 | SGEN | 0.120% | 9.3% | 2517 |
| DALw@2007-04-26 | DAL | 0.116% | 9.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01472 | 199.7% | 2.9392% | 22.7% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.01144 | -64.1% | 0.7333% | 5.7% |  |
| 2016-12-30 | OPK@2007-06-13 | OPK | -0.03113 | -18.8% | 0.5868% | 4.5% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.01018 | -50.5% | -0.5137% | -4.0% |  |
| 2020-09-23 | BLNK@2018-02-14 | BLNK | 0.03003 | -14.3% | -0.4300% | -3.3% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00871 | 48.3% | 0.4209% | 3.2% |  |
| 2017-03-02 | OPK@2007-06-13 | OPK | -0.03602 | -11.3% | 0.4066% | 3.1% |  |
| 2020-03-24 | MTDR@2012-02-02 | MTDR | -0.01131 | 35.9% | -0.4055% | -3.1% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00560 | 71.9% | 0.4027% | 3.1% |  |
| 2020-10-21 | NOVA@2019-07-25 | NOVA | -0.03054 | -13.1% | 0.4000% | 3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: 111% of the gross P&L (39% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.49% against 1.12%).
- Against the market: long side 0.34% a year (Sharpe 0.09), short side 0.79% (Sharpe 0.25; positive = its names lagged the market); long share 30%. Raw: long 8.21%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 169% | 1.89% | 0.66 | 0.31 |
| high | -69% | -0.77% | -0.30 | 0.68 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.539% | 48.2% | 2211 |
| AA@2004-01-02 | HWM | -0.201% | -18.0% | 2503 |
| SM@2004-01-02 | SM | -0.166% | -14.8% | 2267 |
| CLR@2007-05-15 | CLR | 0.159% | 14.2% | 2503 |
| CD@2004-01-02 | CAR | -0.141% | -12.6% | 2211 |
| CLF@2004-01-02 | CLF | -0.135% | -12.0% | 2205 |
| TEX@2004-01-02 | TEX | -0.132% | -11.8% | 1905 |
| RLYP@2013-11-15 |  | 0.131% | 11.7% | 218 |
| SBGI@2004-01-02 | SBGI | -0.124% | -11.1% | 1629 |
| BBBY@2004-01-02 | BBBY | 0.123% | 11.0% | 2481 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.02784 | 199.7% | 5.5609% | 49.8% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.02018 | 67.6% | 1.3644% | 12.2% |  |
| 2013-10-15 | OPK@2007-06-13 | OPK | -0.05571 | 12.6% | -0.6995% | -6.3% |  |
| 2018-07-26 | SPB@2010-03-18 | SPB | -0.05211 | 13.1% | -0.6843% | -6.1% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.01046 | -64.1% | 0.6707% | 6.0% |  |
| 2020-11-19 | CORT@2004-04-14 | CORT | 0.02209 | 25.6% | 0.5658% | 5.1% |  |
| 2015-10-15 | RDUS@2014-06-06 | RDUS | -0.02689 | 20.7% | -0.5571% | -5.0% |  |
| 2016-10-13 | ULTA@2007-10-25 | ULTA | 0.04546 | 11.4% | 0.5169% | 4.6% |  |
| 2021-02-04 | ADS@2004-01-02 | ADS | 0.04864 | 10.6% | 0.5164% | 4.6% |  |
| 2020-02-25 | MRNA@2018-12-07 | MRNA | 0.01836 | 27.8% | 0.5107% | 4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.22 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **23,942**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
