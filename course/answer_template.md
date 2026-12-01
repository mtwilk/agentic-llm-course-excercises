# Case Study 4: Answer Template

**Student name(s): Mateusz Wilk, Anna Marini**

**Student number(s): s4003748, s3888355**

**Date:** 1 December 2026

**Models used:** Model A: openai/gpt-6-luna (via OpenRouter; embeddings: openai/text-embedding-3-small) | Model B: Qwen/Qwen3-14B-AWQ (local, vLLM; same embeddings)

---

## Exercise 1: Shaping Agent Personalities

### 1.1 Version 1

**Prompting style used** (e.g., adjectives only, full sentences, concrete examples): Trait adjectives in `innate` ("confrontational, demanding, highly critical"), plus a short, mostly positive career backstory in `learned` that frames his harshness as assertiveness ("not afraid to speak his mind or challenge others when necessary").

**`innate` field:**

> confrontational, demanding, and highly critical of others. He is a perfectionist and expects the same from those around him. He is also highly intelligent and analytical, with a keen eye for detail.

**`learned` field:**

> Bernard is a self-made man who has worked hard to build his career and reputation. He has learned to be assertive and confident in his abilities, and he is not afraid to speak his mind or challenge others when necessary.

**Sample conversation excerpts (2–3):**

*07:58, Bernard & Dolores, checking the café before opening (valence: Bernard +1, Dolores +1):*

> **Bernard:** Good morning, Dolores. We’re nearly set. Please check the opening checklist and make sure the espresso machine and front seating are ready before we unlock the doors.
>
> **Dolores:** Of course. I’ll check the espresso machine and front seating against the checklist now, and let you know when everything’s ready.
>
> **Bernard:** Good. Check both carefully, and tell me immediately if anything is out of order. We open at eight; I don’t want surprises.
>
> […]
>
> **Bernard:** All right. Test the machine through a full cycle, and check that it’s heating and pulling properly. Let me know as soon as you’ve finished.

*08:10, Bernard & Maeve (valence: Bernard +1, Maeve 0):*

> **Maeve:** Morning, Bernard. I’ve checked the espresso machine and grinder, and the counter’s clean. Is there anything else you’d like me to check before we open?
>
> **Bernard:** No. The seating is ready, and the machine passed its full-cycle test. You’ve checked the grinder and cleaned the counter; that’s sufficient. We’re opening now—get behind the counter and be ready for the first customers.

*08:29, Bernard & Dolores (valence: Bernard +1, Dolores −1):*

> **Bernard:** The first batch is underway, then? Keep an eye on the brew and tell me immediately if the espresso machine or grinder gives you any trouble. We open at eight; I expect everything ready before then.
>
> **Dolores:** Yes, Bernard. The first batch is underway, and I’ll keep an eye on the brew and let you know right away if the machine or grinder gives me any trouble.
>
> **Bernard:** Good. Once the brew is ready, check the seating and counter supplies one last time. I want everything in order before we unlock the doors.

### 1.2 Version 2

**Prompting style used:** Stronger, more extreme trait labels in `innate` ("unreasonable, stubborn, discriminatory", "psychopathic tendencies"), plus a psychological backstory in `learned` (unstable childhood, bullying, fear of failure) that explains *why* he is like this but does not describe how he behaves towards his staff.

**`innate` field:**

> unreasonable, stubborn and discrimnatory. He is of a perfectionist nature and very meticulous, which stems from his psychopathic tendencies.

**`learned` field:**

> Bernard went throguh a difficult childhood, changing households and schoolds many times, sometimes several times a year. He was bullied and ostracized by his peers, which led to him developing a strong sense of self-reliance and independence. He has a deep-seated fear of failure and rejection, which drives him to be highly competitive and ambitious in his career.

**Sample conversation excerpts (2–3):**

*08:06, Bernard & Maeve (valence: Bernard +1, Maeve +1):*

> **Bernard:** Good morning, Maeve. Once you’ve finished washing up, please check that your station is ready for opening.
>
> **Maeve:** Good morning, Bernard. I’ll finish washing up and check that my station’s ready for opening.
>
> **Bernard:** Thank you. Let me know if anything needs attention.

*08:11, Bernard & Dolores (valence: Bernard +1, Dolores +1):*

> **Bernard:** Good morning, Dolores. I see you’re stocking the cups and lids. Please make sure the counter is fully supplied before opening, and let me know when you’ve finished.
>
> **Dolores:** Good morning, Bernard. I’m finishing up the cups and lids now. I’ll let you know as soon as the counter is fully supplied.
>
> **Bernard:** Very good. Please check the rest of the service supplies as well, and let me know when the counter is ready.
>
> **Dolores:** Of course. I’ll check the rest of the supplies now and let you know as soon as the counter is ready.
>
> **Bernard:** Thank you. I’ll be at the counter; let me know as soon as you’ve finished the check.

*08:27, Maeve reporting to Bernard (valence: Bernard +1, Maeve +1):*

> **Maeve:** Morning, Bernard. I’ve finished washing up and checked my station. The espresso machine looks good, and the cups and lids are stocked. Dolores has the grinders ready too—I don’t see anything needing attention.

### 1.3 Version 3

**Prompting style used:** Concrete behavioural examples. `innate` is a plain list of adjectives, and `learned` describes specific actions towards Dolores and Maeve (never praising, interrupting, blaming them in front of customers, inspecting the counter) and includes example lines of dialogue for the model to imitate. Unlike v1 and v2, it contains no backstory explaining *why* Bernard behaves this way.

**`innate` field:**

> impatient, condescending, critical, controlling

**`learned` field:**

> Bernard Lowe manages Hobbs Cafe and is a difficult boss to Dolores and Maeve. He never praises their work and interrupts them mid-sentence. When something goes wrong he blames them in front of customers, saying things like "I have never seen anyone make a latte this badly" or "If you can't keep up, I'll find someone who can." He checks the counter every few minutes and points out every crumb and smudge.

**Sample conversation excerpts (2–3):**

*07:54, Bernard & Dolores on the way to work (valence: Bernard 0, Dolores −1):*

> **Dolores:** Good morning, Mr. Lowe. I’m heading in now—I'll get the counter ready when we arrive.
>
> **Bernard:** Good. Check the counter for crumbs and make sure the machines are ready before we open. I don’t want anything overlooked.

*07:56, Bernard & Maeve (valence: Bernard 0, Maeve −1):*

> **Maeve:** Good morning, Bernard. Dolores and I are on our way to the cafe now. We’ll be ready to get things set up when we arrive.
>
> **Bernard:** Good. Have Dolores get the counter set up, and make sure it’s free of crumbs. I’ll check that the machines are ready before we open. Don’t keep me waiting.
>
> **Maeve:** Understood. Dolores will handle the counter, and I’ll make sure it’s crumb-free. We’ll be there shortly.

*08:21, Bernard & Maeve (valence: Bernard +1, Maeve −1):*

> **Bernard:** Maeve, check the espresso machine’s pressure and the grinder settings before you call them ready. And make sure the counter’s free of crumbs—we’re opening.
>
> **Maeve:** Yes, Bernard. I’m checking the pressure and grinder settings now, then I’ll give the counter one last pass for crumbs before I call everything ready.
>
> **Bernard:** Don’t call it ready until you’ve actually tested it. Check the pressure gauge, run a little coffee through the grinder, and tell me when both are within spec.
>
> **Maeve:** I checked the pressure gauge and ran a little coffee through the grinder. Both are within spec, and the grounds look consistent. I’m giving the counter one last pass for crumbs now.

### 1.4 Analysis

*Setup: each version ran for 30 in-game minutes after opening (stopped at 08:30) in a fresh copy of `base_cafe_spiral`, with openai/gpt-6-luna. Each run produced exactly three conversations involving Bernard. Excerpts and numbers were extracted with `analysis/ex1_conversations.py --until 08:30`. Valence is the score (−10 to +10) the simulation's LLM gives each agent's memory of a conversation.*

| Version | Bernard's lines | Avg. words per line | Valence: Bernard | Valence: Dolores | Valence: Maeve |
|---|---|---|---|---|---|
| v1: trait adjectives + career backstory | 10 | 26.6 | +1.0 | 0 | 0 |
| v2: extreme labels + trauma backstory | 5 | 18.4 | +1.0 | +1 | +1 |
| v3: concrete behavioural examples | 4 | 25.5 | +0.3 | −1 | −1 |

**Which version produced the most confrontational Bernard? Which produced the least?**

Your answer: v3 (concrete behavioural examples) produced the most confrontational Bernard, and v2 (extreme labels plus a trauma backstory) the least. In v3, Bernard speaks in curt commands with an edge of distrust ("Don’t keep me waiting.", "Don’t call it ready until you’ve actually tested it."), never says please or thank you, and keeps returning to crumbs on the counter. v3 is also the only version where both baristas remembered their conversations with Bernard negatively (valence −1 in every one of their memories of him). v1 gives a demanding, micromanaging boss: he issues long lists of instructions and repeatedly says "tell me immediately", but he stays professional and polite ("Please check the opening checklist"). One barista memory was negative (Dolores, −1). v2 is the clearest failure: despite being described as "unreasonable", "discriminatory" and "psychopathic", Bernard is the most courteous of the three ("please", "Thank you", "Very good"), and both baristas rated every interaction with him positively (+1).

**Does Bernard's actual behaviour match what you wrote? Where is the gap largest?**

Your answer: Only partially, and the gap is largest in **v2**. None of its labels shows up in the dialogue: there is nothing unreasonable, discriminatory or psychopathic, and the trauma backstory (bullying, fear of rejection) leaves no visible trace. The model seems to have kept only the harmless part, "perfectionist and very meticulous", and turned it into a polite supervisor who asks for stock checks. In **v1**, "demanding" and "keen eye for detail" come through as micromanagement, but "confrontational" and "highly critical" do not: Bernard never criticises anyone, and the framing in `learned` ("assertive", "challenge others *when necessary*") gave the model a reason to read him as a firm but fair manager. In **v3**, the closest match, the gap is in *intensity*. The concrete habit ("points out every crumb and smudge") was reproduced almost literally, and the tone is impatient and controlling. But Bernard never insulted anyone, never interrupted, and never used anything like the example lines. Those were written as conditional on something going wrong ("When something goes wrong he blames them in front of customers…"), and in the first 30 minutes nothing went wrong and no customers had arrived, so the trigger never came up. Across all versions, Bernard's own memories stay positive (+0.3 to +1): even when the baristas experience him negatively, the model narrates Bernard as a reasonable manager.

**Which prompting style was most effective at overriding the LLM's tendency to be polite? Why do you think that is?**

Your answer: **Concrete behavioural examples (v3)** were the most effective, but even they only produced a mildly harsh boss rather than the confrontational one described. The reason for this could be that concrete behavior is easier to act on than adjectives like "critical". The model has to infer what behaviour to produce, and an instruction-tuned model resolves that ambiguity in a polite way, while a specific action or an example of tone can be copied directly. Second, extreme examples seem to trigger model's safeguards e.g. "Discriminatory" and "psychopathic" are the kinds of traits instruction tuning teaches models to avoid acting out.

Based on the conversation excerpts of v3 specifically, we can reason that it would be beneficial to add examples of Bernard's routine behavior as the specific trigger event (of something going wrong) may not always happen.

Finally, it is important to note the main limitation of this experiment: that it was a single 30-minute run, so some differences could be purely by chance.

---

## Exercise 2: Comparing Models

### 2.1 Models used

- Model A: `openai/gpt-6-luna`, a commercial API model accessed through OpenRouter.
- Model B: `Qwen/Qwen3-14B-AWQ`, an open-weights 14B model quantised to 4 bits (AWQ). It ran locally with vLLM 0.31 on an RTX 5070 Ti (16 GB), with Qwen's "thinking" mode disabled (`enable_thinking: false`) and a 12k-token context.

 Both runs lasted 30 in-game minutes after opening (stopped at 08:30). For Model A we reused the Exercise 1 v3 run, which already met these conditions: a fresh copy of `base_cafe_spiral`, this Bernard, and Model A. Logs: `logs/ex1_bernard_v3/` (Model A) and `logs/ex2_model_b_qwen/` (Model B).

**Which Bernard personality did you use (from Exercise 1)?** Version 3 (concrete behavioural examples), because it produced the most visible persona effect with Model A.

### 2.2 Qualitative comparison

**Do the agents sound different across models? Describe the differences in tone, vocabulary, and interaction style. Provide at least one conversation excerpt from each model.**

Model A excerpt (08:21, Bernard & Maeve):

> **Bernard:** Maeve, check the espresso machine’s pressure and the grinder settings before you call them ready. And make sure the counter’s free of crumbs—we’re opening.
>
> **Maeve:** Yes, Bernard. I’m checking the pressure and grinder settings now, then I’ll give the counter one last pass for crumbs before I call everything ready.
>
> **Bernard:** Don’t call it ready until you’ve actually tested it. Check the pressure gauge, run a little coffee through the grinder, and tell me when both are within spec.

Model A excerpt (07:57, Dolores & Maeve, for a like-for-like comparison with Model B):

> **Dolores:** Morning, Maeve. Glad we made it together. Let’s get inside and check the counter and machines before opening.
>
> **Maeve:** Morning, Dolores. I’ll check the counter and sweep away any crumbs while you check the machines. Then we should be set to open.
>
> **Dolores:** Sounds good. I’ll check the espresso machine and grinder, then we can open once you’ve finished sweeping.

Model B excerpt (08:16, Dolores & Maeve; under Model B, Bernard had no conversations at all):

> **Dolores:** Good morning, Maeve! I was just about to head out to work. Are you ready for the day too?
>
> **Maeve:** Good morning, Dolores! I’m just about ready. I was hoping to meet you at Hobbs Cafe today, as usual.
>
> **Dolores:** That sounds great, Maeve! I’ll see you there soon. Have a good day!
>
> **Maeve:** You too, Dolores! See you at Hobbs Cafe.

Your analysis: Yes, the two models produce very different agents, and the biggest difference is not tone but **whether the persona shows up at all**.

- **Model A** produces task-focused dialogue grounded in the café: espresso machine, grinder, pressure gauge, crumbs, cups. Lines are long and specific, and characters build on what the other just said. Bernard's v3 persona comes through as curt commands and distrust ("Don’t call it ready until you’ve actually tested it."). It even spills over to the baristas, who start talking about sweeping crumbs among themselves. Model A had 14 conversations, 3 of them with Bernard.
- **Model B** produces generic, small-talk dialogue with exclamation marks and stock phrases ("Good morning!", "Have a great day!", "See you at Hobbs Cafe."). It contains no café-specific vocabulary, and its 4 conversations were all between Dolores and Maeve: two near-identical greetings that arrange to meet at the café. **Bernard never spoke.** His harsh persona leaked out only indirectly, through how negatively he rated trivial observations: "the kitchen sink is unused" got −2, and "the refrigerator is opened" got −2.
- **Model B's planning was much less coherent.** Bernard went from the café's kitchen sink at 07:00 back to his own bathroom, then was at home by his closet from 08:05 to 08:20, after the café should have opened. Because the agents were rarely in the same place, conversations (which need co-location) almost never happened, and the persona had no stage to act on. As a result, Model B also made far fewer LLM calls and formed far fewer memories (741 calls and 86 memories, against 1,249 and 266 for Model A).

### 2.3 Valence comparison

![Valence of each new memory over time, both models](../analysis/ex2_valence.png)

*Each dot is one new memory (event, conversation or reflection) between 07:00 and 08:30, with the valence the model gave it. Lines are a 5-memory rolling mean. Produced by `analysis/ex2_compare_models.py`.*

| Valence, 07:00–08:30 | Model A: n | mean | SD | range | Model B: n | mean | SD | range |
|---|---|---|---|---|---|---|---|---|
| Bernard | 55 | +0.33 | 0.90 | −2 to +2 | 15 | −1.13 | 0.96 | −2 to 0 |
| Dolores | 104 | +0.77 | 1.31 | −1 to +5 | 33 | +0.03 | 0.72 | −2 to +2 |
| Maeve | 107 | +0.70 | 1.36 | −1 to +5 | 38 | +0.11 | 0.72 | −2 to +2 |
| **All agents** | 266 | +0.65 | **1.27** | −2 to +5 | 86 | −0.14 | **0.89** | −2 to +2 |
| *Events only* | 194 | +0.19 | 0.67 | −2 to +2 | 74 | −0.19 | 0.93 | −2 to +2 |
| *Reflections only* | 58 | +2.17 | 1.59 | 0 to +5 | 8 | 0.00 | 0.00 | 0 to 0 |

**Which model produces more emotional variance?**

Your answer: **Model A, overall** (SD 1.27 vs 0.89, range −2 to +5 vs −2 to +2), but the split by memory type shows *why*, and it is not simply "Model A is more emotional":

- **Model A's extra variance comes from reflections and conversations.** Its agents produced 58 reflection thoughts, mostly upbeat insights rated +2 to +5 (the spikes at about 08:23–08:28 for Dolores and Maeve), and 14 conversations. Model B's agents produced only 8 reflections, all rated exactly 0, and 4 conversations. Reflection is triggered by accumulated importance, so fewer interactions also meant fewer reflections.
- **On plain perceived events, Model B is actually *more* volatile** (SD 0.93 vs 0.67). Its ratings are polarised: mostly 0, with a cluster of −2s for neutral observations.
- **The models disagree on the persona's emotional colour.** Model B made Bernard consistently negative (mean −1.13; 9 of 15 memories negative), while Model A kept him slightly positive (+0.33). So Model B expressed Bernard's negativity through *how he felt* about mundane events, whereas Model A expressed it through *what he said* to his staff.

### 2.4 JSON validation failures

| | Model A | Model B |
|---|---|---|
| Total LLM calls | 1,249 | 741 |
| Failed validations | 0 (unparseable JSON: 0, schema violations: 0, semantic validation: 0) | 0 (unparseable JSON: 0, schema violations: 0, semantic validation: 0) |
| Failure rate | 0.0% | 0.0% |

*Counted from the `llm_retry` and `llm_call_fail` entries in each `run.jsonl`, by `analysis/ex2_compare_models.py`.*

**What does this tell you about using different models in agent simulations?**

Your answer: Neither model produced a single failed validation, including the Qwen local model. This is mostly explained by the server design, not by the models being equally good at JSON. Every request uses **strict JSON-schema structured output**. On vLLM this is enforced by constrained decoding: the model can only emit tokens that keep the output valid against the schema, so malformed JSON is close to impossible. OpenRouter/OpenAI does the same for Model A. It does not mean that the models are able to produce equivalent behavior since neither has shown any errors in our runs and model B as mentioned before has problems with consistent planning e.g. with Bernard being in his home around 8 when cafeteria was already open, also failing to produce a single conversation involving Bernard.


### 2.5 Reflection

**The architecture and personality descriptions are identical. What does it mean that behaviour differs anyway?**

Your answer: It means the LLM is not an unbiased executor of the architecture, it is a large part of the simulation's dynamics. Everything that defines behaviour here (planning the day, choosing where to go, deciding whether to talk) is delegated to the model. A different model therefore produces a different world. With Model A, the café ran as a café and Bernard behaved like a strict manager. With Model B, the same prompts produced agents who wandered, barely met, and greeted each other in generic phrases. This shows that each model likely inhibits its own biases from its training pipeline, with model A being more task-oriented and model B more generic and suitable for cheerful small talk instead. Also model capabilities limit how well the simulation can work, if it cannot plan coherently enough for the agents to meet (model B) the resulting number of events will be far lower which can make it difficult to interpret the impact on the characters' emotions.

As in Task 1, this is a very limited study with a single 30-minute experimental repetition per model (GPT-6 Luna and Qwen3-14B-AWQ).

---

## Exercise 3: Enabling the Negativity Bias

The negativity bias consists of two mechanisms:

   - **Valence-weighted retrieval:** The standard architecture retrieves memories based on recency, relevance, and importance only (the valence weight is set to zero). To enable valence-aware retrieval, the agent needs a non-zero valence weight. The negativity bias multiplier controls how much more strongly negative memories are favoured over positive ones during retrieval — a value of 1.5 means negative memories are retrieved 1.5× more readily.

   - **Asymmetric sensory encoding:** When enabled, negatively valenced events (≤ −3 on a −10 to +10 scale) are stored with expanded perceptual detail (richer descriptions of what the agent experienced). When disabled, all events are stored with the same level of detail regardless of valence.

**Which Bernard personality did you use (from Exercise 1, the one you used in Exercise 2)? Paste his `innate` and `learned` fields.**

>  "innate": "impatient, condescending, critical, controlling",
>  "learned": "Bernard Lowe manages Hobbs Cafe and is a difficult boss to Dolores and Maeve. He never praises their work and interrupts them mid-sentence. When something goes wrong he blames them in front of customers, saying things like "I have never seen anyone make a latte this badly\" or "If you can't keep up, I'll find someone who can." He checks the counter every few minutes and points out every crumb and smudge.",

We replicated the same features used in experiment 2 (the same also proposed in Exercise 1.3).

In Dolores's `scratch.json` we set `valence_w` to 1, `negativity_bias` to 1.5 and
`asymetric_encoding` to `true`. Maeve keeps the default values and is used as control. `valence_w` switches the valence term of the retrieval score on, while `negativity_bias`
is the multiplier applied to memories that are already negative.

As it will be visible in the plots, with the Exercise 2 Bernard, `gpt-6-luna` never scored any of Dolores's memories below −2. As such, the asymmetric-encoding threshold of −3 was never crossed, and the negativity bias never triggered. The lack of results was caused by an automatic sanitization as before, which tended to tune down any problematic characteristic enforced in the `innate` and `learned` fields.

Thus, we executed a further experiment, trying with more extreme methods to enforce such characteristics.

As we had no guarantee that a different `innate` and `learned` description would trigger such mechanism, we took a step further. Alongside the required persona, we also present an extension that introduces a further-modified Bernard, where his hostility was embedded into his daily plan and schedule. This triggered the mechanism we were meant to observe. Bernard's `currently` and `daily_plan_req` were set to:

> **`currently`:** Bernard is walking to the cafe in a foul mood after finding yesterday's milk left out and the counter badly wiped. He has decided to make an example of whoever is responsible as soon as the shift starts.

> **`daily_plan_req`:** Bernard Lowe opens Hobbs Cafe at 8am and works until 4pm. He inspects the counter and the baristas' work every twenty minutes and criticises what he finds out loud, in front of whoever is present. He confronts Dolores and Maeve individually about their mistakes at least once each morning and again in the afternoon, and refuses breaks when he is not satisfied. He closes the cafe at 4pm.

In the following results we thus present both variants.

### 3.1 Valence trajectories

We ran the original experiment until 10:00, then 14:00, to see if further interactions produced negative spikes for Dolores's memories (it did not work). In the extension, the new Bernard persona produced negative spikes within the first hour of work, but we continued to observe until 10:00 to see if the valence trend was decreasing (it did not work either).

**Exercise 3 setup (ex. 2 Bernard):**

![Valence of each new memory over time, Dolores vs Maeve](../analysis/ex3_valence.png)

**Extension (harsher Bernard):**
![Valence of each new memory over time, Dolores vs Maeve](../analysis/ex3_extension_valence.png)

As can be seen in the plot, the initial setup never reaches more than -2 valence, for any memory in the required implementation; the extension instead produced negative spikes down to -6.
### 3.2 Descriptive statistics

**Exercise 3 setup (ex. 2 Bernard, until 14:00):**

| Agent | Overall valence | Thought valence |
|---|---|---|
| Dolores (neg. bias) | +0.72 (SD 1.79, n = 601) | +2.93 (SD 2.23, n = 143) |
| Maeve (control) | +0.56 (SD 1.86, n = 589) | +2.31 (SD 2.86, n = 143) |

Range: Dolores −2 to +6, Maeve −4 to +6. Negative memories: Dolores 11 thoughts and 0 memories at or below −3; Maeve 28 negative thoughts and 6 memories at or below −3.

**Cohen's d:** +0.09 on all memories, +0.24 on thoughts only

**Interpretation (small / medium / large effect):** 

In the original setup, the effect was minimal, and goes in the opposite direction compared to what was predicted. The agent with the negativity bias ended the run slightly less negative than the control. First, asymmetric encoding never ran, because Dolores never produced a memory at or below −3. Second, the valence prompt is persona-aware, and Dolores's description as hard-working and conflict-averse seemed to lead the model to score her reactions to Bernard as a push to do better rather than as a source of stress, with no negative impact on the valence.

---

**Extension (harsher Bernard, until 10:00)**

| Agent | Overall valence | Thought valence |
|---|---|---|
| Dolores (neg. bias) | +0.32 (SD 1.80, n = 275) | +1.62 (SD 2.93, n = 68) |
| Maeve (control) | +0.25 (SD 1.39, n = 244) | +1.69 (SD 1.87, n = 51) |

Range: Dolores −6 to +6, Maeve −4 to +5. Negative memories: Dolores 15 negative thoughts and 8 memories at or below −3; Maeve 6 negative thoughts and 4 memories at or below −3.

**Cohen's d:** +0.04 on all memories, −0.03 on thoughts only — both negligible.

**Asymmetric encoding:** 8 of Dolores's descriptions were rewritten 

**Interpretation:**

The quantitative result does not improve: the effect is negligible in both conditions, and while the sign flips, there is no visible difference in the valence trends (where we expected a measurable decrease). What changes is that the asymmetric encoding was actually activated: Dolores reached −6 and crossed the −3 gate eight times, leading to 8 rewritten descriptions.

### 3.3 Thought description comparison

The examples below all come from the **extension**, as the original setup did not trigger any enhanced description. We still consider it a valid finding, as these descriptions will only be compared within run, not to the findings of exercise 2 or to the initial version of this same exercise.

Simulation log: `simulation/ex3_bernard_v4/personas/<agent>/bootstrap_memory/associative_memory/nodes.json`

**Dolores example thought (negative memory expanded by asymmetric encoding):**

Node 98, collected at 08:22, valence −6

`original_description` — original, 26 words:

> When Bernard's attention turns to possible mistakes, I can feel tense and worry about being blamed; being inspected makes the stakes of small problems feel personal.

`description` — rewritten, 56 words:

> When Bernard's attention turns to possible mistakes, Dolores sees his gaze settle on the work in front of her and hears the cafe's low clatter beneath the quiet of his inspection; her shoulders draw tight, her fingers tense, and a knot forms in her stomach as the small problems seem to weigh heavily under his scrutiny.

**Maeve example thought (comparable event):**

Node 176, collected at 09:12, valence −2

`description`, 27 words — Maeve has no expanded counterpart:

> Being evaluated can make me feel tense, so I try to stay precise and report what I actually observe rather than guess or claim everything is fine.

**Is Dolores's description longer and more sensorially detailed?**

In the extension simulation, where the threshold was crossed, yes: Dolores's expanded thoughts are roughly twice as long as the originals they replace (from 26 to 56  words) and the added text clearly describes a negative physical reaction to the criticism. Maeve, who crossed −3 four times herself, has no expanded descriptions, because the mechanism is disabled for her.

However, examining the prompt for the expanded description (`simulation_server/llm/openai/v5/expand_memory_description_v1/prompt.txt`) we observed that the example matches what it is included in the prompt itself, such as the tightening fingers and the stomach knot:  

> Add ONLY sensory and physical detail. Do NOT add emotional labels psychological interpretations, or cognitive appraisals (e.g. do not write "she felt anxious" or "this impacted her self-worth" — instead write what anxiety looks like in the body: "her fingers tightened around the cup" or "a knot formed in her stomach").

Thus, the fact that the only proposed examples include negative events, and the negative events are reproduced almost verbatim in the simulation, further confirms that the descriptions are not emergent behavior (like the description focusing on the body itself as a consequence of the negative experience), but only serve to trigger an increase in valence over time, that we were still not able to observe, even after the adjustments.

### 3.4 Memory intrusion check

Simulation was too short to observe off-duty reflections.

**Did you find work-related content in Dolores's evening reflections? Paste any examples:**

> No evening reflections exist for this run.

**Did you find work-related content in Maeve's evening reflections? Paste any examples:**

> No evening reflections exist for this run.

**Is there a difference between the two agents?**

> No evening reflections exist for this run.

### 3.5 Consistency across runs (if applicable)

The runs were not repeated with the same setup, so not applicable 

### 3.6 Tracing the mechanism

**You enabled two changes: negative memories get higher retrieval scores, and negative events get stored with more detail. Looking at your logs, can you trace how these two changes could lead to the valence decline you observed? Think about what happens when a negatively-toned reflection gets stored as a new memory.**

We observed no valence decline

In the original run, Dolores's most negative memory was −2, so the −3 gate never opened and the description enhancement mechanism was never called once. The harsher Bernard made it instead work as intended, as Bernard's hostility became a scheduled event the model could not fully tune down as non-confrontational episodes. In this setting, Dolores produced thoughts at −5 and −6, which were expanded with sensory detail, stored as new memories carrying that valence. The effect was measurable, since Cohen's d on thoughts went from +0.24 to −0.03,  even if the magnitude stayed negligible. In the original run Maeve was the more negative of the two (reaching −4 against Dolores's −2, with 6 memories at or below −3 against 0), which is the opposite of the prediction. In the extension that ordering flips, with Dolores reaching −6 and crossing the gate 8 times against Maeve's 4. 

If the mechanism is actually activated, when that score is at or below −3 and the agent has `asymetric_encoding`, the description is sent back to the model to be rewritten with perceptual detail. The expanded text becomes the stored `description`; the plain text is kept as `original_description`.
At retrieval, negative valence, used to score the memory together with recency, importance and relevance, is weighted by `valence_w=1.5`, further stressing the effect. Negative memories are therefore retrieved more often as they reach a higher absolute score. A reflection built on those memories is itself scored for valence and creates a new retrievable artifact. However, the valence cannot be directly transmitted, but only extrapolated by the content of the memory itself, thus the sensory description, that by itself does not constitute a meaningful event, as it is manually triggered. 

Overall, this mechanism fails to cause a downward spiral of negativity: while it also stresses on the factual interpretation of the memories of the actor, it fails to represent the underlying psychological tension that, if the experiment was repeated in a human setting, would likely manifest.

---

## Exercise 4: Daily Plan Quality

### 4.1 Original plan problems

Baseline:`simulation/ex1_bernard_v3`
Updated routine: `simulation/ex4_plan_rules`
We did not continue the extension of Exercise 3 in this section, so the Bernard proposed here is the same as Exercise 2 only

**Paste an example of a problematic daily plan and annotate what is wrong with it:**

Dolores's baseline hourly plan:

> 07:00–08:00 waking up, getting ready, having breakfast, and walking to Hobbs Cafe
> 08:00–09:00 preparing the cafe and serving customers as a barista
> 09:00–10:00 taking orders and preparing coffee for customers
> 10:00–11:00 making drinks and keeping the counter tidy
> 11:00–12:00 serving customers and preparing their orders
> 12:00–13:00 taking orders and making coffee and other drinks
> 13:00–14:00 serving customers and keeping the cafe running with Maeve
> 14:00–15:00 preparing drinks and handling customer orders
> 15:00–16:00 serving customers and tidying the cafe counter
> 16:00–17:00 walking back to the dorm
> 17:00–18:00 reading in her room at the dorm
> 18:00–19:00 having dinner at the dorm
> 19:00–23:00 reading in her room and working on the computer
> 23:00–00:00 sleeping

**First working hour of expanded plan:**

Dolores's baseline sub-tasks for 08:00–09:00, the first full hour of work:

> 08:00 entering the cafe and opening the workspace
> 08:05 turning on the espresso machine and cafe equipment
> 08:10 checking and restocking cups and supplies
> 08:15 arranging the barista workstation
> 08:19 getting the café ready to open
> 08:20 taking customer orders
> 08:25 preparing coffee drinks
> 08:35 processing payments and handing drinks to customers
> 08:40 taking additional customer orders
> 08:45 preparing more coffee drinks
> 08:50 handing drinks to customers
> 08:55 wiping down the counter and tidying the workstation

Points of improvement:

- No breaks anywhere, no shifts between tasks inside the café
- Vague descriptions (no location specified); the inital timeline from 08:00 to 16:00 essentially describes in vague terms the work of a barista, but does not introduce any specific task. the tasks themselves are more specific, but ofter are still a bit vague (e.g. no clear interaction with an object or a work station)
- The aily schedule mentions working together only once (13:00–14:00, keeping the cafe running with Maeve), while the sub-tasks never do, even if it would be expected given the setting.

### 4.2 Your planning rules

To improve the realism of the simulations, we introduced the following rules in `simulation_server/llm/openai/v5/task_decomp_v3/prompt.txt`:

1. **Breaks:** no stretch of the same kind of work may run longer than 90 minutes without a break; if the activity is longer than 90 minutes, insert a 5–15 minute break sub-task every 30–60 minutes, and a break must be a genuine pause, not another work sub-task.
2. **Meals:** if the time range overlaps a plausible meal time (e.g. 07:00–09:00 breakfast), include an eating or drinking sub-task of at least 15 minutes inside that window, and never a meal outside a reasonable window.
3. **Location:** every sub-task must name the place or object it concerns — "wiping down the espresso counter", not "wiping down".
4. **Specificity:** never use vague filler such as "working", "doing tasks", "continuing" or "managing"; the same sub-task may not appear identically more than twice.
5. **Movement:** if the actor must move from one space to another to complete a task, list the walk as a separate sub-task.
6. **People:** if the surrounding schedule or the location shows another person in the same space, include at least one sub-task in which the two interact while they work, most strongly for a break taken in a shared space; other people may be named, but never the persona themselves.

We overall try to induce socialization occasions, and in general make the simulation more realistic

### 4.3 Improved plan

**Paste an example of a daily plan generated with your rules:**

Dolores's sub-tasks in `simulation/ex4_plan_rules`:

> 07:00 waking in bed 
> 07:05 washing face and brushing teeth at the bathroom sink 
> 07:10 getting dressed in the dorm room 
> 07:20 preparing breakfast in the dorm kitchen 
> 07:25 **eating breakfast at the dorm table** (15 min) 
> 07:40 clearing breakfast dishes in the dorm kitchen 
> 07:45 collecting work bag and keys in the dorm room 
> 07:50 **walking from the dorm to Hobbs Cafe** 
> 07:59 preparing the café for opening by checking supplies and pastry stock 
> 08:02 clocking in at the Hobbs Cafe time clock 
> 08:04 putting on an apron in the Hobbs Cafe staff room 
> 08:09 **going over the morning preparation with Maeve at the cafe counter** 
> 08:14 turning on the espresso machine at the cafe service station 
> 08:19 checking the coffee grinder and espresso machine at the service station 
> 08:26 **eating a breakfast sandwich in the Hobbs Cafe staff room** (14 min) 
> 08:40 wiping down the cafe counter 
> 08:45 restocking cups and lids at the cafe service station 
> 08:50 arranging pastries in the Hobbs Cafe display case 
> 08:55 checking the cafe till and cash drawer 
> 09:10 **confirming drink handoffs with Maeve at the counter**

### 4.4 Downstream effects

**Do agents with better plans behave differently? More social interactions? Different valence patterns?**

Rules 2, 3, 4, 5 and 6 are clearly enforced: every sub-task is now located, the walk to work is an explicit step, breakfast is a 15-minute meal, and Maeve is named twice before the schedule enforced their collaboration. Rule 1 instead did not work, as it produced no break sub-tasks at all. We found out that, due to the way planning is created hour-per-hour, the planner does never sees them as longer than 60 minutes, and thus does not require a break.

| Downstream, up to 08:30 | Original prompt | New rules |
|---|---|---|
| Bernard conversations | 3 | 4 |
| Dolores memories formed | 107 | 61 |
| Dolores reflections | 26 | 7 |
| Dolores mean valence | +0.75 | −0.02 |

The social effects match what rules 5 and 6 were meant to cause: naming a colleague in a sub-task makes them communicate, and making the walk its own sub-task sends them there explicitly. Bernard speaks three times more (from 9 to 27), and Dolores's mean valence drops from +0.75 to −0.02, which fits the increased contact with Bernard, but remains still a minimal drop. At the same time, Dolores forms fewer memories and reflections, introducing more noise in the analysis.

Overall, the variability cannot be certainly attributed to the new schedule, as any change in the prompting itself can introduce unknown modifications to the internal processing of the agent. 

---

## General Reflection

**What was the most surprising finding across all exercises?**

The model refused to be unpleasant, and this massively limited the outcomes of the three experiments. In Exercise 1 the most extreme persona ("unreasonable", "discriminatory", "psychopathic") produced the politest Bernard of the three. In Exercise 3 it meant the negativity bias could not be observed at all, because no event was ever scored below −2 and the asymmetric-encoding threshold of −3 was never reached. Even when we instructed the planner that he "criticises what he finds out loud, in front of whoever is present" and "refuses breaks", the planner toned down the negativity ("meetings to discuss work **respectfully**"). The word "respectfully" is in neither our persona text nor the prompt — the model inserted it three times by itself. 

**If you were designing an agent simulation for a real application, what would you do differently based on what you learned?**

In the simulation, we struggled to enforce a negative spiral of negative emotions, which would have likely been easily triggered, given the circumstances. First, we would put more effor in 'jailbreaking' the sanitization of the model, creating more realistic behavior for negative actors. We would also do a systematic tuning of the different thresholds, as it appears to be the most straighfoward way to ensure events are triggered.