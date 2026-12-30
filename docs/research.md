# Research notes

How AI-written text is detected, how reliable that is, and what it meant for this skill. Collected on 30 December 2026.

The last column of the [source table](#sources) says how much of each source was read. Several papers were read only as abstracts.

## 1. How detection tools work

| Method | What it looks at |
|---|---|
| Perplexity | How predictable the text is to a language model. Low is treated as a sign of AI. |
| Burstiness | How much perplexity varies across the document. |
| Trained classifier | A neural network that learned from labelled human and AI text. |
| Probability curvature | How the text's probability changes after small edits (DetectGPT). |
| Two-model contrast | The scores of two related language models compared (Binoculars). |
| Watermark | A statistical pattern added while the text is generated (SynthID-Text). |

Perplexity and burstiness are often presented as the whole story. GPTZero says it moved to a deep learning architecture in autumn 2023 [1]. A 2026 study of Czech text found that current detectors work without relying on perplexity [2].

Two vendors describe their systems in some detail:

- Turnitin scores each sentence from 0 to 1 in context. The document score is the share of sentences above a threshold. It does not display scores below 20%, and depending on the language it does not process documents with under 300 words of evaluated text [3].
- Pangram trains on human documents paired with AI versions matched for style, tone and content. It then searches for human text it wrongly flags and retrains on it [4].

## 2. Signs in the writing

Wikipedia's volunteer guide [5] is the most detailed public list we found. It is advice, not policy, and it warns that human writing can show the same signs. Grouped by strength (the grouping is ours):

- Near-certain traces of a chatbot: leftover replies to the user, unfilled placeholders, internal markup such as `contentReference[oaicite:1]`, and `utm_source=chatgpt.com` in links. The link tag shows ChatGPT was used, not that it wrote the text.
- Strong signs: invented references, several dead links, invalid DOIs or ISBNs.
- Style signs, weak alone: inflated importance, stock vocabulary, "not just X, but Y", reflexive groups of three, "-ing" clauses that add empty analysis, vague attribution, formulaic endings.

Two studies measure this:

- Across more than 15 million PubMed abstracts, "delves" appeared 28 times more often in 2024 than expected, "underscores" 13.8 times and "showcasing" 10.7 times. The authors estimate at least 13.5% of 2024 abstracts were processed with a language model [6].
- Instruction-tuned models used present participle clauses at 2 to 5 times the human rate and nominalizations at 1.5 to 2 times [7].

## 3. How reliable detectors are

A University of Chicago study tested three commercial detectors on about 2,000 human passages and AI versions of them [8]:

| Detector | AI text missed | Human text wrongly flagged |
|---|---|---|
| GPTZero | about 0–2% | below 1% |
| Pangram | 2–4% | below 1%, close to 0 |
| Originality.ai | 10–40%, depending on the model | below 1% |

All three lost accuracy on passages under 50 words.

Other results are less favourable:

- RAID, with over 6 million generations, found detectors easily fooled by adversarial attacks, sampling changes, repetition penalties and unseen models [9].
- In 2023, seven detectors flagged 61% of TOEFL essays by non-native English writers as AI on average [10]. The 2026 Czech study found no systematic bias of this kind [2], so the result depends on the detectors and the language.
- OpenAI withdrew its own classifier in 2023. It had caught 26% of AI text and wrongly flagged 9% of human text on OpenAI's challenge set [11].

People can be good at this too. The majority vote of five frequent users of language models misjudged 1 of 300 articles [12].

### Hindi and Hinglish

- A 2024 study tested five detection techniques on AI-generated Hindi text and ranked 26 models by detectability [13].
- IndicDetect (2026) found that supervised detectors do well on familiar data, while training-free methods degrade under unseen generators and attacks. Hindi showed the largest drop under attack among Hindi, Telugu and Tamil [14].
- We found no study of detectors on Hinglish.

## 4. Does "humanizing" work?

- Prompting is not enough. Models were given a human sample and told to continue in the same style. A classifier using grammatical features mistook only 4.2% of their texts for human ones [7].
- Imitating a person is hard. Across more than 400 authors, models came close in news and email but struggled with informal blogs and forums [15].
- Humanizers beat some detectors. A study of 19 tools found many detectors failed, and also showed a detector trained to withstand them [16]. Its authors work on Pangram, a commercial detector.
- Humanizers damage facts. All 11 commercial tools in an October 2026 audit changed or dropped a number, date, name or quote in 35–65% of the documents that contained one [17].
- They flatten voices. Each of four popular humanizers added its own distinct style, and rewriting blurred the differences between varieties of English [18].

## 5. What this meant for the skill

| Finding | Decision |
|---|---|
| Generic content is part of what gives AI text away | Ask for real details before drafting |
| Models drift to a dense, noun-heavy style | Prefer verbs and drop "-ing" tails |
| Humanizers change facts | Compare numbers, names and quotes with the original |
| Humanizers impose one style | Follow the writer's sample even against the default rules |
| Detectors vary and change | Make no promise about passing them |

That these decisions improve the writing is our judgement. It has not been measured.

## Sources

| # | Source | What was read |
|---|---|---|
| 1 | [GPTZero: How AI detectors work](https://gptzero.me/news/how-ai-detectors-work) (vendor) | Most of the page |
| 2 | [Al Ali et al., 2026](https://arxiv.org/abs/2602.05769) | Abstract |
| 3 | [Turnitin AI writing detection FAQ](https://guides.turnitin.com/hc/en-us/articles/28477544839821-Turnitin-s-AI-writing-detection-capabilities-FAQs) (vendor) | Most of the page |
| 4 | [Pangram: How it works](https://www.pangram.com/research/how-it-works) (vendor) | Full page |
| 5 | [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) | Most of the page |
| 6 | [Kobak et al., Science Advances 2025](https://arxiv.org/abs/2406.07016) | Abstract; word ratios from a search summary |
| 7 | [Reinhart et al., PNAS](https://arxiv.org/html/2410.16107v2) | First part of the paper |
| 8 | [Jabarian and Imas](https://www.nber.org/papers/w34223), via [Chicago Booth Review](https://www.chicagobooth.edu/review/do-ai-detectors-work-well-enough-trust) | The Booth article, not the paper |
| 9 | [Dugan et al., RAID, ACL 2024](https://arxiv.org/abs/2405.07940) | Abstract |
| 10 | [Liang et al., 2023](https://arxiv.org/abs/2304.02819) | Abstract; percentages from a search summary |
| 11 | [OpenAI classifier announcement](https://openai.com/blog/new-ai-classifier-for-indicating-ai-written-text/) | Search summary |
| 12 | [Russell et al., ACL 2025](https://arxiv.org/abs/2501.15654) | Abstract |
| 13 | [Kavathekar et al., EMNLP Findings 2024](https://arxiv.org/abs/2407.15694) | Abstract |
| 14 | [Devalla et al., IndicDetect, 2026](https://arxiv.org/abs/2608.29919) | Abstract |
| 15 | [Wang et al., EMNLP Findings 2025](https://arxiv.org/abs/2509.14543) | Abstract |
| 16 | [Masrour et al., DAMAGE, 2025](https://arxiv.org/abs/2501.03437) | Abstract |
| 17 | [Wang et al., 2026](https://arxiv.org/abs/2611.00359) | Abstract |
| 18 | [Ye et al., 2026](https://arxiv.org/abs/2612.43079) | Abstract |

Methods in section 1: [DetectGPT](https://arxiv.org/abs/2301.11305) and [Binoculars](https://arxiv.org/abs/2401.12070) (abstracts), [SynthID-Text](https://ai.google.dev/responsible/docs/safeguards/synthid?hl=en) (search summary).
