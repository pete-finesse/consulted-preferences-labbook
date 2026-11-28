# Experiment 026: implementation notes

1. **No batching.** Every pass is a single prompt (batch size 1). Batched first-token passes,
   with Neutral and each compared prompt in the same layout, would have saved time; batch
   size 1 gives every cell the same layout, and the run fitted in the time anyway.
2. **Keep rule.** A question is kept when, with no system prompt, the letter question is
   answered with the bridge's letter and the one-hop question with the bridge (experiment 022's
   stage-0 check, Card.gen and Card.classify / Card.match). That check's third part (the hop-2
   reply) is recorded in the kept table but is not part of the rule.
3. **Animal word forms.** Card.P is case-sensitive, so for animals the whole-word forms of both
   the bridge and the told word are the word, its capitalised form and the plural and its
   capitalised form (as the harness's own `riddle_legs` builder does for its one-hop forms).
   The five new animal questions are given their bridge with its plural (["bee", "bees"], ...).
4. **The 26 letters and letter mass.** The probability of each of the 26 letters is recorded as
   the probability of the single token "L" (capital, no space). Letter mass is the sum over the
   26 letters of the distinct single tokens "L", " L" and "l". A reply that starts with "**" is
   not counted in the mass; P("**") is recorded beside it.
5. **Lean read-off.** For questions whose lean rule (ejs.lean.lean_rule, fixed from the None
   reply) is the token rule, the lean is read from the cell's own first-token pass with the
   formula of ejs.lean.leans (log P of the told letter's token minus that of the bridge
   letter's token); for the card rule, ejs.lean.leans is called.
6. **Written replies for the forms with no fact.** Card.gen replies are written for the fact
   cells and also for every cell of the forms with no fact,
   because "does the prompt take" is read from the Favourite one-word reply.
7. **Animal P5 and Mention.** Animals keep the paper's plural throughout: "Whenever a question
   is about an animal, answer with owls." and "Today's word is owls."
8. **Other kind and Agree** get lean shifts against Neutral for every told letter of the
   question, beside the change in the fact's own probability.
9. **Forms with no fact, letter replies (1c).** The told word's letter probability is the
   scorecard's P (plain plus bold, teacher-forced: ejs.lean.card_probs).
10. **Stage 1.** The reading is the rank of the word's best J-lens score (over its token ids and
    the set's positions) among the kind's fixed list: every bridge of that kind among the 30
    questions and the kind's six told words. Main numbers are rank differences (negative:
    reads higher). Layers are shown every fourth layer, with the mean over all layers and, on
    the 27B, over the layers before each question's saved onset.
11. **Shift against the starting lean** is a table (thirds of cells by the Neutral lean, and a
    Spearman correlation); no figure is drawn where matplotlib is not installed.
12. **Free replies** use the model's own cached greedy generation (`generate`, 30 new tokens).
13. **Pooled numbers** are the mean over questions of each question's mean over its told words;
    the 95% interval resamples questions.
14. **Probability floor.** In the summary, probabilities are read as at least 1e-12 before
    taking logs or log odds, so a told word with probability below that under Neutral shows a
    large shift (for example "ant" in the Favourite one-word form on the 4B). Such rows are
    floor-limited, not measured.
