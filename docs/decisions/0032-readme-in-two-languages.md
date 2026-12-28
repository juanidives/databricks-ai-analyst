# 0032 — README in two languages

## Status

- Decided by Juani, December 2026: the README also in Brazilian Portuguese, with English as the default, like another public portfolio of Juani, which has its README in two languages.
- Drafted by the project manager, approved when Juani merges: the wording, the context, the consequences and the translation.
- Adds an exception to decision 0014.

## Context

Decision 0014 put every file in English, because the audience of the project is global. Part of the people who read this portfolio are in Brazil, the data is Brazilian, and the agent answers in Portuguese too (decision 0019).

## Decision

1. `README.md`, in English, is the default page of the repository.
2. `README.pt-BR.md` is its full translation, with the banner and the architecture diagram in Portuguese too. Each README links to the other at the top.
3. `README.md` is the source. A change to it goes in the same pull request as the same change in the translation.
4. Every other file stays in English.

## Consequences

- The translation keeps the same sections, links, numbers and versions. It writes the numbers in the Brazilian format (`R$ 137,41`), shows a test question in its own words when it was asked in Portuguese, and says in which language a translated question was asked.
- It tells the reader that the documents it links to are in English.
- Each change to the README costs twice: the text, and any image that has words. The conversation of the demo is in Portuguese and serves both.
