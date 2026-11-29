# Idea count for the research portfolio (counted 29 Nov 2026 from IDEAS_BACKLOG.md and the test plans)

Counting rule: one idea = one trader, paper or source idea entered in the backlog (a playbook with several setups,
e.g. the Trading Cafe book, counts once). Not counted: the Strategy Factory (counted separately, 18,336 generated
strategies), re-checks of earlier ideas, duplicate rows (stock swing appears twice), and tweaks to the live NAS bot.

| | Count | Which |
|---|---|---|
| Backlog idea rows (lines 24-103) | 76 | |
| minus re-check row, Factory row, duplicate stock-swing row | -3 | lines 84, 87, 24 |
| plus pre-registered tests outside the backlog | +4 | NAS bot unseen re-test, London-open Asian-range breakout (gold, EURUSD), 4pm FX fix reversal, gamma (GEX) regimes |
| **Ideas considered** | **77** | |
| Not testable on FTMO CFDs or not a rule set | 12 | order-flow/Bookmap methods (Perez, Valentini+Rosato, Ortani, Rosato x2, Valentino), small-cap only (Dux, Verma), options only (Osman, Brando), psychology/process (Tendler, Umar Ashraf) |
| Not yet tested | 2 | parabolic short (Stamatoudis), gold untapped-open pullback (Claudia) |
| **Tested with data** | **63** | |
| Passed and live | 3 | NAS100 range breakout, Daily Systems (Pavel + Naoufel RSI(2)), pre-FOMC drift (Lucca & Moench) |
| Built as bots but failed the final cTrader check or parked | 3 | Deni Fib, January Gold, Stock Swing Scanner |

The fourth live bot (Index Bollinger dip) came from the Strategy Factory, not from this list.
