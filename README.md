# clear-replies-atomic

A Claude Code plugin that makes Claude's replies shorter without losing what matters: every "not", "except", "only if", number and warning stays.

**English** · [Français](#français)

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
| `light` | 4,557 (-21%) | 24 of 24 |
| `full` | 3,439 (-41%) | 24 of 24 |

A smaller check on Claude Opus (6 questions, 1 run) went from 1,321 words to 692 with `full`.

What these numbers don't say:

- The test is small, and "complete" means the expected words were found by a script. Nobody graded the style.
- Short factual questions barely change: Claude is already brief there. Open questions gain the most.
- Don't expect a much smaller bill. In a real project, most of the cost comes from what Claude reads. The gain is your reading time.

## Requirements

Claude Code on macOS or Linux (`sh`, nothing to install). Tested on macOS only. On Windows the hooks need Git Bash; not tested.

The plugin sends nothing anywhere. It saves one word, your level, in its own data folder.

## Tests

- `sh tests/test.sh`: the script, without calling Claude.
- `python3 evals/run.py`: the measurement above, with a real Claude. It uses your account: about $2.60 at API prices. A longer case (12 messages) runs only when named: `--cases twelve-turns-en`.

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

Sur 12 questions posées 2 fois à Claude Sonnet, `full` écrit 41 % de mots en moins, et les 24 réponses gardent toutes les informations attendues. La simple consigne « Answer concisely. » en retire 13 %. Le test est petit. Tu gagnes surtout du temps de lecture : la facture, elle, dépend surtout de ce que Claude lit.

## License

MIT, see [LICENSE](LICENSE).
