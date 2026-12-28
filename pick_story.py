#!/usr/bin/env python3
"""Augaster AI Digest story picker.

Searches the web for the single most useful AI story for small-business owners from
the past three days and writes it as story.json for make_episode.py:

  python3 pick_story.py --out story.json
  python3 make_episode.py --story story.json
  python3 pick_story.py --beat security   # force a beat (see BEATS)

Topics rotate through BEATS (one beat per news episode, in order) so the feed
covers the whole AI world, always through a small-business lens. If nothing in
the beat qualifies, it falls back to the best story on any beat.

Needs ANTHROPIC_API_KEY. Skips stories already covered in episodes/ and anything
involving Oracle, Wipro or a Wipro client.
"""
import argparse, datetime, json, os, re, sys
from urllib.parse import urlparse

import anthropic

from make_episode import BLOCKED, EPISODES, call, slugify

# Rotating topic beats. Every story still has to matter to a small-business owner.
BEATS = {
    "tools": "a new AI tool, feature, price change or free tier a small business can use now",
    "big-tech": "a move by OpenAI, Google, Microsoft, Apple, Meta, Anthropic or Amazon that changes what businesses or their customers can do",
    "industry": "AI arriving in one specific industry: retail, restaurants, real estate, healthcare clinics, legal, home services/trades, fitness, salons, or marketing agencies",
    "security": "AI scams, deepfakes, voice-cloning fraud, phishing or data-leak risks that hit businesses, with what to do about them",
    "rules": "a new AI law, regulation, court ruling, copyright or privacy rule that affects how businesses may use AI (no election or party politics)",
    "creative": "AI for marketing content: image, video, voice, music or design tools and platform changes for creators",
    "open-source": "open or local AI models and cheap self-hosted options that cut a small business's AI costs",
}


def next_beat():
    """Rotate by the number of news episodes made so far (Money Lab episodes don't count)."""
    n = sum(1 for d in os.listdir(EPISODES) if "moneylab" not in d and os.path.isdir(os.path.join(EPISODES, d)))
    return list(BEATS)[n % len(BEATS)]


SCHEMA = {
    "type": "object",
    "properties": {
        "title": {"type": "string", "description": "Plain headline, e.g. 'Perplexity launches Teammates, always-on AI agents'"},
        "slug": {"type": "string", "description": "2-4 lowercase words joined by hyphens"},
        "announced": {"type": "string", "description": "Date of the announcement, YYYY-MM-DD"},
        "why": {"type": "string", "description": "One sentence: why a small-business owner should care"},
        "sources": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "url": {"type": "string"},
                    "kind": {"type": "string", "enum": ["primary", "original_reporting", "roundup"],
                             "description": "roundup = digest, newsletter, aggregator or any page that only summarizes other outlets"},
                    "read": {"type": "boolean", "description": "true only if you opened this page with web_fetch and read the article text"},
                },
                "required": ["url", "kind", "read"],
                "additionalProperties": False,
            },
            "description": "2-4 sources: the primary source (company announcement) first, then independent coverage. At least two must not be roundups",
        },
        "names_off_limits": {"type": "boolean", "description": "true if any source page names Oracle, Wipro or a Wipro client, even in passing"},
        "runners_up": {"type": "array", "items": {"type": "string"}, "description": "Other candidates considered"},
    },
    "required": ["title", "slug", "announced", "why", "sources", "names_off_limits", "runners_up"],
    "additionalProperties": False,
}

# Known digests/aggregators: never count as a real source, whatever kind the model gives them.
ROUNDUP_HOSTS = ("aitoolsrecap.com", "aiweekly.co", "aienews.org", "ground.news")


def usable_urls(sources):
    """Source URLs the picker actually read, in order, without duplicates. Raises ValueError unless
    at least two are real (primary or original reporting): make_episode.py needs three claims confirmed by two sources,
    and a digest's one-line mention can't confirm them."""
    kinds = {}
    for s in sources:
        host = (urlparse(s["url"]).hostname or "").lower()
        if not s["read"] or not re.match(r"https?://", s["url"]):
            continue
        listed = any(host == h or host.endswith("." + h) for h in ROUNDUP_HOSTS)
        kinds.setdefault(s["url"], "roundup" if listed else s["kind"])
    real = [u for u, k in kinds.items() if k != "roundup"]
    if len(real) < 2:
        raise ValueError(f"picker returned fewer than two non-roundup sources it had read: {kinds}")
    return real + [u for u, k in kinds.items() if k == "roundup"]


SYSTEM = """You pick the story for the Augaster AI Digest, a 30-second video for small-business owners (local services, shops, consultants, small SaaS teams).

Search the web and pick the single most useful AI story announced in the given date window. Prefer:
- something a small business can use or should react to now (a new tool, feature, price change, free tier, policy or rule that affects them);
- concrete, checkable facts (what launched, who, price, availability);
- stories with a primary source (the company's own announcement or docs) and at least one independent report.
- this episode's beat, given in the request, when a qualifying story exists in it.
Avoid: funding rounds, research benchmarks, rumors, opinion pieces, stories already covered (listed below), and anything involving Oracle, Wipro, or any Wipro client company.
Good places to find leads: aitoolsrecap.com/ai-news-today, aiweekly.co/ai-news-today, ground.news, the OpenAI API changelog, Anthropic and Google announcements, Hugging Face trending, TechFundingNews, Crunchbase News.
Roundups and aggregators are leads only: always follow them to the underlying announcement, and check its date there. A story that a roundup presents as new but that was announced before the window is not eligible. Do not treat cumulative figures (total downloads, all-time stars) as daily or weekly numbers.
Return 2-4 sources you actually found: the primary announcement first, then at least one independent original report. At least two must be primary or original reporting; a roundup may only be an extra beyond those two, and must be labeled "roundup". The two real sources must each state at least three of the same key facts (what, who, when, price, availability), because every fact in the video has to appear in both. If a story has only one real article, pick a different story. Every URL must be a specific article or product page, not a home page.
Set "announced" to the date in the primary source.
Before returning, open each URL with web_fetch and keep only pages whose article text you could actually read; some sites block fetching. If fewer than two readable primary or original-reporting sources remain, find replacements or pick a different story.
Your searches and fetches are limited: keep at least four fetches for reading the final story's sources, and settle on a well-covered story early. Never return a page you have not opened as read=true.
The fact-checker rejects any story whose source pages name Oracle, Wipro or a Wipro client, even in passing (a partner or signatory list counts). If a page you read names one, set names_off_limits=true or, better, pick a different story."""


def covered_stories():
    out = []
    for d in sorted(os.listdir(EPISODES)):
        p = os.path.join(EPISODES, d, "script.json")
        if os.path.isfile(p):
            with open(p, encoding="utf-8") as f:
                out.append(f"{d}: {json.load(f).get('story', '')}")
    return out


def pick(client, today, since, covered, beat):
    focus = (f"This episode's beat: {beat}: {BEATS[beat]}.\n" if beat else
             "Any beat is fine; pick the single most useful story.\n")
    content = (f"Today is {today}. Pick the best story announced between {since} and {today}.\n{focus}\n"
               "Already covered (do not repeat):\n" + ("\n".join(f"- {c}" for c in covered) or "- none"))
    tools = [{"type": "web_search_20260209", "name": "web_search", "max_uses": 15},
             {"type": "web_fetch_20260209", "name": "web_fetch", "max_uses": 12}]
    print(f"searching AI news {since}..{today} (beat: {beat or 'any'})…", file=sys.stderr)
    story = call(client, SYSTEM, content, SCHEMA, tools=tools)

    # One line of printable text: the title ends up in GitHub's log, where a new line could start a command.
    story["title"] = " ".join("".join(c if c.isprintable() else " " for c in story["title"]).split())
    if story.pop("names_off_limits"):
        raise ValueError(f"sources name an off-limits company: {story['title']}")
    urls = usable_urls(story.pop("sources"))
    if BLOCKED.search(story["title"]) or any(BLOCKED.search(u) for u in urls):
        raise ValueError(f"picked an off-limits story: {story['title']}")
    story["urls"] = urls
    story["beat"] = beat or "any"
    return story


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="story.json")
    ap.add_argument("--days", type=int, default=3)
    ap.add_argument("--today", default=datetime.date.today().isoformat())
    ap.add_argument("--beat", choices=list(BEATS), help="force a beat (default: rotate)")
    ap.add_argument("--avoid", action="append", default=[],
                    help="headline already rejected in this run (repeat); also skips the beat and looks back a week")
    args = ap.parse_args()

    today = datetime.date.fromisoformat(args.today)
    since = today - datetime.timedelta(days=args.days)
    week = today - datetime.timedelta(days=max(args.days, 7))  # for fallbacks: slow weeks have few stories
    covered = covered_stories() + [f"rejected, do not pick: {t}" for t in args.avoid]
    client = anthropic.Anthropic()
    beat = args.beat or (None if args.avoid else next_beat())
    if args.avoid:
        since = week
    try:
        story = pick(client, today, since, covered, beat)
    except (ValueError, SystemExit) as e:
        if beat is None:
            raise SystemExit(str(e))
        print(f"warning: beat '{beat}' gave no usable story ({e}); trying any beat, past week", file=sys.stderr)
        since = week
        try:
            story = pick(client, today, since, covered, None)
        except ValueError as e2:
            raise SystemExit(str(e2))

    try:
        announced = datetime.date.fromisoformat(story["announced"])
        if not since <= announced <= today:
            print(f"warning: announced {announced} is outside {since}..{today}", file=sys.stderr)
    except ValueError:
        print(f"warning: unparseable announced date {story['announced']!r}", file=sys.stderr)

    story["slug"] = slugify(story["slug"]) or slugify(story["title"])
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(story, f, indent=2, ensure_ascii=False)
    print(json.dumps(story, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
