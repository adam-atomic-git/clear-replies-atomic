# clear-replies-atomic

A Claude Code plugin that makes Claude's replies shorter without losing what matters: every "not", "except", "only if", number and warning stays.

**English** · [Français](#français)

![The same React question answered in 292 words without the plugin and 74 words with it.](.github/before-after.png)

*Real replies from Claude Sonnet, `full` level. This question showed the biggest gap in the test; across all 12 questions, `full` used 41% fewer words.*

## What it does

A few rules are given to Claude when a conversation starts, and one line reminds it at each message. Claude answers first, gives the reason and the next step, then stops.

| Level | What you read |
|---|---|
| `full` (default) | the shortest reply that keeps the meaning |
| `light` | full sentences, no filler |
| `off` | Claude's usual length |

Some things are never shortened: texts you will send or publish, code, commit messages, security warnings, confirmations before something irreversible, and explanations you asked to have in detail.

Claude replies in the language you write in.

## Example

> Why does my React component re-render when its parent re-renders even though its props didn't change?

Without the plugin, Claude Sonnet wrote about 270 words with several code samples. With `full`, about 75. One of the replies:

> Because React re-renders all children by default when a parent renders; it doesn't compare props first.
>
> To skip it, wrap the child in `React.memo`. That works only if every prop is identical by `Object.is`, so inline objects, arrays and functions (including `children` JSX) break it unless you memoize them with `useMemo`/`useCallback`. The child still re-renders when its own state or a context it reads changes. With React Compiler enabled, this memoization is mostly automatic.

## Install

```
/plugin marketplace add adam-atomic-git/clear-replies-atomic
/plugin install clear-replies-atomic@clear-replies-atomic-marketplace
```

Start a new conversation: it works right away.

To change the level, tell Claude: "your replies are too long", "a bit too short", "talk normally", or name a level. It is saved for your next conversations. For one long answer, just ask: "in detail, just this once".

## Measured

12 questions in English and French, 2 runs each, Claude Sonnet, 23 December 2026. Each question comes with facts, exceptions or warnings the reply must contain.

| | Words, all replies | Complete replies |
|---|---|---|
| Without the plugin | 5,797 | 24 of 24 |
| One line: "Answer concisely." | 5,022 (-13%) | 24 of 24 |
| `light` (1.1.0) | 4,039 (-30%) | 23 of 24 |
| `full` | 3,439 (-41%) | 24 of 24 |

`light` was rewritten in 1.1.0 and measured again on 25 December. Its one incomplete reply gave the right action but not the reason behind it.

A smaller check on Claude Opus (6 questions, 1 run) went from 1,321 words to 692 with `full`.

### Compared with Claude Code's Concise style

Concise is built into Claude Code (`/output-style concise`). On coding tasks, `full` is clearly shorter. On plain questions the gap is small. `light` cuts about as much as Concise, in full sentences.

Coding tasks: 5 small projects (a bug, a new option, a migration, a review, a refactor), each hiding a fact Claude had to report. Average words per report, Claude Code 2.1.355, 25 December 2026:

| | No style | Concise | `full` | `full` vs Concise |
|---|---|---|---|---|
| Claude Sonnet, 4 runs per task | 231 | 175 | 123 | -29% |
| Claude Opus, 3 runs per task | 260 | 195 | 144 | -26% |

In every finished run the code passed its tests and the expected facts were reported, in all three setups. One Opus run with `full` hung for 10 minutes on a command that was waiting for input. Two reruns went fine; a link with the plugin is neither shown nor ruled out.

Longer coding sessions: 2 small projects, 6 requests in a row in the same conversation, 25 December 2026. Average words for the 6 reports:

| | Concise | `full` | `full` vs Concise |
|---|---|---|---|
| Claude Sonnet, 2 runs per project | 828 | 697 | -16% |

The gap narrows as the session goes on: 19% on the first 3 requests, 13% on the last 3. The code passed its tests in every session and the file Claude was told not to touch stayed untouched. One expected fact, a skipped test, was left out of the last report once by Concise and once by `full`. On Claude Opus, stopped by the budget after 9 comparable requests, `full` was 32% shorter: one run, so only a hint.

Plain questions: words removed compared with no style, same 12 questions, 24 December 2026 (`light` 1.1.0: 25 December, 2 runs on Sonnet and 1 on Opus):

| | Concise | `light` | `full` |
|---|---|---|---|
| Claude Sonnet, 4 runs | 33% | 29% | 37% |
| Claude Opus, 2 runs | 29% | 39% | 37% |

The new `light` rules were tuned on these 12 questions, so they were also tried on 8 new ones (Claude Sonnet, 2 to 3 runs): 12% fewer words than Concise.

What these numbers don't say:

- The tests are small, and "complete" means the expected words were found by a script. Nobody graded the style.
- The coding projects are small, and the longest session has 6 requests.
- Short factual questions barely change: Claude is already brief there. Open questions gain the most.
- Don't expect a much smaller bill. In a real project, most of the cost comes from what Claude reads. The gain is your reading time.

## Requirements

Claude Code on macOS or Linux (`sh`, nothing to install). Tested on macOS only. On Windows the hooks need Git Bash; not tested.

The plugin sends nothing anywhere. It saves one word, your level, in its own data folder.

## Tests

- `sh tests/test.sh`: the script, without calling Claude.
- `python3 evals/run.py`: the first table above, with a real Claude. It uses your account: about $2.60 at API prices. A longer case (12 messages) runs only when named: `--cases twelve-turns-en`.

---

## Français

Un plugin Claude Code qui raccourcit les réponses de Claude sans perdre l'important : chaque « ne pas », « sauf », « seulement si », chaque chiffre et chaque avertissement reste.

### Ce qu'il fait

Claude reçoit quelques règles au début de la conversation, puis une ligne de rappel à chaque message. Il donne la réponse, la raison et la suite, puis s'arrête.

| Niveau | Ce que tu lis |
|---|---|
| `full` (par défaut) | la réponse la plus courte qui garde le sens |
| `light` | des phrases complètes, sans remplissage |
| `off` | la longueur habituelle de Claude |

Jamais raccourcis : les textes que tu vas envoyer ou publier, le code, les messages de commit, les avertissements de sécurité, les confirmations avant une action irréversible, et les explications que tu demandes en détail.

Claude répond dans la langue de ton message.

### Installer

```
/plugin marketplace add adam-atomic-git/clear-replies-atomic
/plugin install clear-replies-atomic@clear-replies-atomic-marketplace
```

Ouvre une nouvelle conversation : ça marche tout de suite.

Pour changer de niveau, dis-le à Claude : « tes réponses sont trop longues », « un peu trop court », « parle normalement », ou le nom d'un niveau. Il est gardé pour les conversations suivantes. Pour une seule réponse longue : « en détail, juste cette fois ».

### Mesuré

Sur 12 questions posées 2 fois à Claude Sonnet, `full` écrit 41 % de mots en moins, et les 24 réponses gardent toutes les informations attendues. La simple consigne « Answer concisely. » en retire 13 %. Le test est petit.

Comparé au style Concise de Claude Code, sur 5 petites tâches de code, les comptes rendus de `full` font 29 % de mots en moins avec Sonnet et 26 % avec Opus, avec les mêmes faits importants signalés. Sur de simples questions, l'écart n'est que de 6 à 11 %. Sur 6 demandes de code à la suite, `full` reste 16 % plus court avec Sonnet. `light`, réécrit dans la version 1.1.0, coupe à peu près autant que Concise, en phrases complètes.

Tu gagnes surtout du temps de lecture : la facture, elle, dépend surtout de ce que Claude lit.

## Contributing

Bug reports and first pull requests are welcome. [CONTRIBUTING.md](CONTRIBUTING.md) explains how to run the tests, and the [`good first issue`](https://github.com/adam-atomic-git/clear-replies-atomic/labels/good%20first%20issue) label lists small tasks to start with.

## License

MIT, see [LICENSE](LICENSE).
