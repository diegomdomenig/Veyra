# Critique of w3_tickets: truth and novelty

*2026-12-23, independent critic. 2012-2017 only, no return after an event looked at. "Counted" = my own counts (`day.parquet`, `days`; 2014-17, ranks 1-1500, over $5).*
*Disclosure: the docstring of F206e gives a pay-night figure over ten years, so it includes 2018-2021. I didn't use it.*

**As a whole.** Honest counting, one good law on paper, one idea that stands without it. The corrections of `nn_*`, `imp_*` and `mid_*` are valuable. But the law's cause is too small by the pair's own yardstick, and "one law, four witnesses" is really one witness.

| id | verdict | score | gross / cost | a year |
|---|---|---|---|---|
| RT-02 | repair | 7.5 | 9 / 4.7 | 700 |
| RT-01 | repair | 7 | 13 / 3.7 | 860 |
| RT-04 | repair | 6.5 | 6 / 5 | 2,900 |
| RT-05 | repair (silent half only) | 5.5 | 8 / 5.4 | 590 |
| RT-07 | repair | 4.5 | 9 / 6 | 180 |
| RT-03 | repair (a column in F453) | 4 | 40 / 5.4 | 500 |
| RT-06 | repair (other control) | 4 | 8 / 5 | 340 |
| RT-08 | drop | 2.5 | 0 / 0 | 0 |
| RT-09 | drop | 2 | 2 / 5 | 5,400 |

## Against the law itself

1. **The cushion is far too small to hold a price.** 209,073 name-days with a move over one deviation and 30 tickets. If *every* odd ticket had 99 shares, the small ones' net surprise in a leaned name would be **0.13% of the day's volume** (median; 90th percentile 0.48%). The pair dropped the institution in the middle at 2.5% of an afternoon and programme days at 0.2% of a day. By that rule "they absorb" is dead. What can live is a **mark**: small tickets show how the unseen public (limit orders, larger tickets) behaves.
2. **The column is mostly not new.** Lean by odd lots against lean by the number of *all* retail tickets (`retail_buy_n`, `retail_sell_n`, held since round 3): rank correlation **0.64**, in household names **0.71**; of the leaned names 75% lean by that count too, 11% the other way. The pair compared with *shares* only (0.24 here). But the count exists in **2012-2013**.
3. **The sign isn't given by the story.** "Whoever leans is a liquidity provider and is paid" is the published finding for private investors, and the pair uses it itself for moves without an item. Nearest evidence of ours: falls *with* an own cause that the public **sells** go on at night, 12.9 / 3.7 / 5.0 (WC-02's control). That is the "along" cell, forecast at 5. (By volume.)
4. **The pool is RT-01.** With their errors (4, 24, 17, 9) RT-01 has about 78% of the weight. Decide on RT-01 and RT-04, and show the others as rows.
5. **In their favour:** I expected the lean to be size, price or a gap in disguise. It isn't: rank correlation with the size of the move 0.04, price -0.05, the gap's share of the move -0.02.

## Idea by idea

**RT-02 The bell remembers: repair, best of the list.** The payer is certain, blind and on a known date.
- *Attack:* pay dates recur on the same calendar days, when every opening auction swells. The rule doesn't leave out expiries (E-01 does). Counted: 7% of all pay dates are third Fridays, but **16%** of the low yielders with a memory of 1.5 or more; 51 of those picks fall on 15 December 2017 alone. "Five sessions later: 0.007" can't see this.
- *It survives:* against the same day's median of names that don't pay, without third Fridays, the memory still repeats at 0.33 (low yielders 0.23, not 0.29). Inside thirds of yield x retail share the upper third by memory comes to 1.20 / 1.43 / 1.86 of norm, the lower to 1.01 / 1.10 / 1.16.
- *Repair:* memory = the auction over its norm, divided by the same day's median of non-payers; no third Fridays, no index rebalance days. That leaves 410 low and 290 high yielders a year at 1.5 or more. Control inside thirds of **yield x retail share**: PF41 already splits 19.5 / 0.9 by retail share alone. Drop the 10:00 leg (12 at 10.6 is no trade); keep opening to closing auction as a column. My guess: low yielders 5, high ones 14. RB-09 is the same idea with a weaker meter.

**RT-01 The cushion at four o'clock: repair.** The only witness with power, at a cost of 3.7.
- *Attack:* points 1-3. Also, any night split by today's flow may only be splitting by the *path* of the day.
- *Repair:* two leans side by side, by odd lots (2014-17) and by all retail tickets (2012-17). If the second sorts as well, it replaces the first, and 2012-2013 become the unseen years. Slope inside thirds of size, and of the move after 14:00. State the opposite forecast too (leaners are paid: slope negative); two-sided, |t| of 2.5. The evening group stays as second half.

**RT-04 Two meanings of a lean: repair.** Best design of the list: one number decides, error 3.
- *Attack:* "any own or shared story counts as an item" makes the item cell mostly noise. LW-01 says only the company's word matters (12.0; somebody else's 2.9). And flow agreeing with the 13:00 move sorted nothing (FA-01: 3.6 against 3.2).
- *Repair:* three cells: the company's own word or a rating; somebody else's story; none. Interaction = first less third; the middle must lie between. Leans as in RT-01. Trade only the faded cell without an item, 13:01 to the next opening auction.

**RT-05 The duel: repair.** Its half with an item is RT-01's risers over again: strike it. The silent half follows PF39 (21.1 without news), but is F-04 (nights by number of orders) with a condition.
- *Attack:* the return of the small ones is spread over the whole next day, "no more at the bell than later". Then who pays at the *opening auction*? At 09:35 PF39 makes half.
- *Repair:* silent risers only, slope on the surprise by number of all retail tickets, 2012-2017, odd lots beside it. First a count of flows: is `op_n` less `op1_n` higher next morning after "along"? If not, the story has no payer at our exit; stop before pricing. The frenzy cell is a column.

**RT-07 Downgrades from half past ten: repair, a second witness.** A lean seen at 10:30 is largely the answer to 09:30-10:30: what fell most was bought most, so this may be first-hour continuation.
- *Repair:* slope inside thirds of the 09:30-10:30 move, both leans, 2012-2017 with the count. Dead if the first hour's return sorts as well. Error 9 against a hope of 10.

**RT-03 Deepest gaps by past lean: repair, a column and no idea.** Error 24 for a hoped 40, as the pair says. The stand-in (distance under the high) is a known mark of distress, with its own reason to go on falling; if it sorts, nothing is learned about savers.
- *Repair:* one slope in F453's twenty deepest, inside thirds of retail share *and* of price and drawdown.

**RT-06 Gaps up beyond three deviations: repair.** A cut after two failures: CF11b's mirror -15.2, F453's -2.0, by retail thirds -2.9 / 10.4 / -8.0. F453 found no order by daily volatilities. The unnamed nearest is **FT1**: gaps over twice the expected size, followed, 20.8 / 4.7 / 4.0 on 10,111 trades, both directions, any crowd. So "large surprises go on" is known, and beating 1.5-3 deviations would prove only that.
- *Repair:* the control is **fund names at the same gap over 3 deviations with an item**; household less fund must be 15 or more, 2012-2017.

**RT-08 One count, two signs: drop.** The control is upside down. Crowded mornings are falling markets; if those bounce and the hedge is too thin, the short gaps earn *less* and the bought fallers *more*. Opposite signs are thus the forecast of the dull story, not its refutation. F457 already gives half of the crowd's extra to the hedge. The count has a median of 3, the error is 20.

**RT-09 Savers buy what they know: drop.** A surprise of 0.03 in tickets that are a tenth of a per cent of volume can't make a sector-matched basket dear. The nearest test is mute: household names sold the morning after SPY -1.5%, -1.7 / -0.5 / 8.4 (CF16). The trade is short retail names against fund names after bad days, a style bet; 18 days a year, 4 in 2017.

## Order
RT-02 first (independent, six years), then RT-01 and RT-04 together with both leans. RT-03, 06 and 07 only as rows of the same run, and only if RT-01 or RT-04 shows a slope.
