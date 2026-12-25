# Contributing

Thanks for taking a look. Bug reports, small fixes and replies that lost something important are all welcome, and so is a first pull request.

## Find something to do

- Issues labeled [`good first issue`](https://github.com/adam-atomic-git/clear-replies-atomic/labels/good%20first%20issue) are small. Each one says which file to open and how to check the result.
- Leave a comment before you start, so two people don't do the same work.
- For anything bigger, open an issue first and describe what you want to change.

## Run it

You need a shell (`sh`). The tests don't call Claude and cost nothing:

```
git clone https://github.com/adam-atomic-git/clear-replies-atomic
cd clear-replies-atomic
sh tests/test.sh
```

To try your copy in Claude Code, start it with `claude --plugin-dir .` from this folder.

`python3 evals/run.py` measures the replies with a real Claude and uses your account. You don't need it for a pull request.

## Where things are

| Folder | What it holds |
|---|---|
| `rules/` | What Claude is told at each level, and the one-line reminders |
| `scripts/` | The script the hooks call, which also saves the level |
| `hooks/` | When Claude Code calls the script |
| `skills/` | How Claude changes the level when you ask |
| `tests/` | Checks of the script, without Claude |
| `evals/` | Questions with the facts each reply must keep |

## Rules for the project

- The script runs with plain `sh`, needs nothing installed and never uses the network.
- A shorter reply that loses a "not", an exception or a warning is a bug.
- The wording in `rules/` was measured. To change it, open an issue first with a real reply that shows the problem.

## Send a pull request

- One change per pull request.
- Show the output of `sh tests/test.sh`.
- Leave the version number alone. It changes at release time.
- Code written with an AI is fine if you ran it and can explain it.

Your contribution is published under the [MIT license](LICENSE), like the rest of the project.
