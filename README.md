# Powerball Dive 2026

An exploratory dive into Powerball history, jackpot outcomes, drawing equipment and physical randomness.

## Explore

- [Interactive draw gallery](outputs/powerball.html)
- [Jackpot analysis](outputs/jackpots.html)
- [19-chart history preview](outputs/history-preview.png)
- [Machine bias experiment](outputs/powerball-machine-test.png)

Download the HTML files and open locally for interactive use. GitHub displays HTML as source.

## Findings

- The archive contains 3,898 scheduled main drawings from April 22, 1992 through December 23, 2026 across seven number formats.
- Jackpot records show 382 winning drawings and 430 winning tickets. The longest observed gap between jackpot hits was 46 draws.
- The exact same six numbers appeared in 1993 and 2000. Nobody won the jackpot in the first draw. Two tickets shared it in the second.
- Powerball changed equipment and ball material in September 2020. In an exploratory analysis of 892 complete sessions, including 3,568 pre-tests, the machine and ball-set comparisons showed no statistically significant preference for particular numbers.
- The published equipment log includes four pre-tests per typical modern session. The latest post-test found was March 5, 2016.

## Conclusion

The data gave us interesting historical stories, but no demonstrated way to predict the next drawing. Equipment-specific tests used 9,999 random permutations and grouped records by year and the other equipment identifier. Small effects or machine–set interactions could remain undetected. Winning-ticket counts also depend on sales volume, which we did not have at combination level.

## Data quality

The earliest 577 draw results rely on one secondary archive. The official equipment PDF contains apparent date and transcription errors. The modern analysis excludes 37 of 929 scheduled sessions with incomplete or inconsistent records. The public log ends December 21, 2026. The archive does not contain every combination purchased by players.

## Files

- `outputs/history/` contains draw history, number frequencies and verification notes.
- `outputs/jackpots.csv` contains jackpot results by draw.
- `outputs/powerball-machine-log.csv` contains parsed equipment log rows with quality flags.
- `outputs/machine-date-checks.csv` records inclusion and exclusion reasons.
- `data/` contains equipment frequencies, permutation results and older equipment records.
- `analysis/` contains exploratory scripts and methods. Some scripts expect the original workspace layout and upstream files. The research packages in `outputs/` include additional inputs and reproduction notes.

## Sources

- [Powerball official pre-test log](https://cdn.powerball.com/v01/media/powerball-pre-test.pdf)
- [Powerball equipment change announcement](https://www.powerball.com/exciting-enhancements-coming-powerball-draw-show)
- [New York Lottery open data](https://data.ny.gov/d/d6yy-54nr)
- [Historical prize archive](https://github.com/tbeason/lotterywinners)
- [Early draw archive](https://github.com/jt2002/Data-Science-for-Powerball)
- [Game format history](https://www.lotterymigo.com/learn/history-of-powerball-and-mega-millions.html)

This is independent exploratory research. Source data retain their respective terms.
