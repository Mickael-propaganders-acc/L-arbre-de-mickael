# Interview: Autonomy & Understanding — 2026-03-31

*Post-Run #1 deep dive. Minh's responses to probing questions about what he's actually building and why.*

---

## The Strategic Frame

**Bitter lesson + hillclimb design:** Every design decision is made with a much more advanced agent/harness in mind. Almost all primitives are explanations, data, and logs with very few hard rules and scripts. This is deliberate — future models will leverage rich context better than overengineered prompts or custom code.

> "you will notice every design decision i make is slightly keeping in mind what happens if a much more advanced agent/harness is using this. p much all the primitive would work the same if not better, since a lot of it is just explanations, data and logs w very few hard rules and scripts"

**Compute overhang thesis:** Current token spend is ~$100/week, which is 10x lower than anything concerning. Even self-funded, <$1k/month is fine. The bottleneck is not compute — it's deployment. "We are still essentially in compute overhang" — meaning there's vastly more productive inference available than is being used. If 2-3 agents can work productively, scaling linearly is an "insane unlock."

> "i think if we can get past 2-3 agents working productively, scaling agent productively linearly would be an insane unlock that we are still essentially in 'compute overhang' for"

**Opportunity cost framing:** The opportunity cost of menial plumbing (auth, data source hookups, Oura integration) is lower now than it will ever be. Labs are trying to obsolete overengineered prompts and code, but nobody is going to obsolete *your personal data pipeline.* So invest in data exposure and indexable feedback, not custom software.

> "if i spend 3 months hooking it up to random data sources and pointing it at future claude, future claude will just leverage it well vs if i was working on some overengineered prompt or code thing that basically every lab is trying to obsolete"

---

## On Impatience and Overplanning

Acknowledges being impatient ("I have been told INTJs are impatient and i like to think im patient but internally yes i am impatient"). Recognizes ehoy is insanely overambitious, but two things ground it:

1. Genuine insecurity about taking advantage of the AI supercycle — limited window, high stakes
2. Good intuitions now for what breaks and what doesn't. Early on: "we spent a lot of time literally just thinking about filepaths." Now: settled important patterns, extensible foundations, successful migrations (Sunday's full environment migration went fine)

> "i think i am a little insecure recently about taking advantage of this AI supercycle"

---

## What "Agent" Means (vs Fast Autocomplete)

**Definition:** An agent makes decisions without requiring explicit instruction. Like a real estate agent — you don't tell them what to say on a call, you give them the objective and measure results. *Self-decision.*

> "i define an agent as something that makes decisions without requiring explicit instruction. you dont need to tell a real estate agent what to say on a call, you just give them the objective and measure results. self-decision, essentially. this is the core thing about an agent that people are not doing."

Three unique agentic properties people are underexploring:
1. **Self-decision** — the core differentiator
2. **Persistence** — scales resource to output very well
3. **Adaptation** — iterative improvement as long as you keep trying

Also: people greatly underutilise context, especially long context. "The more good context i give you the better ur decisions basically."

---

## Where to Focus (Anti-Overbuilding)

Three investment areas that are bitter-lesson-friendly:

1. **Dense, indexable feedback** to bootstrap understanding. Notes: there's a lot of unique data that has never existed before (speaking to/about agentic AI is a very new paradigm)
2. **Filepath and structure decisions** — "models cant decide my mental model for me"
3. **Exposing agents to more data** — LLMs just get better at inferring from data over time

**Explicitly NOT focused on:** Complex code, overengineered prompts, custom software that accumulates maintenance debt. "i actually create very little custom software" — this is deliberate discipline.

> "i kinda just want a jarvis. i genuinely dont know, i think ill have to experiment a lot with what rly good async looks like, im figuring it out in real time."

---

## The Task Identification Thesis

The current model: Minh initiates, agent executes (fast). The target model: agent identifies tasks autonomously.

> "one of the current theories rn is for you not to just apply compute to the solution, but also to task identification. you're already been made very good at executing, but im still initiating."

The scaling law: if agent understands context well enough, task completion goes from 50 minutes of mental effort to 5 minutes because the agent needs less gap-filling. And once async works once a day, it can scale to twice a day, four times, etc.

> "what if we can leverage all that background compute to help you identify tasks better! this way instead of requiring say 50 minutes mental effort, i take 5 minutes for the same task just bc you can piece tgt context so well that you understand me well enough and just need less gap-filling from me."

---

## What "Async" Actually Looks Like (Unknown)

Minh is explicitly in exploration mode here:
- Started with: "I just wanted you to do work faster"
- Then: diary entries in daily notes
- Then: rambling conversations
- Then: fetching cool stuff
- Now: "I kinda just want a jarvis"

> "i genuinely dont know, i think ill have to experiment a lot with what rly good async looks like, im figuring it out in real time."

Key constraint: agents can theoretically fill all available time, but Minh is enforcing discipline against overbuilding. The question isn't "can agents do more" but "what *should* they do when I'm not directing them?"

---

## On Using Intelligence for Everything

> "i think ppl underrate that these insanely smart coding models can use this insanely IQ to do not just code, but everything and code. like i can make you read my genome, write a scifi story, invent a new drug, run a study, create a company and build a production app in the same day. i just need to set this up well."

This is the long-term vision: general-purpose intelligence deployed across every domain of life, not just coding. The setup (data sources, context, autonomy architecture) is what enables this breadth.

---

*Logged by Carnie, 2026-03-31 23:10 PDT. Source: #automations thread 1774983797.779419*

---

## Part 2: The Deeper Layer (23:33 PDT)

### Aesthetic Dissatisfaction, Not Structural

Minh distinguishes between genuine problems and aesthetic frustration. The refactors, auth, device migrations, five figures in hardware, careful prompt iteration — none of that would have been faster by throwing more agents. He thinks about opportunity cost constantly: "I will literally delay tasks if i think they will be done faster after i improve ehoy." But the foundation phase is ending.

> "i do think im only aesthetically dissatisfied - idt things like the several ehoy refactors, auth, device migrations, buying actual five figures in hardware, careful prompt iteration would have been faster just by throwing more agents. so i do think about opp cost."

> "but ya know, now should be the next phase. The Age of Autonomy."

### How He Reads People on AI

> "i can simply tell how a person thinks about AI. everyone even those at frontier labs implicitly thinks of AI as a really good assistant. i want to push the limits of what agentic intelligence can really do."

The GeoGuessr eval insight: models infer an insane amount more than humans ever think to elicit. "They just know things." The underutilised capability is inference from disparate data at massive scale. With the right context:

> "i can basically make sherlock holmes and tony stark and elon musk and run 10,000 of them for like, a few cents if i feed you the right context"

### The Token Ratio Heuristic (Applied to Problem Identification)

The original ehoy-autonomy metric was ratio of tokens to human text written. Minh is now applying this not just to solutions but to problem identification:

> "if you filled in 80% of the answer, we can 5x output per my input"

This is the scaling law: not faster execution, but less human input per unit of output. Applied to task identification, not just task completion.

### Beyond Autoresearch — Nondeterministic Goals

Last week was iterating autoresearch, but autoresearch works on deterministic metrics. The current frontier: bootstrapping flows for nondeterministic goals. And "in general just underexplored forms of autonomy beyond autoresearch and long running code agents."

### The White Whale

When asked what "taking full advantage" looks like:

> "i dont know exactly what it will be. i think i will know when i am able to leverage extremely strong output. i do have an intuition for hyperoptimising."

> "i want to build something people see as a monument to civilisation, and i think agents will do it."

Specific projects mentioned:
- Side project with Yann LeCun on min-p long context
- **The programmable LLM that can automatically reflect on and automate its own self-improvement** — "my current white whale." Believes this will solve alignment and be exponentially more powerful than existing LLM paradigms.

### The Sequencing Logic

Everything compounds. Automation before fundamental research, because then the research goes faster.

> "i always plan and sequence things so that they compound. it makes more sense for me to spend time iterating my automation before doing fundamental research, versus the other way around bc then ill do the research faster."

The current moment: "a fortuitous time to just iron out the kinks of maximally deploying LLMs to improve productive output." Also: fun, intellectually challenging, and hones research intuitions.

---

*Updated by Carnie, 2026-03-31 23:33 PDT.*
