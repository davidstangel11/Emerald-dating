# Emerald Dating blog: how each post is made

The blog publishes 3 times a week (Monday, Wednesday, Friday). Each run adds one post.

## 1. Pick the topic
- Search the web for what men are searching and talking about in dating right now: Hinge, Bumble, Tinder, Raya and The League updates and features, dating app trends, seasonal moments (cuffing season, holidays, Dating Sunday, Valentine's Day, summer), viral dating terms, new studies and surveys.
- Choose one topic with clear search intent from our reader: a busy professional man (roughly 25 to 45) who wants to meet someone and spend less time on apps.
- Good formats: "how to" guides (Hinge prompts for men, best first photos, opening lines that get replies), explainers of a trend or feature, data-backed myth busting, comparisons (Hinge vs Bumble for men over 30), city guides (best first date spots in a big US city).
- Check `topics.md` and the existing `posts/` folder. Never repeat a topic or target the same main keyword twice. Rotate formats.
- Add the chosen topic and its main keyword to `topics.md`.

## 2. Write the post
- 1,000 to 1,600 words. Markdown in `posts/YYYY-MM-DD-slug.md` with the front matter fields shown in `build.py`.
- Title: include the main keyword naturally, under 65 characters when possible. Description: 140 to 160 characters, includes the keyword.
- Voice: David, founder of Emerald Dating, who has helped men with dating for over 10 years. Sincere, practical, warm, respectful. Short paragraphs. No fluff, no hype.
- Purpose: every post should help the reader spend less time on his phone and more time with people in person. Speak about the women he may meet, and about the dating apps themselves, with respect.
- How to describe the service (keep this accurate): Emerald Dating helps with the repetitive part of dating apps. That means personalized profile optimization, photo selection, an authentic bio and prompts, selective swiping based on the client's preferences, compatibility screening, help with a simple, respectful first hello, strategy and coaching, and ongoing feedback. The client takes over his own conversations early and plans his own dates. Never write that we run or manage conversations, message matches on an ongoing basis, write in the client's voice, book, plan or coordinate dates, put dates on a calendar, or that the client "just shows up". Never use "done for you" or "concierge". Avoid exaggerated promises and hard-sell language.
- Structure: a 2 to 3 sentence intro that names the problem, H2 sections, specific actionable advice, a short bottom line.
- Use real numbers only from sources you actually opened and checked this run, linked inline. Never invent statistics, studies, quotes or client stories.
- One natural mention of Emerald Dating near the end with this exact guarantee wording: **16+ new quality matches in your first 7 days after we rebuild your profile, or your money back.** Link to https://emerald.dating/?utm_source=blog&utm_medium=article&utm_campaign=SLUG. In that same closing paragraph, invite the reader to text David directly at (407) 718-9695 or book a quick call at https://calendar.app.google/fFkwJPWrZwZmasFW9 (one sentence, personal tone: he answers himself). The page template already adds a mid-article contact note, a call to action box and a mobile contact bar, so do not add another box.
- Link to 1 or 2 earlier posts on https://blog.emerald.dating when relevant.
- End every post with a `## Quick answers` section: three `### Question?` headings, each followed by a one paragraph answer of one to three sentences. Phrase the questions the way people type them into Google or ask an AI assistant, and answer only from what the post itself says. `build.py` turns this section into FAQ structured data.
- When a post is about one app, add the matching tag (Hinge, Tinder, Bumble) so the template links the right service page. Where it fits naturally, link once to a service page: /dating-app-management/, /hinge-management/, /tinder-management/, /bumble-management/ or /dating-profile-optimization/.
- If you edit an older post, set `updated: YYYY-MM-DD` in its front matter.
- House style rules: never use em dashes, en dashes or double hyphens (use commas, periods, colons or parentheses). `build.py` refuses to build if any appear. Do not make claims about anyone's personal attributes. Do not name or disparage real private people.

## 3. Publish
- Run `python3 build.py` (it fails loudly on style problems), check the generated page, then commit `posts/`, `topics.md` and `docs/` and push to `main`.

- Pricing is custom (no public prices). Never state plan prices, weekly rates or a dates guarantee in posts. The only guarantee is the profile results guarantee above, and it applies when we rebuild the client's profile.
