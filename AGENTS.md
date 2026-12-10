# AGENTS.md — Instructions for future AI agents

This is a Python learning repository, not a production software project. The goal is to preserve the user's actual learning journey, not to make the code look professional.

## Core rules

- **Never modify existing learning code unless the user explicitly requests it.**
- **Never remove previous attempts.**
- **Keep Bro Code practice separate from 100-problem practice.**
- Add new Bro Code-related practice to `practice/bro-code/`.
- Add new problem-solving exercises to `practice/100-problems/`.
- Place genuinely independent new programs in separate, descriptively named Python files within the appropriate track.
- Use **lowercase snake_case** for new standalone Python filenames.
- Do not duplicate existing programs unnecessarily.
- **Never invent completed exercises or progress statistics.**
- Document new folders and learning tracks in the relevant `README.md`.
- Do not add external dependencies unless required.
- **Check for accidental credentials or personal information before uploading.**
- **Never push personal information to a public repository without the user's approval.**
- Never overwrite existing work without checking it first.

## Bro Code topic order (follow this for new topic folders)

Topics are numbered `NN-topic-name` to match the Bro Code tutorial sequence:

01-variables, 02-type-casting, 03-user-input, 04-madlibs-game,
05-arithmetic-math, 06-if-statements, 07-calculator-program,
08-weight-conversion, 09-temperature-conversion, 10-logical-operators,
11-conditional-expressions, 12-string-methods, 13-string-indexing,
14-format-specifiers, 15-while-loops, 16-compound-interest-calculator,
17-for-loops, 18-countdown-timer, 19-nested-loops,
20-lists-sets-tuples, 21-shopping-cart, 22-2d-collections,
23-quiz-game, 24-dictionaries, 25-concession-stand,
26-random-numbers, 27-number-guessing-game, 28-rock-paper-scissors,
29-dice-roller, 30-functions, 31-default-arguments,
32-keyword-arguments, 33-args-kwargs, 34-iterables,
35-membership-operators, 36-list-comprehensions, 37-match-case,
38-modules, 39-scope-resolution, 40-if-name-main,
41-banking-program, 42-slot-machine, 43-encryption-program,
44-hangman-game

## Preservation rules (when editing existing files)

- Preserve entire file contents, all comments, all program attempts, triple-quoted sections, and incomplete programs.
- Preserve original program order, variable names, approaches, and mistakes.
- Do not rewrite programs, correct syntax, change logic, remove unused code, remove commented programs, uncomment code automatically, replace solutions with better ones, split files, or reformat to professional standards.

## Privacy

- Scan for exposed credentials, emails, phone numbers, real names, addresses, or other personal information before any push.
- If personal info is found, replace with fake placeholders and flag with a `[PRIVACY: ...]` comment, or ask the user.
- Never change repository visibility without the user's explicit approval.

## Repository layout

```
python-learning-journey/
├── README.md
├── AGENTS.md
├── .gitignore
└── practice/
    ├── bro-code/
    │   ├── README.md
    │   └── 01-variables/ ... 44-hangman-game/
    └── 100-problems/
        ├── README.md
        └── 100_problems.py
```
