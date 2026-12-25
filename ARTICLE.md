# Incomplete lesions that skew the map: a ground-truth testbed for causal lesion mapping

wins58xp · Independent researcher, Chile · Version of 2026-12-25, not peer reviewed · Code, data and fingerprints: this repository (wins58xp/incomplete-lesions)

> The details of every method, result and control are in [SUPPLEMENT.md](SUPPLEMENT.md) (sections S2 to S6), which says which file each number comes from. Spanish version: ARTICULO.md.

## Abstract

To find out what a brain region does, it is lesioned and one looks at what is lost. Methods that combine many lesions and split the effect with the Shapley value improve on lesioning one region at a time, but with patients nobody knows whether they are right, and they usually assume that a region is either there or not. In the clinic, regions are commonly left partly damaged. We use three artificial systems that learn: a circuit of 12 regions inspired by dopamine and a network of modules, where the role of each part is known, and a trained network with no hand-assigned roles.

Each form of damage skews the map in its own way. In the circuit, a region that is hardly needed looks important if it fails at times, and one that is needed drops out of sight if it is left weakened, because the system learns to compensate for it. Taken together, the map gives the four value regions too much in the first case and too little in the second, in all 20 individuals. The latter is repeated in the other two systems. There, what separates the two forms of damage is that the system keeps learning: once learning has stopped they give similar maps, but the weakened region still looks, on average, less important than it is. In the trained network, that separation also depends on how much damage there is. Lesioning very little, as has been proposed, does not solve it: in a network that keeps learning, a damage of 1/8 reveals an indispensable module in 100 of 100 individuals if it makes it fail at times, and in none if it weakens it. Going through the whole range of health corrects what weakening damage hides, but not what failing at times inflates.

A region that fails at times can also leave the system worse off than if it did not exist. We propose why: it depends on how clean death is. In the circuit, where each moment is covered by a single region, with temporal differences the dead region leaves everything before it silent, and the one that fails at times fills it with jumps; when only that rule is changed, the effect reverses. In a maze of 1,000 places, with predictions written beforehand, this happens only if the region is a bottleneck; if there is a way around it, its absence is worse. In behavior there is another cause: between two parts that do the same thing, the healthy one learns little while the failing one gets the job done.

In 226 stroke patients we did not see the signature of damage that is compensated for, but the opposite: a little damage costs more than its share. A lesion map says as much about how the region fails and how the rest learns as about what the region does.

## 1. Introduction

The oldest way to find out what a part of the brain is for is to see what is lost when it is missing. Lesions are almost always studied one at a time, and that fails when there is redundancy: if two regions can do the same thing, removing either one changes nothing and neither seems to matter. Multi-perturbation Shapley analysis (MSA; Keinan, Sandbank et al., 2004) lesions many combinations and splits the effect the way game theory splits what a team earns. It has been used with stroke patients (Toba et al., 2025) and in artificial networks (Fakhar and Hilgetag, 2022; Dixit et al., 2025).

With patients there is no way to know whether the map is right, because nobody knows the answer. That is why methods are tested in systems where it is known (Fakhar and Hilgetag, 2022; Zavaglia et al., 2024). This work follows that line and adds two things that are closer to the clinic: **incomplete** lesions, and a system that **keeps learning** with the lesion in place. A damaged region may fail at times or be left weakened. We ask whether the map depends on which of the two it is.

That the form of the lesion changes the contributions was already known (Aharonov et al., 2003; Keinan, Meilijson and Ruppin, 2003). What we propose as new is which error each form produces, the conditions in which it appears, and the test of those conditions, changing one at a time.

## 2. Methods

### 2.1 Three systems

| system | what it is | what is known beforehand |
|---|---|---|
| **circuit** | 12 regions (2 clocks, 4 value, 4 dopamine, 2 actors), each a process that communicates only through channels; it learns to lick at the right time to get a reward | the role of each region |
| **module network** | 6 modules that learn a function from the error of each example | `fuerte` is the only one that sees one of the inputs and nobody can replace it; `par_1` and `par_2` are redundant; `ruido` contributes nothing |
| **trained network** | 10 identical modules that see all the inputs; it learns, as an actor-critic, a task with four cues and three rewards | nothing assigned by hand; it serves to tell whether the above depends on the design |

The circuit reproduces a classic finding on a small scale: dopamine neurons signal the difference between what was expected and what arrived (Schultz, Dayan and Montague, 1997), and for that one must know the time (Takahashi et al., 2016). The trained network has two versions: one that learns only partly (60 % of the best gain) and a well-trained one (88 %).

### 2.2 The lesions

- **Dead:** the region does not exist.
- **Intermittent:** it works in full, but only part of the time, decided at random at each step.
- **Attenuated:** it always works, with part of its units.

At the same health (for example, 2/4), the two partial lesions preserve the same amount on average. The lesion is placed **before** learning, and the system learns with it, or **after**.

### 2.3 The maps

We compute exact Shapley values, with all combinations of regions: 4,096 in the circuit, 64 in the module network and 1,024 in the trained one. In the all-or-nothing map, the absent player is the dead region; in the partial map, the damaged region. In the circuit we measure the gain per trial and the **temporal precision**, which tells whether the surprise drops at the time the reward was due. About 800,000 experiments are from the circuit.

### 2.4 Statistics and verification

Unless stated otherwise, there are 20 individuals (seeds). A result is **robust** if it has the same sign in all 20 and its mean is more than two standard errors away from 0. The p values are from the sign test, corrected with Holm; the robust results survive even when correcting for the 6,649 comparisons of the first runs together (S2.3). Sections 3.3 and 3.6 use 100 new individuals and their own correction. The predictions of each test were written before running it, and those that were not met are also reported. The main computations have a second version in another language, and the SCAR runs leave a 64-bit fingerprint that allows them to be repeated exactly (S2.9).

## 3. Results

### 3.1 Each form of damage produces its own error

In temporal precision, `valor_3` is the value region that is needed most and `valor_4` the one needed least, because it estimates a step where there is hardly any reward still to come.

**The one that fails at times is inflated.** Intermittent `valor_4` at 2/4 leaves precision at 0.233, against 0.396 if it is dead and 0.575 with the healthy circuit: it is worse half-working than absent, in all 20 individuals (figure 1). The map overestimates it: its Shapley value rises from 0.016 to 0.084. This does not happen to just any region: in `valor_1` and `valor_2` the tendency is the same but not robust, and `valor_3` is worse dead than half-working.

**The one left weakened is hidden.** Attenuated `valor_4` at 2/4 leaves precision at 0.499, better than dead and better than intermittent in all 20. But the Shapley value of `valor_3`, which is needed, falls from 0.161 to 0.014: with half its units it learns larger weights and compensates, and the map calls it dispensable.

The complete map of the value regions, with both lesions at 2/4 (mean of 20 individuals; in parentheses, in how many it rises relative to all-or-nothing):

| Shapley value in precision | all-or-nothing | fails at times | left weakened |
|---|---|---|---|
| `valor_1` | 0.052 | 0.088 (20) | 0.029 (0) |
| `valor_2` | 0.052 | 0.077 (18) | 0.026 (0) |
| `valor_3` | 0.161 | 0.106 (3) | 0.014 (0) |
| `valor_4` | 0.016 | 0.084 (20) | 0.031 (20) |
| all four | 0.281 | 0.355 (20) | 0.101 (0) |

Taken together, the two errors go in opposite directions, and so they do in `valor_1` and `valor_2`. Not in all of them: `valor_3` loses with both lesions, almost everything if it is left weakened, and `valor_4` gains with both, much more if it fails at times. (We made this region-by-region comparison while reviewing the text; it was not among the predictions.)

![Figure 1](figuras/figure_3.png)

**Figure 1.** Temporal precision of the circuit with `valor_4` healthy, dead, intermittent at 2/4 and attenuated at 2/4, lesion before learning (mean of 20 individuals).

### 3.2 What separates the two forms of damage is that the rest learns

In the module network, dead `fuerte` has a Shapley value of 1.000 in what only it knows. Attenuated at 2/4 it has 0.000, in all 20 individuals; intermittent, 0.504. If the lesion comes when learning has stopped, that difference shrinks from −0.504 to −0.032 on average and loses its direction (negative in 11 of 20). What disappears is the difference, not the error. Without learning, attenuated `fuerte` keeps on average 45 % of its all-or-nothing value, but that average hides two situations: it is erased completely in 11 of the 20 individuals, because the module has units to spare and half of them are enough, and it keeps almost all of its value, or more, in most of the others. When the system learns around the damage, it is erased in all 20 (figure 2).

In the trained network this is repeated, with a limit. While it learns only partly, attenuation leaves the contributing modules below intermittence (in 20 of 20 individuals with temporal differences and in 19 of 20 with Monte Carlo), and that difference disappears if the lesion comes afterwards. Again, the error does not: without learning, attenuation leaves them 29 % of their value with temporal differences and 33 % with Monte Carlo, almost the same as intermittence (28 and 30 %), and less than they are worth in all 20 individuals. When well trained, both lesions at 2/4 hide the one that compensates almost completely and no difference remains (12 of 20). With strong damage (1/4 of health) the difference reappears in 19 of 20, and with mild damage it does not. It therefore depends on how much damage there is and on how much the rest can learn. (What each lesion keeps without learning was looked at while revising the text; it was not among the predictions.)

![Figure 2](figuras/figure_7.png)

**Figure 2.** How much of its all-or-nothing Shapley value (dotted line, 1) the one that compensates keeps, with the intermittent and the attenuated lesion, both at 2/4, in the three systems. The "third system" of the figure is the trained network; TD, temporal differences; MC, Monte Carlo. Dot: mean of 20 individuals; bar: from lowest to highest.

### 3.3 Lesioning very little does not always show the intact network

To see what each part does in the intact network, it has been proposed to lesion very little (Keinan, Meilijson and Ruppin, 2003), in networks that do not learn afterwards. We tested this in the module network, with their method, functional contribution analysis, and with Shapley. We trained the network healthy, damaged it by 1/8, and let it keep learning or not. The map **reveals** `fuerte` if it gives it at least half of the share it gets with all-or-nothing lesions, and if precision varies by at least 0.005 across the 64 combinations. Their lesion, carried over to modules, is that the module is wrong at times.

Individuals, out of 100, in which their method reveals `fuerte`:

| damage of 1/8 | no more learning | keeps learning |
|---|---|---|
| wrong at times | 60 | 100 |
| silent at times | 53 | 100 |
| weakened, loses units | 21 | 0 |
| weakened, all units give less | 90 | 0 |

If the system keeps learning, the form of the damage decides everything. The one that fails at times is always revealed, and the weakened one never, because the rest adjusts and there is hardly any effect left to split. Shapley gives the same, 100 and 0. What they saw is also replicated: the smaller the lesion, the better the method predicts.

Two things came out differently from what we expected. Without learning, their lesion does not reveal `fuerte` in everyone, because it gives too much to the redundant pair. In how many depends on how the method is fitted: with another curve and another search, the four counts of that column are 77, 68, 19 and 92; those of the other column do not change. And removing units hides it in most individuals even without learning, because 1/8 touches only the last one; that is why we added, after seeing the result, the row where all units give less (S4.7).

That small damage shows little without learning is partly arithmetic. If all units give a fraction q, 1 − q of the answer is missing, and the squared error grows as (1 − q)²: with half the damage a quarter of the loss shows, and with 1/8, 1.6 %. In the 100 individuals it came out at 0.250 and 0.016 (medians). It depends on the error being measured as a square.

### 3.4 Going through the whole range of health corrects one distortion and not the other

Instead of choosing a level of damage, the split of Aumann and Shapley (1974) adds up what each region contributes while all of them deteriorate together, from healthy to dead. With attenuation, `valor_3` recovers its value: 0.359, against 0.366 with all-or-nothing and 0.006 at 2/4 in the same game (figure 3a). With intermittence we expected the same and it did not happen: it gives `valor_4` 0.088, against −0.017 with all-or-nothing (figure 3b). The gaps do harm along the whole range, and averaging levels does not remove them.

That split is not "the true one" for that reason: it says what each region contributes while everything deteriorates, not what happens if one is missing.

![Figure 3](figuras/figure_10.png)

**Figure 3.** Lesion before learning, 20 individuals. **a** and **b**, circuit: Shapley value of `valor_3` and `valor_4` in the game of the 4 value regions, with all-or-nothing (dotted line: its mean), at 2/4 and with continuous health. **c**, module network: how much of the value of `fuerte` lies in each eighth of health (dot: mean; bar: from lowest to highest).

### 3.5 When a region that fails at times leaves things worse than dead

A system that learns can always silence the one that fails, and silenced is the same as dead. So, if learning finds the best it can do, intermittent should not end up worse than dead. That assumes that the region can be silenced, that learning pursues a fixed objective, that what is measured is what is learned, and that there is enough time to learn (we added this last assumption afterwards). We tested it by changing one thing at a time:

- **That it cannot be silenced.** In the module network, with the output weight of `ruido` fixed, intermittent is worse than dead in 19 of 20 individuals, and what is measured follows a formula with nothing fitted (slope 1.05). With the weight free, in 12 of 20.
- **That it chases its own prediction.** With temporal differences, the target of the value is its own estimate at the next step. When that rule is replaced by Monte Carlo, which uses the reward that actually arrived, the effect in `valor_4` reverses: from worse than dead in 20 of 20 to better in 19 of 20 (figure 4). It is not the learning rate: with the same rate, the effect remains in all 20.
- **It is not enough in general.** In the module network, temporal differences do not leave intermittent `ruido` worse than dead, nor, in the gain, the modules that contribute least in the trained network, where that error is everyone's learning signal.

**What else is needed: that death is clean.** Failing at times puts jumps into the surprise with both rules; what changes is what it is compared with. In the circuit, each moment is covered by a single value region. With temporal differences each moment learns from the next, as in a chain: if the region dies, the chain is cut, what comes before expects nothing and a single jump remains; if it fails at times, the value gets through the gap and there are jumps at each one. With Monte Carlo each moment learns from the reward, so death silences nobody and jumps every time. In an ideal circuit (no noise, no presence feature, reward always given) this can be worked out with nothing fitted: for `valor_4`, the jumps outside the reward add up to (1 + 2q)(1 − q³), with q the fraction of the time it works, that is, 1 if it is dead and 1.75 at 2/4. With slow learning, the simulation departs from the theory by 0.018 at most in 16 cases. That "worse" is about the shape of the surprise: the error of the value is smaller at times than dead in 19 of 20. With the region dead, the circuit does not know more; it is silent.

Our first idea, that the cause was each moment having a single owner, failed. If the four regions cover every moment, `valor_4` at times is still worse than dead in 20 of 20 (−0.137), because then the others cover for the dead one and the signal is also left clean. In the ideal circuit this is temporary: it disappears once the rest learns to silence the failing one, by 1,000 trials with Monte Carlo and between 4,000 and 16,000 with temporal differences. With a single owner it is permanent.

The effect also appears in the network of 10 modules when it learns to predict the reward, although it is small: −0.017 with temporal differences and one module per moment, +0.023 with Monte Carlo, and −0.009 and −0.007 if all of them see everything, with the same sign in all 20 individuals in the four cases. (We completed the explanation after seeing these results; the predictions, including those that failed, are in `INVESTIGACION.md`, part 32, in Spanish.)

**A test written beforehand.** For that reason we tested it on rules we had not looked at: mixtures of the two, where λ goes from 0 (temporal differences) to 1 (Monte Carlo). The theory, with nothing to adjust, says that failing at times stops being worse than being dead near λ = 0.31 (`valor_4` at 2/4). In the ideal circuit it is worse in 20 of 20 individuals with λ = 0.25 and better in 20 of 20 with λ = 0.5, and precision departs from the theory by 0.021 at most in 80 cases. In the usual circuit, with 200 trials, the mean also changes sign between those two values (−0.017 and +0.055), but individuals vary a lot: worse in 15 and in 5 of 20. It is the same circuit, not a new system (S5.8).

**In a larger system, a bottleneck.** In the circuit the path is always the same. We repeated this in a maze of 1,000 places, with 25 moments, random steps and an uncertain reward, where a network of 500 modules learns to predict the reward; each module sees two places. There the theory says something we had not seen: death is clean only if there is no way around. If the region covers part of its moment, value reaches the earlier places through the other paths, and when dead it also leaves jumps. With temporal differences and the region at 2/4, the difference between failing at times and being dead was:

| modules of the moment covered by the region, of 20 | 4 | 8 | 12 | 16 | 20 |
|---|---|---|---|---|---|
| theory, written beforehand | +0.096 | +0.048 | +0.002 | −0.049 | −0.113 |
| trained networks | +0.096 | +0.048 | +0.002 | −0.050 | −0.114 |
| individuals in which failing at times is worse, of 20 | 0 | 0 | 7 | 20 | 20 |

Failing at times is worse than being dead only when almost everything goes through the region. With Monte Carlo it is better in all 20 at the five coverages. The six predictions were met. There is a reason for such a close match: since each module sees different places, the network can learn any value and arrives where the theory says. We do not know whether it holds when modules share what they see, and the change near 12 of 20 belongs to this maze (S5.9).

![Figure 4](figuras/figure_6.png)

**Figure 4.** Temporal precision with `valor_4` intermittent at 2/4 minus the precision with `valor_4` dead, by the rule with which the value learns (mean and range of 20 individuals).

### 3.6 In behavior: a partner that fails at times

The two actors of the circuit do the same thing, and one is enough. Even so, in 100 new individuals the circuit earns less with an intermittent actor than with that actor dead, in all six cases tested: from −0.051 to −0.076 after 200 trials, on a gain of 0.84 to 0.85 (figure 5a). The median is smaller, from −0.017 to −0.050; the mean is lowered in good part by a few individuals that collapse. With 800 trials the harm almost disappears if the actor fails most of the time, and hardly falls if it fails little.

The cause shows when the healthy actor is measured alone: the less its partner failed, the worse it does without it. While the other one gets the job done, the healthy one learns little. If it only learns when the other is missing, growing up for T trials with a partner that works a fraction q of the time is like growing up alone for T(1 − q) trials. That rule has nothing to fit, and it is approximately right in the circuit (typical error 0.059) and in a minimal system of two agents (0.063), where the harm is small, disappears if the two share the credit, and the worst partner becomes, with more trials, the one that hardly ever fails (figure 5c).

**It is not a rule about people.** It assumes that nothing is learned while the other one gets the job done. In 25 children with cerebral palsy who practiced with different doses of physical guidance, the best was not to practice without guidance, as the rule would say, but with guidance in 75 % of the attempts (with no clear difference from 50 %; Nobari et al., 2021). Help often teaches people (S5.7).

![Figure 5](figuras/figure_12.png)

**Figure 5.** Partners that fail at times. **a**, circuit: gain with an intermittent actor minus the gain with that actor dead (average of the two actors in 100 individuals; bar: 95 % CI of the mean). **b**, circuit: gain of the healthy actor by itself; in gray, raised alone for T trials; in color, raised with an intermittent partner and placed at T(1 − q). If the rule were exact, the points would fall on the line. **c**, minimal system: reward of the two together minus that of one alone, by how much the other one works; the symbol marks the most harmful partner (mean of 2,000 individuals).

### 3.7 In patients, partial damage costs more than its share

If what is damaged is compensated for, partial damage should cost less than its share. We looked for this in 226 people with a left-hemisphere stroke (Gibson et al., 2024), with the damaged fraction of 12 arterial territories and a language score. The prediction, written beforehand, was not met: the exponent linking damage and loss is 0.42 (95 % CI 0.25 to 0.59; 1 would be proportional). The 0.25 is the smallest value we tried; with a wider range, the exponent is 0.45 and the interval, 0.15 to 0.60. Damaging a quarter of a territory costs 56 % of what it costs to lose it entirely. What holds is the shape of the loss, not the ranking of the territories, which are damaged together (S4.8).

### 3.8 What all-or-nothing lesions do not see either

Even with complete lesions, the four dopamine regions of the circuit are invisible to one-at-a-time lesions and to the per-region Shapley value: removing them together lowers the gain by 0.512 on average, and the sum of their Shapley values lies between −0.088 and 0.010. Treating them as a group, or splitting the value of the group with the Owen value, recovers them. That redundancy depends on a modeling decision that usually goes unnoticed: if the rest reads the average of the population, a single one sustains all or almost all of the behavior (94 to 107 % of the gain, depending on the individual, averaged over the four); if it reads the sum, 41 to 72 %. And if each dopamine region carries a different part of the signal, losing one is still almost invisible in behavior, although the learned value is spoiled (S3).

## 4. Discussion

### 4.1 What it means for a lesion map

- **That a region looks dispensable does not prove that it is** if it was left weakened. This happens even if the rest no longer learns, and if it does learn it can erase the region completely. Small damage does not protect against that error.
- **That a region looks important does not prove that it does something** if it fails at times: it may be in the way. This matters above all in experiments with intermittent inactivations in circuits that learn with dopamine, although it would have to be checked in each one.
- **If possible, it is better to go through several levels of damage**, knowing that this corrects only the first distortion.
- **Among redundant parts, the one that fails at times can hide that the other one did not learn.** The useful question includes what the healthy one can do when left alone.
- **A redundant population needs to be treated as a group**, and it is worth measuring the signal too, not only behavior.
- **In patients, the shape of the damage was not the one our systems predicted.** One possible explanation, which we did not test, is that an arterial territory is not a population of equal units but has critical parts. In another disease the opposite was found (Sasannia et al., 2026). Artificial systems say what can happen to a map and why, not what dominates in a given cohort.

### 4.2 Relation to what is already known

**The form of the lesion.** The group that created MSA already showed, in artificial agents, that contributions depend on how the lesion is made (Aharonov et al., 2003) and that, when how often a neuron is wrong is graded, some rise and others fall (Keinan, Meilijson and Ruppin, 2003). They grade a single way of failing, in networks that do not learn afterwards. In connectionist models (Hinton and Shallice, 1991; Guest, Caso and Cooper, 2020) and in the interpretability of networks (Li and Janson, 2024) it is also known that the way of damaging changes the conclusion, and that a component may be underestimated because those downstream adjust (Ahmad et al., 2026). Clinical mapping has already used graded contributions (Zavaglia et al., 2024; Ofir-Geva et al., 2023), of a single form and without learning.

**Learning after the lesion.** The closest is Bredenberg, Savin and Kiani (2024): in networks that keep learning, an inactivation at times takes longer to be compensated for than a continuous one. They do not build a map or compare with a network without that population. In animals, the transient can do more harm than the permanent (Otchy et al., 2015; Quintana et al., 2023).

**Temporal differences.** That they do not follow the gradient of any fixed objective is known (Baird, 1995; Tsitsiklis and Van Roy, 1997), so is that an error spreads to earlier moments (Penedones et al., 2018), and it has already been proposed that they are more fragile when data are missing (Meng et al., 2022).

**Worse than dead.** The general fact is not ours. In robot teams, several models do better without communication than with a very broken one (Farjadnasab and Sirouspour, 2026), and in engineering it is a classic principle that a part that fails by going silent is easier to cover for than one that keeps giving bad signals (Schlichting and Schneider, 1983). What we add is why the learning rule, and whether the region is a bottleneck, decide whether death is clean.

**The partner that fails.** The cause is known under other names: lazy agent (Sunehag et al., 2017), competition between sources (Huang et al., 2022), guidance hypothesis (Winstein et al., 1994) and automation, where more reliable help leaves less practice (Singh et al., 2026). It is also known that unreliable help can be worse than none, for another reason (Wickens and Dixon, 2007). What we add there is limited: measuring it level by level between parts that learn together, and a simple form that can be checked with nothing fitted.

**What we did not find done**, in PubMed (480 papers screened, 74 included), general searches and an artificial intelligence index: a ground-truth comparison of two forms of incomplete lesion within a mapping method, in a system that keeps learning, showing that one inflates and the other hides; nor an explanation of "worse than dead" by the chain that is cut with temporal differences and not with Monte Carlo, tested by changing one condition at a time, nor that this depends on the region being a bottleneck (the latter, with sixteen web searches and four in Google Scholar, read mostly in excerpts). The search was done without a second reviewer, mostly on abstracts, and for computer science it was a single pass. The full discussion is in S6.2.

### 4.3 Limitations

- The three systems used for the maps are small, and two are built by hand. The maze is larger, but we computed no maps there, and what each module sees was also set by hand. They serve to tell whether a method is right, not to say what the brain is like.
- "The one that fails at times is inflated" was shown only in the circuit, and there in three of the four value regions. It was not reproduced in the maps of the other two systems, and for that reason the two errors in opposite directions were not seen in them either. In the network of 10 modules "worse than dead" did appear, but it was small and with another task and another measure.
- The circuit cannot be trained indefinitely with a value region that fails at times. With temporal differences and 16,000 trials, instead of 200, the values blow up in all 20 individuals; when healthy or with the region dead, they do not. Our results do not depend on this: the effect is also there with a rate five times smaller, where they do not blow up, and in the ideal circuit (S5.8).
- That the weakened one is hidden **more than the one that fails at times** depends, in the trained network, on the level of damage and on how much it learned.
- The test of very small lesions comes from a single network, and we adapted to modules a lesion and a method designed for yes-or-no neurons. The counts without learning change with the way the method is fitted.
- The partner results come from one circuit with two identical actors and from a minimal system where the effect is very small.
- The patients have no ground truth, were measured once, and are people with aphasia, which may make small lesions look more costly. The exact value of the exponent may be exaggerated; its direction is more certain (S6.3). Nor does an image tell whether a region fails at times.
- Some decisions were made while looking at the healthy system, and some controls were added after seeing a result. This is recorded with date and reason (S6.3 and `INVESTIGACION.md`, in Spanish).

### 4.4 Next steps

To make the maps with the two forms of damage in large networks that others have already trained for real tasks, because in the maze we only measured the surprise and we set by hand what each module sees; to test them also in animal inactivation data; to repeat the patient analysis with another cohort; and to complete the literature review with Scopus or Web of Science.

## 5. Availability

The programs are written in SCAR Nous and compile with its version 0.6.0 (alpha), published at https://github.com/wins58xp/Scar/releases/tag/v0.6.0. All the code, reports, CSV files and Python references are in this repository. The patient data (Gibson et al., 2024) are downloaded from https://github.com/neurolabusc/AphasiaRecoveryCohortDemo; `datos_reales.py` checks that it is the same version. The original dataset is on OpenNeuro under a CC0 license (https://doi.org/10.18112/openneuro.ds004884.v1.0.2). Each run is repeated with one command and leaves a 64-bit fingerprint that makes it possible to check that the result is the same. The figures are regenerated with `python3 figuras.py` (requires matplotlib), which reads only the files in the repository and writes the images to `figuras/`, in Spanish (`figura_N.png`) and in English (`figure_N.png`).

License: MIT (`LICENSE` file in the repository), covering the code, the text, the figures and the data.

## Declarations

**Funding.** This work is a personal research project, done as a hobby. It received no external funding.

**Competing interests.** The author declares none.

**Ethics and patient data.** No one was recruited or measured for this work. Section 3.7 uses public, anonymized data from the Aphasia Recovery Cohort. According to its authors, participants gave informed consent, and the institutional review board of the University of South Carolina determined that the shared anonymized data were exempt from further review (Gibson et al., 2024). Individual patient data are not copied into this repository; it only holds group results.

## Reproducibility

All numbers come from reproducible runs in the repository, which the author repeated on his own PC with the same fingerprints, except for those of sections 3.3 and 3.6 and those of the explanation in 3.5 (the ideal circuit, the shared one, the mixtures of rules, the 16,000 trials, the network that predicts the reward and the maze), which were run in the cloud. For the actors of the circuit (3.6) and the small lesions (3.3) he repeated on his PC a sample of 5 individuals from each run, with identical results in all 190 lines and 8,960 measurements; the minimal system (3.6) has so far been run only in the cloud.

## References

- Aharonov, R., Segev, L., Meilijson, I. and Ruppin, E. (2003). Localization of function via lesion analysis. Neural Computation, 15(4), 885-913. https://doi.org/10.1162/08997660360581949
- Ahmad, A., Seth, P. and Sankarapu, V. K. (2026). Every ablation is a dose: counterweights and the semblance of self-repair. arXiv:2610.02173. https://arxiv.org/abs/2610.02173
- Aumann, R. J. and Shapley, L. S. (1974). Values of Non-Atomic Games. Princeton University Press.
- Baird, L. (1995). Residual algorithms: reinforcement learning with function approximation. ICML 1995.
- Bredenberg, C., Savin, C. and Kiani, R. (2024). Recurrent neural circuits overcome partial inactivation by compensation and re-learning. Journal of Neuroscience, 44(16), e1635232024. https://doi.org/10.1523/JNEUROSCI.1635-23.2024
- Dixit, S., Fakhar, K., Hadaeghi, F., Mineault, P., Kording, K. P. and Hilgetag, C. C. (2025). Who does what in deep learning? Multidimensional game-theoretic attribution of function of neural units. arXiv:2506.19732. https://arxiv.org/abs/2506.19732
- Fakhar, K. and Hilgetag, C. C. (2022). Systematic perturbation of an artificial neural network: a step towards quantifying causal contributions in the brain. PLOS Computational Biology, 18(6). https://doi.org/10.1371/journal.pcbi.1010250
- Farjadnasab, M. and Sirouspour, S. (2026). Mapless asynchronous coordination of heterogeneous robot teams via multi-agent reinforcement learning. arXiv:2612.17761. https://arxiv.org/abs/2612.17761
- Gibson, M., Newman-Norlund, R., Bonilha, L., Fridriksson, J., Hickok, G., Hillis, A. E., den Ouden, D.-B. and Rorden, C. (2024). The Aphasia Recovery Cohort, an open-source chronic stroke repository. Scientific Data, 11, 981. https://doi.org/10.1038/s41597-024-03819-7
- Guest, O., Caso, A. and Cooper, R. P. (2020). On simulating neural damage in connectionist networks. Computational Brain & Behavior, 3, 289-321. https://doi.org/10.1007/s42113-020-00081-z
- Hinton, G. E. and Shallice, T. (1991). Lesioning an attractor network: investigations of acquired dyslexia. Psychological Review, 98(1), 74-95.
- Huang, Y., Lin, J., Zhou, C., Yang, H. and Huang, L. (2022). Modality competition: what makes joint training of multi-modal network fail in deep learning? (Provably). ICML 2022, PMLR 162, 9226-9259. https://proceedings.mlr.press/v162/huang22e.html
- Keinan, A., Meilijson, I. and Ruppin, E. (2003). Controlled analysis of neurocontrollers with informational lesioning. Philosophical Transactions of the Royal Society A, 361(1811), 2123-2144. https://doi.org/10.1098/rsta.2003.1253
- Keinan, A., Sandbank, B., Hilgetag, C. C., Meilijson, I. and Ruppin, E. (2004). Fair attribution of functional contribution in artificial and biological networks. Neural Computation, 16(9). https://doi.org/10.1162/0899766041336387
- Li, M. and Janson, L. (2024). Optimal ablation for interpretability. NeurIPS 2024. https://arxiv.org/abs/2409.09951
- Meng, L., Gorbet, R. and Kulić, D. (2022). Partial observability during DRL for robot control. arXiv:2209.04999. https://arxiv.org/abs/2209.04999
- Nobari, H., Azimzadeh, E., Hassanlouei, H., Badicu, G., Pérez-Gómez, J. and Ardigò, L. P. (2021). Effect of physical guidance on learning a tracking task in children with cerebral palsy. International Journal of Environmental Research and Public Health, 18(13), 7136. https://doi.org/10.3390/ijerph18137136
- Ofir-Geva, S., Meilijson, I., Frenkel-Toledo, S. and Soroker, N. (2023). Use of multi-perturbation Shapley analysis in lesion studies of functional networks: the case of upper limb paresis. Human Brain Mapping, 44(4), 1320-1343. https://doi.org/10.1002/hbm.26105
- Otchy, T. M., Wolff, S. B. E., Rhee, J. Y., Pehlevan, C., Kawai, R., Kempf, A., Gobes, S. M. H. and Ölveczky, B. P. (2015). Acute off-target effects of neural circuit manipulations. Nature, 528, 358-363. https://doi.org/10.1038/nature16442
- Penedones, H., Vincent, D., Maennel, H., Gelly, S., Mann, T. and Barreto, A. (2018). Temporal difference learning with neural networks: study of the leakage propagation problem. arXiv:1807.03064. https://arxiv.org/abs/1807.03064
- Quintana, D., Bounds, H. A., Brown, J., Wang, M., Bhatla, N., Wiegert, J. S. and Adesnik, H. (2023). Dissociating instructive from permissive roles of brain circuits with reversible neural activity manipulations. bioRxiv. https://doi.org/10.1101/2023.05.11.540397
- Sasannia, S., Matsyuk, M., Wang, S. et al. (2026). Threshold effects, cognitive decline, and longitudinal changes in white matter hyperintensity volume. Stroke, 57(9), 2695-2708. https://doi.org/10.1161/STROKEAHA.125.054810
- Schlichting, R. D. and Schneider, F. B. (1983). Fail-stop processors: an approach to designing fault-tolerant computing systems. ACM Transactions on Computer Systems, 1(3), 222-238. https://doi.org/10.1145/357369.357371
- Schultz, W., Dayan, P. and Montague, P. R. (1997). A neural substrate of prediction and reward. Science, 275(5306), 1593-1599. https://doi.org/10.1126/science.275.5306.1593
- Singh, S., Ghosh, N. and Dai, T. (2026). Managing the human fallback: skill investment under improving AI and worker mobility. arXiv:2606.29111. https://arxiv.org/abs/2606.29111
- Sunehag, P., Lever, G., Gruslys, A. et al. (2017). Value-decomposition networks for cooperative multi-agent learning. arXiv:1706.05296. https://arxiv.org/abs/1706.05296
- Takahashi, Y. K., Langdon, A. J., Niv, Y. and Schoenbaum, G. (2016). Temporal specificity of reward prediction errors signaled by putative dopamine neurons in rat VTA depends on ventral striatum. Neuron, 91(1), 182-193. https://doi.org/10.1016/j.neuron.2016.05.015
- Toba, M. N., Malherbe, C., Zavaglia, M. et al. (2025). Analysis of clinical anatomical correlates of motor deficits in stroke by multivariate lesion inference based on game theory. Frontiers in Neuroscience, 19. https://doi.org/10.3389/fnins.2025.1409107
- Tsitsiklis, J. N. and Van Roy, B. (1997). An analysis of temporal-difference learning with function approximation. IEEE Transactions on Automatic Control, 42(5), 674-690.
- Wickens, C. D. and Dixon, S. R. (2007). The benefits of imperfect diagnostic automation: a synthesis of the literature. Theoretical Issues in Ergonomics Science, 8(3), 201-212. https://doi.org/10.1080/14639220500370105
- Winstein, C. J., Pohl, P. S. and Lewthwaite, R. (1994). Effects of physical guidance and knowledge of results on motor learning: support for the guidance hypothesis. Research Quarterly for Exercise and Sport, 65(4), 316-323. https://doi.org/10.1080/02701367.1994.10607635
- Zavaglia, M., Malherbe, C., Schlaadt, S., Nachev, P. and Hilgetag, C. C. (2024). Ground-truth validation of uni- and multivariate lesion inference approaches. Brain Communications, 6(5). https://doi.org/10.1093/braincomms/fcae251

