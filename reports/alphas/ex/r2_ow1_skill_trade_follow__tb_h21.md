# r2_ow1_skill_trade_follow__tb_h21

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); skilled minus unskilled, live 21 sessions.

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.67 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.71 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 82% / 18% / 2% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.76 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 30% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 0.41% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.52 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.30 | 0.02 |
| residual Sharpe after momentum and reversal | 0.67 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.59 |
| rank IC x 100 | 0.17 | 0.08 |
| IC t-stat | 1.76 | 0.91 |
| P&L t-stat, gross, unsmoothed | 0.96 | 0.05 |
| Sharpe, gross, best-net half-life | 0.63 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.63 | **0.67** | -0.03 | -0.00 | 0.01 |
| unsmoothed (h0) | 0.30 | 0.34 | -0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.05 | -0.06 | 0.02 | 0.03 | -0.05 | -0.08 | -0.00 | -0.11 | -0.01 | 0.05 | 0.04 | 0.09 | 0.00 | -0.12 | 0.04 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.91 | 0.30 | -3.73% | 4.06% | 32.2% |
| 2 | -1.08 | 0.31 | -1.89% | 2.19% | 17.3% |
| 5 | -0.59 | 0.42 | -0.95% | 1.39% | 11.1% |
| 10 | -0.27 | 0.54 | -0.42% | 1.00% | 7.9% |
| 20 | -0.06 | 0.61 | -0.09% | 0.74% | 5.9% |
| 40 | 0.06 | 0.61 | 0.09% | 0.58% | 4.6% |
| 60 | 0.13 | 0.63 | 0.20% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.14 | 0.05 | 0.08 | 0.08 | 0.14 | 0.15 | 0.14 | 0.12 | 0.15 | 0.22 | 0.07 | 0.21 | 0.18 | 0.11 | 0.15 | 0.06 | 0.10 | 0.17 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 0.42 | -0.17 | 1.44 | -1.12 | 0.42 | -0.17 |
| 2013 | 0.28 | 1.83 | 1.28 | 0.16 | -2.64 | 1.83 | 1.28 |
| 2014 | 0.26 | 2.06 | 1.47 | 0.41 | -2.16 | 2.06 | 1.47 |
| 2015 | 0.23 | 0.63 | 0.11 | -0.11 | -2.54 | 0.63 | 0.11 |
| 2016 | 0.31 | 0.67 | 0.17 | -1.89 | -3.95 | 0.67 | 0.17 |
| 2017 | 0.14 | -1.52 | -2.08 | -0.68 | -3.13 | -1.52 | -2.08 |
| 2018 | 0.16 | 1.03 | 0.48 | 2.55 | 0.08 | 1.03 | 0.48 |
| 2019 | -0.06 | 0.30 | -0.20 | 0.38 | -1.79 | 0.30 | -0.20 |
| 2020 | 0.23 | 1.06 | 0.62 | -0.14 | -1.63 | 1.06 | 0.62 |
| 2021 | 0.32 | 0.13 | -0.28 | 1.28 | -0.90 | 0.13 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.63

- Top 1% of name-days: 82% of the gross P&L (18% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.02% against 0.97%).
- Against the market: long side 0.53% a year (Sharpe 0.36), short side 0.41% (Sharpe 0.26; positive = its names lagged the market); long share 56%. Raw: long 8.40%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.05% | 0.05 | 0.35 |
| mid | 72% | 0.69% | 0.65 | 0.37 |
| high | 23% | 0.22% | 0.30 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | 0.073% | 7.5% | 944 |
| BRY@2018-07-26 | BRY | -0.058% | -6.0% | 41 |
| STRP@2013-08-01 |  | -0.057% | -5.9% | 565 |
| BWS@2004-01-02 | CAL | -0.056% | -5.8% | 2517 |
| BLUE@2013-06-19 | BLUE | 0.056% | 5.8% | 1868 |
| SM@2004-01-02 | SM | 0.054% | 5.6% | 2307 |
| ACAD@2004-05-27 | ACAD | 0.053% | 5.4% | 2245 |
| IPOC@2020-06-12 | CLOV | -0.047% | -4.8% | 128 |
| CELH@2017-05-24 | CELH | -0.046% | -4.8% | 293 |
| SONO@2018-08-02 | SONO | 0.046% | 4.8% | 610 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00761 | 85.8% | -0.6534% | -6.8% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00676 | 59.9% | -0.4052% | -4.2% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00479 | 72.7% | 0.3484% | 3.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00214 | 151.2% | -0.3232% | -3.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00298 | 103.9% | 0.3091% | 3.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00421 | 68.6% | 0.2888% | 3.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00326 | 85.3% | 0.2778% | 2.9% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00423 | 64.4% | 0.2722% | 2.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00151 | 171.6% | -0.2590% | -2.7% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | 0.00353 | 72.4% | 0.2558% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: -4% of the gross P&L (26% of the absolute contributions); top 10 names: -33%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.58% against 0.57%).
- Against the market: long side 0.48% a year (Sharpe 0.24), short side 0.08% (Sharpe 0.04; positive = its names lagged the market); long share 85%. Raw: long 8.26%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 0.50% | 0.37 | 0.31 |
| mid | 44% | 0.25% | 0.18 | 0.35 |
| high | -31% | -0.18% | -0.15 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENDP@2004-01-02 | ENDP | -0.140% | -24.5% | 1935 |
| CVETV@2019-02-05 | CVET | 0.083% | 14.6% | 483 |
| DVA@2004-01-02 | DVA | -0.080% | -13.9% | 2501 |
| TPIC@2016-07-22 | TPIC | -0.074% | -12.9% | 772 |
| ERI@2014-09-22 | CZR | 0.074% | 12.9% | 1174 |
| CZZ@2007-08-16 |  | 0.072% | 12.5% | 2016 |
| EGN@2004-01-02 |  | 0.067% | 11.7% | 1729 |
| OXY@2004-01-02 | OXY | -0.066% | -11.6% | 2501 |
| VRX@2004-01-02 | BHC | -0.066% | -11.5% | 2501 |
| CRK@2004-01-02 | CRK | -0.058% | -10.1% | 827 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-01 | ENDP@2004-01-02 | ENDP | 0.12712 | -17.0% | -2.1644% | -37.9% |  |
| 2020-04-01 | VRX@2004-01-02 | BHC | 0.09767 | -11.3% | -1.1028% | -19.3% |  |
| 2020-03-30 | ENDP@2004-01-02 | ENDP | 0.12801 | 5.5% | 0.7009% | 12.3% |  |
| 2020-10-01 | HP@2004-01-02 | HP | -0.08590 | -8.0% | 0.6860% | 12.0% |  |
| 2020-04-03 | DVA@2004-01-02 | DVA | 0.08541 | -6.8% | -0.5807% | -10.2% |  |
| 2020-03-30 | DVA@2004-01-02 | DVA | 0.12450 | 4.5% | 0.5655% | 9.9% |  |
| 2020-04-01 | DVA@2004-01-02 | DVA | 0.12365 | -4.5% | -0.5625% | -9.8% |  |
| 2020-10-05 | LTHM@2018-10-11 | LTHM | -0.02932 | 18.1% | -0.5305% | -9.3% |  |
| 2020-03-30 | VRX@2004-01-02 | BHC | 0.09836 | 5.1% | 0.5016% | 8.8% |  |
| 2020-03-24 | TPIC@2016-07-22 | TPIC | -0.01429 | 34.1% | -0.4866% | -8.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.17 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **18,202**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
