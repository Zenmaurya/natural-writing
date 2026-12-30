# natural-writing

[![check](https://github.com/Zenmaurya/natural-writing/actions/workflows/check.yml/badge.svg)](https://github.com/Zenmaurya/natural-writing/actions/workflows/check.yml)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

A writing skill for AI assistants. It makes drafts in English, Hindi and Hinglish read like a specific person wrote them. It is one Markdown file, so it works as a Claude skill and as pasted instructions in other models.

> [!IMPORTANT]
> This is a writing-quality tool. It does not promise to pass AI detectors, and it has not been tested against any. [The research](docs/research.md) explains why nobody can promise that.

## Example

Before:

> Aaj ke digital yug mein, sahi cooler ka chayan karna atyant mahatvapurn hai. Humara 55 litre cooler na keval aapke ghar ko thanda rakhta hai, balki bijli ki bachat bhi sunishchit karta hai. ₹7,499 ki kifayati keemat mein, yeh style, comfort aur performance ka perfect combination hai. Toh intezaar kis baat ka? Aaj hi order karein!

After:

> 55 litre ka cooler, ₹7,499 mein. Ghar thanda rakhta hai aur bijli bhi bachata hai. Lena ho to aaj hi order kar dijiye.

English and Hindi examples are in [examples/before-after.md](examples/before-after.md).

## Install

### Claude Code

macOS, Linux or Git Bash:

```bash
git clone https://github.com/Zenmaurya/natural-writing.git
mkdir -p ~/.claude/skills
cp -r natural-writing/skills/natural-writing ~/.claude/skills/
```

Windows PowerShell:

```powershell
git clone https://github.com/Zenmaurya/natural-writing.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse natural-writing\skills\natural-writing "$HOME\.claude\skills\"
```

### Claude app

Download `natural-writing.skill` from [Releases](https://github.com/Zenmaurya/natural-writing/releases) and upload it where you manage your skills.

### ChatGPT, Gemini and others

Copy everything below the `---` header in [SKILL.md](skills/natural-writing/SKILL.md) into the instructions of a Custom GPT, Gem or project.

## Use

```text
/natural-writing Rewrite this product description: ...
```

You can also just ask for a blog post, caption or email. For the best result, give it two things: two or three paragraphs you wrote yourself, and one or two real details such as a price, a name or something that happened.

## How it works

1. It asks for real details and never invents them.
2. It follows your writing sample, if you give one.
3. It drafts from the point outward, without a generic introduction.
4. It removes common AI patterns, with separate rules for Hindi and Hinglish.
5. It checks that numbers, names, dates and quotes did not change.

It deliberately avoids typos, hidden characters and look-alike letters.

## What the research says

- Asking a model to copy a human style does not remove its grammatical habits.
- Many detectors miss text from humanizer tools, but detectors trained on such text can catch it.
- In one 2026 audit, all 11 commercial humanizers changed or dropped facts or quotes.
- Detectors also make mistakes on human writing, and results vary by tool, language and length.

Sources, numbers and gaps are in [docs/research.md](docs/research.md).

## Limits

- The three examples were written and rewritten by the AI that drafted this skill. They are not an independent evaluation.
- It has not been tested in ChatGPT, Gemini or other models.
- If your school, client or publisher requires you to disclose AI use, disclose it.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Hindi and Hinglish patterns are especially welcome.

## License

[MIT](LICENSE). The pattern list was informed by Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), an advice page by WikiProject AI Cleanup, and is written here in different words.
