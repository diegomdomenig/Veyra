# r2_ma56_slope_x_bank_slope_beta__bank_single

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): banks only (SIC2 60), single-factor B(SLP3).

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.06 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.03 / -0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -622% / 10% / 465% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.69 |
| IC t-stat (Newey-West, 10 lags) | -2.20 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0045 / -1.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / -0.51% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | -0.67 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.25 | -0.85 |
| residual Sharpe after momentum and reversal | -0.06 | -0.75 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | -0.67 |
| rank IC x 100 | -0.09 | -0.17 |
| IC t-stat | -2.20 | -2.95 |
| P&L t-stat, gross, unsmoothed | -0.80 | -2.68 |
| Sharpe, gross, best-net half-life | -0.03 | -0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.81 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.03 | **-0.06** | 0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | -0.25 | -0.28 | -0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | -0.01 | -0.07 | 0.06 | -0.01 | -0.01 | 0.04 | 0.02 | 0.03 | -0.01 | -0.02 | -0.01 | -0.05 | 0.01 | 0.01 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | -0.25 | -1.96% | 1.05% | 8.4% |
| 2 | -0.68 | -0.29 | -1.76% | 0.76% | 6.0% |
| 5 | -0.68 | -0.34 | -1.78% | 0.64% | 5.1% |
| 10 | -0.64 | -0.33 | -1.67% | 0.56% | 4.4% |
| 20 | -0.56 | -0.28 | -1.45% | 0.46% | 3.7% |
| 40 | -0.45 | -0.20 | -1.16% | 0.39% | 3.1% |
| 60 | -0.28 | -0.03 | -0.69% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.09 | -0.09 | -0.08 | -0.08 | -0.08 | -0.10 | -0.09 | -0.08 | -0.09 | -0.10 | -0.08 | -0.04 | -0.06 | -0.05 | -0.06 | -0.06 | -0.08 | -0.06 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.70 | 0.48 | 0.06 | -0.27 | 0.70 | 0.48 |
| 2013 | -0.07 | -0.32 | -0.61 | 0.27 | -0.34 | -0.32 | -0.61 |
| 2014 | 0.11 | 0.63 | 0.33 | 1.30 | 0.16 | 0.63 | 0.33 |
| 2015 | -0.26 | -1.12 | -1.51 | -1.46 | -2.67 | -1.12 | -1.51 |
| 2016 | -0.20 | -0.25 | -0.45 | -1.02 | -1.30 | -0.25 | -0.45 |
| 2017 | -0.19 | -1.31 | -1.65 | -0.67 | -1.10 | -1.31 | -1.65 |
| 2018 | 0.10 | 1.58 | 1.32 | 1.33 | 0.78 | 1.58 | 1.32 |
| 2019 | -0.16 | -0.42 | -0.68 | -0.56 | -0.92 | -0.42 | -0.68 |
| 2020 | -0.18 | 0.24 | 0.05 | -0.70 | -1.06 | 0.24 | 0.05 |
| 2021 | 0.04 | -0.25 | -0.44 | -0.10 | -0.41 | -0.25 | -0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.03

- Top 1% of name-days: -622% of the gross P&L (10% of the absolute contributions); top 10 names: 465%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.09% against -0.08%).
- Against the market: long side 0.42% a year (Sharpe 0.06), short side -0.51% (Sharpe -0.07; positive = its names lagged the market); long share -465%. Raw: long 8.30%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -530% | 0.42% | 0.19 | 0.48 |
| mid | 144% | -0.12% | -0.06 | 0.32 |
| high | 486% | -0.39% | -0.31 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIVB@2004-01-02 | SIVB | 0.378% | -472.1% | 2517 |
| ZION@2004-01-02 | ZION | -0.339% | 423.7% | 2517 |
| EWBC@2004-01-02 | EWBC | 0.318% | -396.5% | 2517 |
| OZRK@2004-01-02 | OZK | 0.301% | -376.5% | 2517 |
| HBHC@2004-01-02 | HWC | -0.268% | 335.3% | 2517 |
| BPFH@2004-01-02 |  | -0.268% | 335.1% | 2411 |
| BPOP@2004-01-02 | BPOP | -0.254% | 317.5% | 2412 |
| BNS@2004-01-02 | BNS | -0.239% | 298.0% | 1593 |
| CPF@2004-01-02 | CPF | -0.216% | 269.5% | 442 |
| BOFI@2005-03-15 | AX | 0.216% | -269.5% | 1635 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-17 | PBCT@2007-05-14 | PBCT | 0.03919 | 18.3% | 0.7155% | -89.5% |  |
| 2020-03-19 | WTFC@2004-01-02 | WTFC | -0.02913 | 24.4% | -0.7094% | 88.7% |  |
| 2020-03-16 | WTFC@2004-01-02 | WTFC | -0.02998 | -22.1% | 0.6612% | -82.7% |  |
| 2020-03-13 | PBCT@2007-05-14 | PBCT | 0.04146 | 14.7% | 0.6103% | -76.3% |  |
| 2020-03-18 | WTFC@2004-01-02 | WTFC | -0.02949 | -20.0% | 0.5892% | -73.7% |  |
| 2014-11-12 | SUSQ@2004-01-02 | SUSQ | -0.01718 | 32.5% | -0.5587% | 69.8% |  |
| 2013-04-01 | DLLR@2005-01-28 | DLLR | 0.02484 | -21.6% | -0.5374% | 67.2% |  |
| 2020-03-09 | IBKC@2004-01-02 | IBKC | 0.01771 | -28.8% | -0.5097% | 63.7% |  |
| 2020-11-09 | EWBC@2004-01-02 | EWBC | 0.02204 | 22.5% | 0.4958% | -62.0% |  |
| 2020-03-09 | WTFC@2004-01-02 | WTFC | -0.03254 | -15.2% | 0.4949% | -61.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: -47% of the gross P&L (10% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe -0.27 (return a year -0.70% against -0.66%).
- Against the market: long side 0.14% a year (Sharpe 0.02), short side -0.79% (Sharpe -0.11; positive = its names lagged the market); long share -21%. Raw: long 8.01%, short -8.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -59% | 0.39% | 0.17 | 0.47 |
| mid | 34% | -0.22% | -0.11 | 0.32 |
| high | 126% | -0.82% | -0.54 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OZRK@2004-01-02 | OZK | 0.424% | -64.7% | 2517 |
| SIVB@2004-01-02 | SIVB | 0.414% | -63.2% | 2517 |
| EWBC@2004-01-02 | EWBC | 0.370% | -56.5% | 2517 |
| ZION@2004-01-02 | ZION | -0.370% | 56.5% | 2517 |
| BPOP@2004-01-02 | BPOP | -0.343% | 52.3% | 2412 |
| FBC@2004-01-02 | FBC | -0.268% | 40.9% | 2266 |
| FCNCA@2004-01-02 | FCNCA | -0.253% | 38.6% | 2517 |
| FULT@2004-01-02 | FULT | 0.238% | -36.3% | 2517 |
| BMO@2004-01-02 | BMO | -0.237% | 36.2% | 1341 |
| FITB@2004-01-02 | FITB | -0.235% | 35.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00794 | 92.6% | 0.7354% | -11.2% |  |
| 2016-10-05 | UEPS@2005-08-03 | UEPS | -0.02340 | 22.1% | -0.5168% | 7.9% |  |
| 2020-03-18 | IBOC@2004-01-02 | IBOC | 0.01452 | -32.8% | -0.4767% | 7.3% |  |
| 2020-11-09 | EWBC@2004-01-02 | EWBC | 0.02103 | 22.5% | 0.4731% | -7.2% |  |
| 2020-11-09 | GWB@2014-10-15 | GWB | 0.01843 | 25.1% | 0.4630% | -7.1% |  |
| 2020-03-09 | BMO@2004-01-02 | BMO | 0.02992 | -15.2% | -0.4545% | 6.9% |  |
| 2020-03-17 | GWB@2014-10-15 | GWB | 0.02002 | 21.7% | 0.4353% | -6.6% |  |
| 2020-03-12 | BMO@2004-01-02 | BMO | 0.02614 | -16.1% | -0.4215% | 6.4% |  |
| 2016-01-26 | FMER@2004-01-02 | FMER | -0.02257 | 18.3% | -0.4142% | 6.3% |  |
| 2020-03-13 | BMO@2004-01-02 | BMO | 0.02605 | 15.8% | 0.4111% | -6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.04 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **74,755**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
