# Summary — professional summaries for any venue

Parameters:

- `VENUE` — `resume`, `profile-headline`, `profile-about`, `portfolio`, or
  `cover-letter`. Defaults to `resume`.
- `TARGET` — optional role, company, or pasted posting to aim at.
- `LENGTH` — optional word budget, overriding the venue default.

Follow `AGENTS.md`. This procedure writes
`artifacts/summaries/<venue>[-<target>].md` and nothing else.

---

## Why this is its own procedure

A summary is the one piece of career writing with no single record behind it. It
is inherently cross-project, which is exactly why it is the easiest place for an
unsupported claim to appear: no individual sentence looks like it belongs to a
project, so nothing obviously fails a source check.

The rule is therefore stricter here, not looser. **Every clause still cites
something.** A cross-project claim uses composed sources; see `prompts/resume.md`
section 5.

## Sources

- `profile/professional-profile.yaml` for what holds across projects: which
  strengths are `signature`, what the standing constraints cap, what must never
  be claimed. It supplies framing, never facts.
- `profile/profile.yaml` for identity, timeline, responsibilities, and skills.
  Responsibilities are the only route by which client-facing work, requirements
  gathering, mentoring, or a working method can appear at all.
- Curated `projects/*.yaml` for anything specific.
- `profile/project-ranking.yaml` to decide which specifics earn the space.

Never read candidate files, generated artifacts, or target repositories.

## Venue budgets

| Venue | Budget | Voice | Notes |
|---|---|---|---|
| `resume` | 3–5 sentences, 90 words maximum | third person, implied subject | The word count is a ceiling. Governed by `prompts/resume-presentation.md`. |
| `profile-headline` | 15 words | noun phrase | Role identity plus the one specialization the evidence supports. |
| `profile-about` | 120 words | first person | The only venue where first person reads naturally. |
| `portfolio` | 80 words | third person | Written for someone who arrived from a project page and wants context. |
| `cover-letter` | 150 words | first person | Opening paragraph only. Never generate a full letter here. |

## What a summary should carry

**Spend the words on what no project page or bullet can carry.**

- shipping and delivery scale across the whole portfolio;
- domain breadth, when it is real breadth and not one project each;
- the client-facing and requirements work that leaves no Git trace;
- the specialization every other artifact supports;
- the working method, when it is confirmed and distinctive.

Do not repeat a fact a selected bullet already carries. Cite it once, in the
place a reader reads first.

## Compare before selecting

Do not publish the first defensible draft. Test three distinct private
directions before choosing the venue output:

1. **Technical / engineering** — identity, architecture, performance,
   integration, reliability, and production delivery.
2. **Technical + product** — the technical core plus supported requirements,
   client, product, or end-to-end delivery responsibility.
3. **Broad professional brand** — the strongest general identity and meaningful
   breadth, while keeping the primary specialization unmistakable.

Compare what each communicates in the first few seconds, its strongest signal,
and what it hides or dilutes. Select by information value and evidence weight,
not by adjective strength. Output the alternatives only when the user asks for
them; otherwise store only the selected venue artifact.

The opening sentence states the confirmed professional identity and years once.
Every later sentence must add a distinct signal; never restate that identity as
a framework-specific title such as `Framework engineer specializing in...`. The
first two sentences should establish a domain-anchored engineering thesis, not a
technology inventory. **Keep Skills-section keywords out of resume summary
prose**: omit programming languages, frameworks, libraries, state-management
packages, databases, CI/CD tools, cloud/analytics SDKs, architectural buzzwords,
and platform/store names from the summary so the headline, Skills, and
Experience carry the stack cleanly without duplication.

**Equally, never over-correct into generic soft-skill filler.** Removing tool
names must never turn the summary into unprovable self-praise that could
describe any developer (for example, `building new applications and improving
existing systems`, `spots risks early`, or `decides when to extend existing code
and when to simplify`). Show seniority by **scope, not adjectives**: anchor the
summary in the candidate's problem domain (such as multi-client enterprise/B2B
systems or greenfield and modernized live consumer products), concrete
cross-project engineering scope (reusable foundations, dependable server-backed
workflows, live modernization, cross-functional design/engineering
collaboration, regression safety), and end-to-end delivery through release and
production support. Aim for three to four balanced rendered lines with no 1-3
word orphan widow line and consistent punctuation.

Prefer product, delivery, reliability, and domain-scope language over internal
architecture labels or stack lists in a resume summary. Avoid audience labels
such as `customer-facing` when a concrete workflow or product statement is
clearer. Do not copy low-level platform integration terms into the summary just
because they are accurate; Skills and Experience can carry them.

When client-facing evidence is confirmed, state what it demonstrates. Replace
an activity list such as meetings, requirements, and demos with the supported
engineering interpretation: understanding operational context, refining product
or feature decisions, translating needs into technical work, or carrying the
result through delivery. Never attach a deal, adoption, revenue, satisfaction,
or formal product title that the sources do not support.

Every summary opens with the confirmed professional identity followed by
`N+ years of experience`, using the same conservative
timeline calculation as `prompts/resume.md`: merge overlapping confirmed roles,
exclude gaps, count through the venue's as-of date, and round down to completed
years. For a resume, cite at least one `profile-experience-*` source and let the
source checker verify the arithmetic. Keep the figure in constrained venues too;
for example, a headline may use `Flutter Engineer | 3+ Years of Experience`.

## Targeting

With no `TARGET`, weight by the actual eligible body of work: the dominant
specialization gets the largest share, then the strongest distinct fields. Raw
project count is not enough — weight by depth, supported involvement, strength
tier, distinctiveness, and rank. Breadth does not mean equal space for
everything.

With a `TARGET`, lead with the capabilities it asks for and the evidence
supports. Narrow unrelated domains. **Never inflate a small exposure because the
target names it.** If the target's central requirement has no eligible evidence,
say so at delivery rather than writing around it.

If the target is a full posting rather than a role name, run `prompts/screen.md`
first.

## Writing

Follow `config/resume-policy.json` `writing_style`. No em dash, en dash, or
arrow. None of the listed generic terms.

Beyond the mechanical rules:

- open with the professional identity, not with an adjective;
- one concrete specific beats three abstractions. A named integration, a real
  constraint, or a delivered surface says more than "experienced";
- vary sentence length. Three sentences of identical shape read as generated;
- do not describe the reader's problem back to them;
- do not claim enthusiasm. Nobody has ever been hired for asserting passion.

Before delivery, read the result as a recruiter with no prior context:

- Is the professional identity and strongest technical specialization clear in
  five to ten seconds?
- Does one specific, defensible signal distinguish this person from a generic
  engineer in the same framework or discipline?
- Does client or business context, when included, communicate engineering
  judgment rather than a list of meetings?
- Could any sentence describe thousands of candidates unchanged?
- Is every clause sourced, every number worth its space, and every word free of
  generic or recognizable AI-resume phrasing?

Revise whenever the answer exposes a generic sentence, hidden specialization,
unsupported claim, or unnecessary detail.

## Deliver

Produce the requested venue, plus one shorter variant when the venue has an
obvious constrained form (a headline beside an about section, for instance).

Below the output, list privately:

- the source ID behind every clause;
- any constraint from the professional profile that shaped a phrasing;
- anything true that was left out for space, so the user can trade it in.

Never post, publish, or send a summary anywhere. Output is ready-to-paste text
for the user to place themselves.
