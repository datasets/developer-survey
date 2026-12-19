Python has gone from a third of the developers answering Stack Overflow's survey in 2017 to 58% in 2026, TypeScript from 9% to 44%, and PostgreSQL has overtaken MySQL as the most used database. This dataset gives the share of respondents using each programming language each year since 2017, each database since 2018 and each web framework since 2020, plus every published result of the 2026 survey's technology, AI, work and respondent chapters. 30,903 people answered in 2026.

## What stands out

- **JavaScript is still the most used language, but Python has almost caught it**: 62% against 58% in 2026, up from 62% against 32% in 2017.
- **Java has slipped from 39% to 28%** and PHP from 28% to 18%; Rust has risen from 3% in 2019 to 18%, and Go from 4% to 17%.
- **PostgreSQL overtook MySQL in 2023.** It is now used by 58%, against 35% for MySQL, which was used by 59% in 2018. SQLite has risen to 42%.
- **Most developers now use AI at work.** In 2026, 66% of the 17,500 who answered the question used AI coding assistants or agents in their role and 17% used no AI tools.

## Data

- `data/languages-over-time.csv`: share of respondents who did extensive development work in each language, by year, 2017 to 2026 (47 languages, not all asked every year).
- `data/databases-over-time.csv`: the same for databases, 2018 to 2026.
- `data/web-frameworks-over-time.csv`: the same for web frameworks and technologies, 2020 to 2026.
- `data/results-2026.csv`: every answer share Stack Overflow published for the 2026 survey's technology, AI, work and methodology chapters (3,019 rows): the question, respondent group (all respondents, or by years of work experience and other slices), grid row where there is one, answer, count and share, and for the pay questions the median yearly salary in US dollars and mean years of experience.

Shares are of the people who answered each question, not of all respondents. The survey is a voluntary online survey promoted mainly on Stack Overflow, so respondents are not a random sample of developers, and the year-to-year mix of people, the list of options and the wording all change; read jumps between single years (for example Python and SQL in 2025, or PHP's dip to 12% in 2022) with that in mind. The time series are Stack Overflow's own, as published with the 2026 results.

## Source and licence

Stack Overflow, [Developer Survey 2026](https://survey.stackoverflow.co/2026): published aggregates from the [StackExchange/Survey](https://github.com/StackExchange/Survey/tree/main/packages/archive/2026/json) repository (`technology`, `ai`, `work` and `methodology` JSON files, kept in `archive/`). Stack Overflow publishes the survey data under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/), with individual contents under the [Database Contents License 1.0](https://opendatacommons.org/licenses/dbcl/1-0/); this package is released under the same terms, so adapted versions must stay under the ODbL. Please credit the Stack Overflow Developer Survey. The full response-level files (122 MB for 2026) are in Stack Overflow's repository and are not copied here.

## Upkeep

Frozen snapshot of the 2026 results, built on 19 December 2026. Stack Overflow runs the survey each year; adding the next year means fetching its JSON files into `archive/` and running `python3 scripts/build.py`.
