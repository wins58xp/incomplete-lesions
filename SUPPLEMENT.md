# Supplement to "Incomplete lesions that skew the map"

> The full details of what [ARTICLE.md](ARTICLE.md) summarizes. Sections and figures carry an S. This is the long version of the text of 2026-12-24. S1 to S5 in the paragraph on the averaged and summed readings (S3.5) are names of predictions, not sections. References that are not here are in the article.

## S0. Abstract

To find out what a brain region does, one lesions it and looks at what is lost. Multi-perturbation Shapley value analysis (MSA) improves on single lesions, but nobody knows whether its maps are right in real patients, where the answer is unknown. We built an artificial circuit of 12 regions, inspired by dopamine learning, in which each region is an independent process that communicates only through channels, and which learns a task of anticipating a reward. Because the circuit is fully known, it serves as ground truth. We ran about 800,000 lesion experiments in 20 individuals, reproducible bit for bit.

With all-or-nothing lesions, single lesions and per-region Shapley values do not see a redundant population of four dopamine regions, even though removing them together destroys half of the behavior. Treating it as a group, or splitting the group's value with the Owen value, recovers it. That redundancy depends on a modeling decision that usually goes unnoticed: if the population's signal is averaged, the four are redundant; if it is summed, they complement each other. It does not depend, however, on the four saying the same thing: if each one carries a different part of the signal, losing one still hardly shows in behavior, even though the learned value is spoiled.

The main result is what happens with incomplete lesions, which are the common ones in the clinic. A region that fails at times (intermittent) can leave the circuit worse than if it did not exist, and the map overestimates it. A region left weakened (attenuated) is underestimated by the map, and can be erased completely if the others compensate by learning. We replicated the latter in a different system, a network of modules with supervised learning, where an indispensable module goes from a Shapley value of 1.000 to 0.000 when attenuated, in all 20 individuals. If the lesion comes when learning is over, what almost disappears is the difference with intermittence, not the error: the module keeps on average 45 % of its value, and is erased in 11 of 20. And we replicated it in a third system, an actor-critic network trained with no roles set by hand, with both learning rules; but there attenuation hides more than intermittence only while the network learns poorly (60 % of the best gain): when we trained it well (88 %), the difference disappears with moderate or light damage, because both partial lesions almost entirely hide the one that compensates, and it comes back with heavy damage (1/4 health: 19 of 20 individuals). For the former we wrote a theory before running: silencing the failing unit is always available, so "worse than dead" requires that the system cannot silence it or that it learns by chasing its own prediction. Both conditions were confirmed by changing one thing at a time: with temporal differences, the intermittent region is worse than dead in 20 of 20 individuals; if value learns from the reward that actually arrived (Monte Carlo), it is better in 19 of 20, and this is not an effect of the learning rate. But temporal differences are not enough in general: in the module network, with a module that can be silenced, learning with temporal differences does not leave it worse than dead, nor does it, in the gain, in the third system, where that error trains everyone. What decides is how clean death is: with temporal differences, the dead region leaves everything before it silent, and with Monte Carlo it does not (section S5.8).

The two distortions are of different kinds. If, instead of choosing a damage level, one goes through the whole range of health with the Aumann-Shapley split, what attenuation hides reappears; what intermittence inflates stays inflated. Using very small lesions, as has been proposed, does not solve it: in a network that keeps learning, a damage of 1/8 shows an indispensable module in 100 of 100 individuals if it makes it fail at times, and in none if it weakens it.

In behavior there is another reason why failing at times can be worse than being absent. In 100 new individuals, an actor that fails at times leaves the circuit earning less than a dead actor does in all six cases tested (−0.051 to −0.076 after 200 trials, on a gain of 0.84 to 0.85), in good part because of a few individuals that collapse. The other actor could do the whole job, but it learns little while its partner gets it done. This is already known in people who work with automation; here a rule with nothing to fit sums it up: growing up for T trials with a partner that works a fraction q of the time is roughly like growing up alone for T(1 − q) trials. It holds approximately in the circuit and in a minimal system, where the harm disappears if the two share the credit. It is a rule of the simulation, not of people: in the two closest trials of dosed assistance that we found, practicing with help part of the time was better than practicing without it.

Finally, we tested the idea on data from 226 stroke patients. The prediction, written beforehand, was that partial damage would cost less than its share, as happens when what is damaged compensates. The opposite came out: it costs more (exponent 0.42, 95 % CI 0.25 to 0.59, where 0.25 is the smallest value tried; 1 would be proportional).

A lesion map says as much about how the region fails and how the system learns as about what the region does.

## S1. Introduction

### S1.1 Breaking to understand

The oldest way of finding out what a part of the brain is for is to see what is lost when it is missing. This is how patients with stroke have been studied for more than a century, and how it is done today in animals, with drugs or optogenetics. Unlike activity imaging, a lesion does not say which region becomes active during a task but which one is needed to perform it. Lesions are almost always made one at a time: if removing A loses behavior X, A takes part in X. The problem is that the brain is redundant: if two regions can do the same thing, removing either one changes nothing and the method concludes that neither is needed.

Keinan, Sandbank, Hilgetag, Meilijson and Ruppin (2004) proposed multi-perturbation Shapley value analysis (MSA): lesion many combinations of regions and split the effect with the Shapley value from game theory, which fairly divides what a team wins among its players. It has been used with stroke patients (Toba et al., 2025) and in artificial networks (Fakhar and Hilgetag, 2022; Dixit et al., 2025).

### S1.2 Are the maps right?

With patients there is no way to know, because nobody knows the answer. Fakhar and Hilgetag (2022) exhaustively lesioned an artificial network and showed that single lesions give biased results. Zavaglia et al. (2024) validated clinical methods with a function assigned in advance to one or two regions; the interactions they tested involved up to two regions.

This work follows that line with three things that make it harder and closer to the brain: regions that are real processes (a lesion means the process does not exist, and nobody tells the rest: they find out because its channel arrives closed), learned behavior, and a redundant population of four regions. And it adds what is most missing from the literature: incomplete lesions. In the clinic, the common case is that a region is damaged, not that it disappears; and in animal experiments, inactivations are partial or intermittent. A damaged region can fail at times, or keep working with fewer units. We ask whether the map depends on which of the two.

### S1.3 The circuit copies a classic finding

Schultz, Dayan and Montague (1997) showed that dopamine neurons encode the prediction error of a reinforcement learning algorithm, temporal differences: at first they respond to the reward, then to the cue that announces it, and if the reward does not arrive their activity dips right at the time it was due. For this the brain needs to know the time since the cue; Takahashi et al. (2016) showed that a lesion of the ventral striatum erases the temporal part of that signal and leaves the magnitude part. Our circuit reproduces that architecture in miniature, so what we find about its maps speaks to a circuit that neuroscience actually studies.

## S2. Methods

### S2.1 The task

Trials of 25 steps. A light turns on at step 5 and stays on. If the circuit "licks" at any step from 16 to 19, a reward of 1.0 arrives at step 20; each lick costs 0.05. Since the light stays on after the reward, licking on time requires knowing the time.

### S2.2 The regions

| regions | what they do |
|---|---|
| `reloj_luz`, `reloj_sonido` | turn "the cue started k steps ago" into a timeline (a vector of 25 with a 1 at position k) |
| `valor_1` to `valor_4` | each estimates the upcoming reward from its part of the two timelines, the light one and the sound one (the positions j with j mod 4 equal to its number) and from the presence of the light; the total value is the sum of the living ones; they learn with temporal differences (rate 0.1) |
| `dopamina_1` to `dopamina_4` | each computes the surprise (reward + value now − value before) plus its own noise (±0.1); value and actors learn from the average of the living ones |
| `actor_1`, `actor_2` | decide whether to lick (sigmoid of per-percept weights plus bias) and learn as actor-critic (rate 0.5); the circuit licks if either one licks |

Each region is a concurrent task that communicates only through channels. A lesioned region is not launched; the process that runs the trials finds out which ones are missing because their pulse channel arrives closed. Everything is written in SCAR Nous, our own language with tasks and channels, and compiled to C without fused operations, so that the results are bit-for-bit identical across machines and, in the samples, between the interpreter and the binary. Each experiment leaves a 64-bit fingerprint.

(Region names are kept as they appear in the code: `reloj` = clock, `luz` = light, `sonido` = sound, `valor` = value, `dopamina` = dopamine.)

### S2.3 Lesions, timing and individuals

- **Before learning:** the circuit learns for 200 trials with the lesion in place. **After:** it is trained healthy and the lesion is applied on top of what was learned, with 50 more trials.
- **Measures (8):** trials to learn, rewards, mistimed licks, the dip in surprise without reward, temporal precision (that dip divided by all the movement of the surprise in the trial), the surprise to the light, to a new sound, and the gain per trial (rewards minus the cost of licks).
- **Individuals:** 20 seeds. A result is robust if it has the same sign in all 20 and its mean is more than two standard errors from 0.
- **Multiple comparisons:** each result also has an exact two-sided sign test over the 20 individuals (with 20 of 20, p = 1.9 × 10⁻⁶), corrected with Holm-Bonferroni (α = 0.05) in two ways: within each family of results (each map) and with all 6,649 cells of the study together. All robust results survive both; those at 19 of 20 survive only within their family (`INVESTIGACION.md`, part 7).

### S2.4 Incomplete lesions

With health s on 4 levels:

- **Intermittent:** the region takes part in each step with probability s/4, decided by a pure function of (individual, region, step), without touching anyone's randomness. When it does not take part, its output fails.
- **Attenuated:** the region is a population with s of 4 units left: it always works, but contributes s/4 and learns with the gradient of that contribution.
- **Death at trial k:** the region closes its channels at trial k of learning.

An underlying rule, which we found while building it: a region learns from a surprise only if that surprise was computed with what it did. The first version did not follow it, and an intermittent value region ended up with values of 1.8 million; a stability control was kept.

### S2.5 Analysis

Exact Shapley values with all 4,096 combinations of the 12 regions; single lesions; Shapley values with four groups as players (clocks, value, dopamine, actors); Shapley interactions between groups, between pairs and of order 4; and the Owen value, which splits each group's value among its regions with the groups as blocks. For incomplete lesions, the partial map uses as the absent player the region at health 2/4 instead of dead.

### S2.6 The second system: a network of modules

To find out whether what is seen in the circuit is specific to the circuit, we built another system, deliberately different: six modules of 4 tanh units learn, from the error on each example (with no reward or surprise), the function y = sin(πa)·b + 0.8·tanh(2c) + 0.15·d. Each module sees some inputs and has a role set by hand: a redundant pair (`par_1`, `par_2`, which see a and b), an indispensable specialist (`fuerte`, the only one that sees c), one that contributes little (`debil`, sees d), a generalist (`general`, sees a, b and d) and a neighbor with its own fixed activity that contributes nothing (`ruido`). It is run without and with divisive normalization (Carandini and Heeger, 2012; each unit is divided by the total activity of those present), with the three forms of lesion and both timings: 18,240 experiments. The predictions (Q1–Q6) were written before running, and every design change made after looking at the healthy network or at one individual's sample was recorded with its reason (`INVESTIGACION.md`, part 6, section 10).

(Module names as in the code: `par` = pair, `fuerte` = strong, `debil` = weak, `ruido` = noise.)

### S2.7 The third system: a trained actor-critic network

To find out whether what we saw depends on the systems being hand-built, we built a third one with no roles set by hand: 10 modules of 6 tanh units, **all of them with all the inputs**, which learn as actor-critic a task with 4 cues announcing rewards of 1.0, 0.6, 0.3 or nothing at 8, 11 and 14 steps (the network must lick in the 3 preceding steps; each lick costs 0.05). The inputs are the cue, the time since the cue in 10 Gaussian bumps, and whether the network licked in each of the 3 previous steps. The error at each step trains the critic, the actor and all units; with TD the error is r + V(t+1) − V(t), and with MC, G(t) − V(t). With 8,000 episodes, rate 0.02 and the actor at half the critic's speed (chosen by looking only at healthy networks, before any lesion), the healthy network reaches 60 % of the best possible gain with both rules. The Shapley maps are exact (1,024 combinations of the 10 modules), with the three forms of lesion, both timings and both rules: 245,760 experiments. The predictions were written before running, and the changes made after looking at the healthy network were recorded (`INVESTIGACION.md`, part 9).

Because the healthy network did not reach the 80 % required by the control, we repeated the main test with a better-trained version (`tercero2.scar`): time enters as a clock per signal (the 10 bells, once for each signal, the classic representation in TD and dopamine models; Schultz and colleagues, 1997) and the actor learns at twice the critic's speed, also chosen by looking only at healthy networks. With MC it reaches 88 % of the best gain; with TD it does not go beyond 77 % in what we tried, because in some individuals the network stops licking for one signal and never rediscovers the reward, so this repetition is with MC only: 122,880 experiments (`INVESTIGACION.md`, part 9, section 12). We then added two damage levels, 1/4 and 3/4 health, to the same network: 163,840 more experiments (section 13).

### S2.8 Actors that fail at times

The earlier runs suggested that an intermittent actor also worsens behavior (the gain), something that did not reach robustness in the 20 individuals. Because we found it by searching among many comparisons, we tested it on **100 new individuals** (seeds 100 to 199): each actor dead or healthy 1/4, 2/4 or 3/4 of the time, from before learning, with 200 and with 800 trials (1,800 runs, counting those of the healthy circuit). To find out why it happens, another 100 individuals (seeds 200 to 299) were raised with a partner that worked 0, 1/4, 2/4, 3/4 or all of the time; then the partner was removed, learning was stopped, and the other actor was measured alone. Here significance is the sign test over the 100 individuals with Holm within this family, not the 20-of-20 rule, and these tests are not among the 6,649 cells of section S2.3.

The **minimal system** has nothing of the circuit: five cues, four actions and one correct action per cue. Two agents choose at random according to their preferences, and there is a reward if either one is right; each learns from the same surprise applied to its own action. One of the two works only in a fraction q of the trials (2,000 individuals, 50 to 12,800 trials). In the control, the two share the credit: they learn as if both had taken the action that won. The predictions were written before running (`INVESTIGACION.md`, parts 28 and 28 B).

### S2.9 Verification

Every long computation has an independent reference: Owen, the partial-lesion analysis, the training of the module network and its analysis are rewritten in Python and match (bit for bit in the fingerprints, or up to the rounding of the CSV). The long runs were done on a PC (Ryzen 5 5600X) and repeated in parts in the cloud with the same fingerprint. The Shapley values of each map add up to the difference between the empty and the complete system (efficiency), with errors below 1e-13. Each fingerprint holds for one SCAR version: since commit `aefb08e` of scar-nous, the exponential is SCAR's own, correctly rounded, and the weights change in their last bits (the measures do not); the runs up to the well-trained third system were done with the earlier version, and the damage-level run with the new one (`INVESTIGACION.md`, part 9, section 13). The runs of section S2.8 were done only in the cloud, with SCAR 0.6.0, and keep one fingerprint per experiment; `repetir_actores.py` repeats a sample in a few minutes and compares it line by line. The minimal system is written in C, and it was repeated with another program and other random numbers: 12 cases first, with differences of up to 0.004, and then the 69 of the rule, with the same typical error (0.063).

| run | experiments | fingerprint |
|---|---|---|
| all-or-nothing, 20 individuals | 163,840 | 15417289575478367850 |
| intermittent, 20 individuals | 217,440 | 18390863751038845668 |
| attenuated, 20 individuals | 215,840 | 11096472657912325524 |
| summed dopamine, 20 individuals | 163,840 | 14007126937385208604 |
| module network, 20 individuals | 18,240 | 1546395933863943128 |
| temporal differences vs. Monte Carlo | 360 | 6330227093369277879 |
| module network with TD and MC, 20 individuals | 10,720 | 15386673448290862625 |
| third system, 20 individuals | 245,760 | 14281241665172015275 |
| better-trained third system (MC), 20 individuals | 122,880 | 5953024603653802290 |
| better-trained third system, levels 1/4 and 3/4 | 163,840 | 16379441116031965002 |
| module network, health in eighths, 20 individuals | 76,800 | 4373270343309694294 |
| dopamine with different signals, 20 individuals | 30,720 | 12726337402312494915 |

## S3. Results with all-or-nothing lesions

### S3.1 The invisible population

Removing the four dopamine regions together, before learning, lowers the gain by between 0.403 and 0.642 in the 20 individuals (mean 0.512). Removing a single one barely changes it, and the sum of the Shapley values of the four lies between −0.088 and 0.010 (figure S1). Neither single lesions nor per-region Shapley values see the population.

The reason can be measured: of the 256 combinations of the other eight regions, adding the four dopamine regions helps in 96, hurts in 96 and changes nothing in 64. Learning without a clock, or without actors that know the time, is worse than licking at random; Shapley averages those circuits with the complete ones and the help cancels out with the harm.

Treated as one player, the population appears: the Shapley value of the dopamine group is positive in all 20 (0.083 to 0.193; mean 0.131). The Owen value splits it among the four in almost equal parts (0.032 to 0.033 on average, all robust), and the regions that are robust in the gain go from 3 to 7.

![Figure S1](figuras/figure_1.png)

**Figure S1.** The four dopamine regions, before learning, in the 20 individuals (one dot per individual; the bar is the mean). The group lesion destroys half of the gain; the sum of the per-region Shapley values sees less than nothing; the group Shapley value, which is also the sum of the Owen values of the four, partly recovers it. Source: `corrida_20/informe_20.txt` and `informe_grupos_20.txt`.

### S3.2 A redundancy of order 4

The interaction of the four dopamine regions together is negative in the 20 individuals (−0.037 to −0.185), but the mean of their six pairs lies between −0.008 and 0.024. A pairwise analysis, which is as far as many validations go, does not find it. The two actors, on the other hand, replace each other in pairs (interaction −0.133 to −0.568), and dopamine needs the clocks (0.292 to 0.448): learning is only useful if the time is known.

### S3.3 The map is right where the truth is clear

In temporal precision, `valor_3` weighs the most (Shapley 0.161 ± 0.011), the only region that sees step 19, on which the dip in surprise depends; `valor_1` and `valor_2` follow (0.052), and `valor_4`, which sees step 20 where the value is already almost 0, weighs the least (0.016). Without `reloj_luz`, precision falls to 0.003–0.133 (healthy: 0.461–0.688).

### S3.4 How many individuals are needed

Shapley values are much more stable across individuals than single lesions (in the gain, the deviation of `actor_1` is 0.059 with Shapley and 0.181 with the single lesion). And with few individuals one sees things that do not exist: before learning, five roles that were robust with five individuals (those of `valor_1` and `valor_4` in the gain, and those of three dopamine regions in precision) fell apart with twenty.

### S3.5 Redundancy depends on how the population is read

In all of the above, the surprise that reaches the learners is the average of the living dopamine regions, so a single one gives the same signal as four. In the brain, what reaches dopamine targets looks more like a sum. We tested the sum divided by 4, which with all four alive gives exactly the same, so the healthy circuit is bit-for-bit identical (figure S2).

With the average, a single living dopamine region sustains 94–107 % of the gain of four (depending on the individual, averaged over the four; taken separately, 93–117 %): the fall is abrupt. With the sum, 41–72 % (mean 58 %; taken separately, 32–76 %), below 93 % in the 20 individuals: the fall is gradual. The order-4 interaction tends to change sign: positive in 18 of 20 (mean +0.098), versus −0.132 with the average; but that tendency does not survive correction for multiple comparisons (p = 4.0 × 10⁻⁴ uncorrected; 0.31 with Holm within its family). What is robust is the gradual fall: the four go from redundant to complementary in the gain. What does not change: the group lesion, its Shapley value, and that dopamine needs the clocks. The predictions written in advance (`INVESTIGACION.md`, part 3) were partly met: S3 and S5 yes, S1 in part, S2 no, and S4 beyond what was expected.

![Figure S2](figuras/figure_2.png)

**Figure S2.** Mean gain before learning, with everything else healthy, by how many dopamine regions remain alive, with both readouts (20 individuals and all combinations of each number). Source: `corrida_20/resultados_semillas.csv` and `corrida_suma/resultados_semillas_suma.csv`.

### S3.6 With different signals, behavior still does not see the loss

The four dopamine regions of the circuit carry the same signal, and recordings show populations that do not. We tested two minimal versions of published ideas. In the **by-channel** signal, each dopamine region computes the surprise from a single value region, as in the feature-specific prediction error (Lee et al., 2024). In the **asymmetric** one, some amplify good news and others bad news, as in distributional dopamine (Dabney et al., 2020). In both, the average of the four is the usual surprise, so the healthy circuit learns the same (gain 0.843 in all three). We used 7 players (the 4 dopamine regions and the other three groups) and 30,720 experiments; the predictions were written beforehand (`INVESTIGACION.md`, part 14).

We expected redundancy to weaken, and it hardly did. By channel, losing one dopamine region costs more than with equal signals (17 of 20 individuals, corrected p 0.008), but very little: the gain drops from 0.843 to 0.820, 4 % of the cost of losing all four (figure S11a). The order-4 interaction does not change (−0.111 against −0.126; 10 of 20). Nor was it true that, after learning, losing one was worse for behavior than losing all four (10 of 20).

Inside, it is another matter (analysis done after seeing the result, uncorrected). When one is lost, temporal precision falls from 0.575 to 0.243, against 0.560 with equal signals (figure S11b); part of that fall is by construction, because the signal being measured is missing a channel. And if the loss comes after learning, the value error goes from 0.188 to 0.780, while with no dopamine at all it stays at 0.186 (figure S11c; 20 of 20): learning from an incomplete signal spoils what was learned more than not learning. Behavior does not give it away.

With the asymmetric signal, losing one does not show either (0.007), but the four are no longer copies: the order-4 interaction is positive in 17 of 20, against our prediction. Which one remains matters: with only the most optimistic one the gain is 0.053, worse than with none (0.332), and with only the most pessimistic one, 0.756.

![Figure S11](figuras/figure_11.png)

**Figure S11.** What remains with 0 to 4 dopamine regions alive and the rest healthy, with three kinds of signal and the average readout (dot: mean of 20 individuals; bar: from lowest to highest). **a**, gain per trial, lesion before learning. **b**, temporal precision, lesion before learning. **c**, value error (logarithmic scale), lesion after learning. Source: `senales_individuos.csv`.

## S4. Results with incomplete lesions

### S4.1 A region that fails at times can do more harm than a missing one

`valor_4` intermittent at 2/4 leaves temporal precision at 0.233; dead, at 0.396. It is worse when half-working in the 20 individuals (difference −0.163, robust). It is precisely the region whose real job is smallest: when it works it contributes almost nothing, and when it works at times it puts jumps into everyone's surprise. With intermittent lesions, the map overestimates it: its Shapley value in precision rises from 0.016 to 0.084. The region that is actually needed, `valor_3`, is the other way around: dead is worse than half-working, in all 20. In the other two, `valor_1` and `valor_2`, the tendency is that of `valor_4`, but it is not robust (17 and 15 of 20). So in this measure the result holds for one of the four value regions, not for any region that fails. In behavior it appears in the actors, for another reason (section S5.6).

### S4.2 The form of the lesion decides the direction

With the same region attenuated at 2/4 (always working, with half its units), precision stays at 0.499: better than dead in the 20 individuals (+0.103) and better than intermittent in the 20 (+0.266) (figure S3). It is not the weakness that does harm, it is the gaps.

But attenuation skews the map in the opposite direction (for the value regions taken together, not for each one: the full table is in section 3.1 of the article): the Shapley value of `valor_3` in precision drops from 0.161 to 0.014 and stops being robust, because at 2/4 the region learns larger weights and compensates (precision barely changes: 0.556 versus 0.575); only at 0/4 does it fall to 0.023. The intermittent lesion overestimates the region that gets in the way when it fails; the attenuated one underestimates the one that is needed but can compensate.

![Figure S3](figuras/figure_3.png)

**Figure S3.** Temporal precision with `valor_4` healthy, dead, intermittent at 2/4 and attenuated at 2/4, lesion before learning (mean of 20 individuals). Source: `INVESTIGACION.md`, part 4, sections 9 and 10.6.

### S4.3 When the lesion happens

If `actor_1` is missing from the start, `actor_2` learns the task and the gain stays at 0.831. If `actor_1` dies at trial 150, it stays at 0.466: worse in 19 of 20 individuals and better in none, with one tie (−0.365; it survives correction even with all cells together). The other actor never learned because it did not need to; section S5.6 shows that the same thing happens, by halves, when the partner fails at times. It is the simplest form of an idea well known in neurology: the same lesion does not have the same consequences depending on when it happens. Dopamine, by contrast, stops being needed before learning is complete: if it dies at trial 150, 94 % of the gain is recovered.

### S4.4 In a different system, attenuation again hides the one that compensates

In the module network, `fuerte` is the only one that sees c: dead, its Shapley value in precision on c is 1.000. Attenuated at 2/4, it is 0.000, in the 20 individuals and in both variants; intermittent, 0.504 (figure S4). Prediction Q1 (the ratio between the attenuated map and the all-or-nothing one, minus that of the intermittent one, negative and robust before learning) was met: −0.504 and −0.503, negative in all 20 of each variant.

The theory said that this difference requires the rest to keep learning after the lesion. Q2 confirms it: if the lesion comes when learning is over, the difference drops to −0.032 and −0.093 and stops being robust. But what disappears is the difference with intermittence, not the error (seen while revising the text; `INVESTIGACION.md`, part 31): without normalization and without learning, attenuated `fuerte` keeps on average 45 % of its all-or-nothing Shapley value, and intermittent, 49 %. The 45 % is an average of very different cases: 0 in 11 of 20 individuals, where two of the four units are enough, and from 0.71 to 1.41 in the other 9.

![Figure S4](figuras/figure_4.png)

**Figure S4.** Module network, without normalization: Shapley value of `fuerte` in precision on c, with the three maps, when the lesion is applied before learning and after learning (mean of 20 individuals). Source: `corrida_modulos/modulos_shapley.csv`.

In the same network, the other half was not replicated: with divisive normalization, intermittent `ruido` does not leave the network worse than dead (worse in 15 of 20, with a median of 3 ten-thousandths, not robust; the mean is +0.004 because of a single individual; Q4b), nor does the intermittent map overestimate it (Q5). The redundant pair behaves as expected (interaction −0.320, negative in all 20; Q6).

### S4.5 In a trained network with no roles, attenuation again hides the one that compensates

In the third system, nobody decided what each module does. Even so, before learning, the attenuated map lies below the intermittent one in proportion to the all-or-nothing map ((Σφ_aten − Σφ_inter) / Σφ_todo, over the modules that contribute): −0.53 with TD (negative in 20 of 20; corrected p 1 × 10⁻⁵) and −0.10 with MC (19 of 20; corrected p 2 × 10⁻⁴). If the lesion comes when learning is over, the difference disappears with both rules (+0.01 and +0.03). It is the same signature as in the module network: for attenuation to hide more than intermittence, the rest has to keep learning. The error, however, does not disappear: without learning, attenuation leaves them 0.29 with TD and 0.33 with MC, and intermittence 0.28 and 0.30, and with attenuation they fall below their value in all 20 individuals with both rules. With TD, attenuation hides them even more without learning than with it (0.29 versus 0.47). (The run was done on the PC; the analysis redone in Python from its files gives the same numbers, and 20 of its experiments, recomputed in the cloud, give the same fingerprints.)

With the better-trained network, however, the prediction is not met: before learning, the same quantity is −0.015, negative in only 12 of 20 individuals (p 0.50). The reason can be seen in Figure S7: with a network that learns well, **both** partial lesions almost entirely hide the one that compensates (intermittence leaves it 0.02 of its all-or-nothing Shapley value and attenuation 0.00), so there is no difference left to measure. What separated attenuation from intermittence in the previous phase depended on the network learning poorly. With this network, the intermittent map also slightly underestimates the 3 modules that contribute least (−0.031, in 20 of 20; corrected p 6 × 10⁻⁶), and no intermittent module is worse than dead. (Run on the PC; the Python analysis gives the same numbers and 10 random experiments, recomputed in the cloud, the same fingerprints.)

Does it depend on how much damage there is? With the same well-trained network, we repeated the partial maps at 1/4 health (heavy damage: the attenuated module keeps 1 of its 6 units; the intermittent one is whole in a quarter of the steps) and at 3/4 (light damage). With heavy damage, attenuation hides the one that compensates again: −0.24, negative in 19 of 20 individuals (corrected p 8 × 10⁻⁵). With light damage, it does not (+0.02; 13 of 20). The difference between the two levels is negative in all 20 individuals (Figure S8): the effect grows with the damage. So, in the third system, what attenuation does depends on two things: how much damage there is and how much the rest can learn. (The Python analysis gives the same numbers, and 10 random experiments, recomputed in the cloud with the same SCAR version, the same fingerprints.)

![Figure S8](figuras/figure_8.png)

**Figure S8.** The well-trained third system with three damage levels. For each individual (grey lines) and on average (blue), (Σφ_aten − Σφ_inter) / Σφ_all over the modules that contribute, before learning. With heavy damage (1/4) it is negative in 19 of 20; with moderate and light damage, it hovers around zero. Sources: `corrida_tercero2/tercero2_resultados.csv` and `tercero2_niveles_resultados.csv`.

Figure S7 puts the three systems side by side on the same scale: what share of its all-or-nothing Shapley value the map leaves to the one that compensates (`valor_3` in the circuit's precision, `fuerte` in the module network, the modules that contribute in the third system). Before learning, attenuation leaves it less than intermittence in all three: 0.09 versus 0.66 in the circuit, 0.00 versus 0.50 in the module network, 0.47 versus 1.01 with TD and −0.06 versus 0.04 with MC; with the well-trained third system, both leave it almost nothing (0.00 and 0.02). After learning, the difference disappears in the two systems that no longer learn with the lesion in place, and it remains in the circuit (0.34 versus 0.88), which does keep learning for 50 trials with it. The theory predicted that difference, not the whole error: the rest learning around the lesion explains why attenuation hides more than intermittence, but without learning both still leave the one that compensates far below its value (0.45 and 0.49 in the module network; 0.29 and 0.28 with TD; 0.33 and 0.30 with MC; 0.21 and 0.23 with the well-trained third system).

![Figure S7](figuras/figure_7.png)

**Figure S7.** Attenuation and intermittence in the three systems. For each one, the Shapley value of the one that compensates with the intermittent and with the attenuated lesion (both at 2/4), divided by its all-or-nothing Shapley value in each individual (the dotted line, 1); in the third system, the sum over the modules that contribute. Dot: mean of 20 individuals; bar: from lowest to highest. Sources: `corrida_20/shapley_semillas.csv`, `corrida_parciales/` and `corrida_atenuadas/analisis_parciales.csv`, `corrida_modulos/modulos_shapley.csv` (without normalization), `corrida_tercero/tercero_shapley.csv` and `corrida_tercero2/tercero2_shapley.csv` (the well-trained one).

### S4.6 With continuous health, one distortion is corrected and the other is not

The partial maps above depend on having chosen 2/4. The split of Aumann and Shapley (1974) avoids the choice: it integrates what each region contributes while all of them deteriorate together, from healthy to dead. We computed it by segments: in each one, the exact Shapley value between its lower and its upper level. With one segment it is the usual Shapley value; with any number it adds up to the same total. In the circuit we used the grids already run (quarters of health, the 4 value regions with the rest healthy), and in the module network, 76,800 new experiments in eighths. The predictions were written beforehand (`INVESTIGACION.md`, part 13).

With attenuation, `valor_3` recovers its value in temporal precision: 0.359, against 0.366 with all-or-nothing and 0.006 at 2/4 (figure S10a; 20 of 20 individuals, corrected p 6 × 10⁻⁶). In the module network, an eighth of health is enough for `fuerte` to do all its work: 100 % of its value lies below that level, while with intermittence it is spread evenly (figure S10c). Any map made at an intermediate level would call it useless.

With intermittence we expected something similar and it did not happen: to `valor_4`, which is hardly needed, the continuous split gives 0.088 and the map at 2/4 gives 0.121 (lower in 12 of 20; p 0.50), against −0.017 with all-or-nothing (figure S10b). The gaps do damage along the whole range, and averaging levels does not remove them. There is one case in which they are known to disappear: if learning is over, the continuous split of the intermittent lesion is the Shapley value in total precision, because the expected precision is the multilinear extension of the game (Owen, 1972). In that case the method adds no distortion.

![Figure S10](figuras/figure_10.png)

**Figure S10.** Lesion before learning, 20 individuals. **a** and **b**, circuit: Shapley value of `valor_3` and `valor_4` in temporal precision, in the game of the 4 value regions, with all-or-nothing (dashed line: its mean), at 2/4 and with continuous health (4 segments). **c**, module network: how much of the value of `fuerte` in the precision in c lies in each eighth of health (dot: mean; bar: from lowest to highest). Source: `continua_individuos.csv`.

This does not make the continuous split "the true one". It answers what each region contributes while everything deteriorates, not what happens if one is missing. In the already-trained module network, where removing half the units of every module is, on average, worse than having none (precision −0.62 against 0.00; worse in 13 of 20), the two maps differ a lot.

### S4.7 Lesioning very little does not always show the intact network

To see what each part does in the intact network, it has been proposed to lesion very little (Keinan, Meilijson and Ruppin, 2003), in networks that do not learn afterwards. We tested this in the module network with 100 new individuals: it is trained healthy, it is damaged, and it either learns no more or keeps learning for another 20,000 steps. We used their method, functional contribution analysis, and Shapley. Their lesion, carried over to modules, is that the module is wrong at times: with probability λ it outputs what it would say for another example. A map reveals `fuerte`, which nobody can replace, if it gives it at least half of the share it gets with all-or-nothing lesions and if precision varies by at least 0.005 across the 64 combinations. The criterion and the predictions were written beforehand (`INVESTIGACION.md`, part 30). This is the count of individuals in which their method reveals `fuerte` with the smallest damage, λ = 1/8:

| damage of 1/8, 100 individuals | no more learning | keeps learning |
|---|---|---|
| wrong at times | 60 | 100 |
| silent at times | 53 | 100 |
| weakened, loses units | 21 | 0 |
| weakened, all units give less | 90 | 0 |

With learning, the form of the damage decides everything. If the module is wrong or silent at times, the small lesion works better than without learning: it reveals it in all 100. If it is weakened, it reveals it in none, because the rest adjusts and precision hardly varies (0.0003 between the best and the worst combination). Shapley gives the same: 100 and 0. These were the main predictions. What they saw is also replicated: the smaller the lesion, the better the method predicts (100 of 100).

Two things did not come out as we expected. Without learning, their lesion reveals `fuerte` in only 60 of 100, not in a clear majority (corrected p 0.057); with Shapley, in 26. That count depends on how the method is fitted: rewritten with another curve and another search (`cotejo_contribucion.py`), the four rows without learning give 77, 68, 19 and 92, and with 77 the prediction would have been met; the four with learning give the same, 100, 100, 0 and 0. The reason, seen afterwards: with that lesion the redundant pair gets twice what it gets with all-or-nothing (0.28 against 0.14 and 0.12, medians). Also, removing units in order hides `fuerte` in most individuals even without learning, because a small damage touches only its last unit. That is why we added the last row afterwards, where all units give less: there the contrast, 90 against 0, is due to learning.

Part of it is arithmetic. If all units give a fraction q, 1 − q of the answer is missing and the squared error grows as (1 − q)². Without learning, with all modules damaged in this way, the loss is 0.2499 of the total with half the damage and 0.0156 with 1/8 (medians of 100 individuals; the calculation gives 0.25 and 0.0156). It does not hold if whole units are removed: losing half of everyone's costs 1.45 times what losing them all costs (median), because they were tuned to one another (`INVESTIGACION.md`, part 33).

### S4.8 In patients, partial damage costs more than its share

Is the signature of attenuation seen in patients? We used the Aphasia Recovery Cohort (Gibson et al., 2024): 226 people with left-hemisphere stroke, almost all chronic (median 721 days), with the damaged fraction of 12 arterial territories and their WAB-AQ, a language score from 0 to 100. Comparing a map with complete lesions against one with the typical fraction is not enough by itself: with a loss proportional to the damage they would already differ, by arithmetic. The question is whether the loss is proportional: WAB = a + b·age − Σ βᵢxᵢ^γ, with βᵢ ≥ 0. If what is damaged compensates, γ > 1. The design and the predictions were written before relating the lesions to the score (`INVESTIGACION.md`, part 12).

The prediction was not met. The exponent is 0.42 (95 % CI 0.25 to 0.59, where 0.25 is the smallest value of the grid; with one that goes down to 0.05, the exponent is 0.45 and the CI, 0.15 to 0.60, with 400 resamples, `cotejo_pacientes.py`; p 0.008 against simulations with γ = 1 and the same lesions; 0.016 corrected): with it, damaging a quarter of a territory costs 56 % of what losing it entirely costs, and the partial map adds up to 2.15 times what proportion would give (figure S9). The model predicts out of sample (R² 0.50, against 0.43 with age and lesion volume). The direction holds without the sign constraint, with a logistic output and, in an analysis done after seeing the result, without the quarter of smallest lesions. The second prediction, about the insula alone, was not met either, but its slopes are not well separated from those of its neighbors and we do not interpret it.

![Figure S9](figuras/figure_9.png)

**Figure S9.** Data from 226 patients. **a**, fit according to the exponent γ; the dot is the best one, with its 95 % CI (2,000 patient resamples), and the band is where 95 % of the estimates would fall if the loss were proportional (2,000 simulations). **b**, Shapley value of each territory at its typical partial damage, against its value if the loss were proportional; the 5 territories with value 0 are not drawn. Sources: `datos_reales_perfil.csv` and `datos_reales.csv`.

What holds is the shape of the loss, not the order of the territories: they are damaged together, and only 3 of the 12 have an interval that does not reach 0. The complete-lesion map is also an extrapolation, because only the insula appears entirely damaged.

## S5. When a region that fails at times leaves things worse than dead

### S5.1 The theory

If a module fails at times, a learning system always has a way out: silence it, so that its contribution is 0 when it is present. Silenced, an intermittent module is the same as a dead one. So, if learning finds the best it can do, the intermittent case cannot end up worse than the dead one. The argument rests on four assumptions, and "worse than dead" can only appear if one of them breaks:

1. that the module can be silenced;
2. that learning reduces a fixed error (temporal differences do not: their target is their own prediction of the next step, which moves with the failing module; that their update is not the gradient of any fixed objective is known: Baird, 1995; Tsitsiklis and Van Roy, 1997);
3. that what is measured is the same as what is learned;
4. that there has been enough time to learn. This one was not in the theory we wrote before tests 1 to 4: we added it afterwards, and sections S5.6 and S5.7 deal with it.

An immediate consequence: after learning, if there is no more learning, an intermittent module can never leave the squared error worse than dead, because each example sees either the healthy system or the system without it, and the mean error is a mixture of the two. That is how it went in the module network: in total precision, no intermittent module ended up worse than dead, at any time; in the measures of a part, which are not the error being learned, there were cases (assumption 3).

### S5.2 Test 1: that it cannot be silenced

In the module network we fixed the output weight of `ruido`, whose activity was already fixed, so that it cannot be silenced. If c is what it adds to the output when present, the theory predicts, without fitting anything, that intermittent at 2/4 lowers precision by q(1−q)c²/var(y), with q = 1/2.

With the weight fixed, intermittent was worse than dead in 19 of 20 individuals (with the weight free, in 12 of 20, median 0); this survives correction within its family, but not with all cells together. The missing one is the individual where `ruido` adds almost nothing (c = −0.001), where the theory predicts 0 and 0.000 was measured (to three decimals). What was measured follows the prediction with a slope of 1.05 and a maximum absolute error of 0.0022 (figure S5). The two predictions, as written (robust in all 20, and relative error under 20 % in each individual), are not met: the criteria did not allow for an individual with c ≈ 0. We left it that way and changed the rule for what followed: when an effect depends on a size that can be 0, the criterion is written on the size.

![Figure S5](figuras/figure_5.png)

**Figure S5.** Test 1: difference in total precision between `ruido` intermittent at 2/4 and dead, with its output weight fixed, against what the formula predicts, in the 20 individuals. Source: `corrida_peor/callar_20.txt` (3 decimals).

### S5.3 Test 2: temporal differences vs. Monte Carlo

In the circuit we changed a single thing: how the value regions learn. With Monte Carlo, the value target at each step is the reward that actually arrived from that step to the end of the trial; that does reduce a fixed error. Dopamine, surprise and the actors do not change, and what is measured is still the shape of the surprise over time, which is not what Monte Carlo learns. Thus, the result separates assumption 2 from assumption 3. With the temporal-difference rate (0.1), the healthy circuit with Monte Carlo diverged; the rate (0.02) was chosen by looking only at the healthy circuit, for its lowest value error.

| `valor_4` intermittent at 2/4 minus dead | temporal differences | Monte Carlo |
|---|---|---|
| temporal precision | −0.163, worse in 20 of 20 (robust) | +0.161, better in 19 of 20 (survives only within its family) |
| value error | −0.095 | −0.015 |

With Monte Carlo the effect does not just disappear: it reverses (figure S6). The other three value regions are also better intermittent than dead with Monte Carlo. Since Monte Carlo uses a smaller rate, we added a control after seeing the result: with temporal differences and the same rate of 0.02, intermittent `valor_4` is still worse than dead in all 20 (−0.069). It is the rule, not the rate. Assumption 3 alone is not enough: with Monte Carlo something that is not learned is still being measured, and there is no effect.

![Figure S6](figuras/figure_6.png)

**Figure S6.** Test 2: difference in temporal precision between `valor_4` intermittent at 2/4 and dead, with value learning by temporal differences (with its own rate and with the Monte Carlo rate) and by Monte Carlo (mean and range of 20 individuals). Source: `corrida_peor/peor_20.txt` and `peor_tasa_20.txt`.

### S5.4 Test 3: temporal differences in the module network

To see whether temporal differences are enough in another system, the module network (the variant without normalization) learned a task with time, changing only where the target comes from: episodes of 5 steps with the same input and the reward y(a, b, c, d) at the end; with TD, the target at each step is the prediction of the next step, and with MC, the reward. Both use the same rate (0.1), chosen by looking only at the healthy network; with no rate does the healthy network with TD reach 0.9 in all 20 individuals (the lowest stays at 0.855), and this is reported as such. The predictions were written before running (`INVESTIGACION.md`, part 8); there are 10,720 experiments, with a Python reference that gives the same fingerprints.

With TD, intermittent `ruido` at 2/4 does **not** leave the network worse than dead: the difference is −0.0001 (negative in 15 of 20; corrected p 0.083). The main prediction is not met. What does repeat, in small form, is that the rule changes the direction in which the intermittent map errs about the part that contributes nothing: with TD, its intermittent Shapley value lies above the all-or-nothing one (+0.007, in 16 of 20), and with MC, below (−0.020, in 16 of 20); both pass correction by a very small margin (corrected p 0.047). After learning, no intermittent module is worse than dead, with either rule, as the theory says.

Thus, in the circuit temporal differences are necessary (with MC the effect reverses), but they are not sufficient in general. One difference between the two systems, which we did not test, is that in the circuit the TD error is the learning signal for everyone (the dopamine surprise, which the actors also use), whereas in the module network it only moves the output's prediction and the module can be silenced.

### S5.5 Test 4: TD that trains everyone, in the third system

In the third system, the TD error is the learning signal for everyone, like the dopamine surprise in the circuit. If that were what was missing in the module network, "worse than dead" should appear here with TD. It does not: in the 3 modules that contribute least, the difference between intermittent and dead is +0.0005 with TD (corrected p 0.82) and −0.002 with MC (0.53). The intermittent map again errs in different directions depending on the rule for those modules: with MC it underestimates them, robustly (−0.018, in 20 of 20; corrected p 1 × 10⁻⁵), and with TD it lies just above (+0.004, in 15 of 20; it does not survive correction). After learning, no intermittent module is worse than dead.

Thus, "worse than dead" is a real phenomenon of the circuit, for which temporal differences are necessary (test 2), but neither TD alone (test 3) nor TD training everyone (test 4) produces it in the other two systems, measured in the error or in the gain. What else is needed is dealt with in section S5.8.

### S5.6 In behavior: a partner that fails at times is worse than an absent one

Everything above measures temporal precision, which is the shape of a signal. In the gain, which is behavior, the value regions show nothing similar, but the actors do. In 100 new individuals, the circuit earns less with an intermittent actor than with that actor dead in all six cases (figure S12a):

| the actor works | `actor_1`, 200 trials | `actor_2`, 200 | `actor_1`, 800 trials | `actor_2`, 800 |
|---|---|---|---|---|
| 1/4 of the time | −0.051 (92) | −0.053 (91) | −0.009 (72) | −0.005 (73) |
| 2/4 | −0.072 (93) | −0.076 (91) | −0.024 (78) | −0.030 (76) |
| 3/4 | −0.068 (87) | −0.063 (94) | −0.056 (84) | −0.050 (81) |

In parentheses, in how many of the 100 it is worse; all corrected p values are below 1 × 10⁻¹². For reference, the circuit earns 0.840 when healthy and 0.854 or 0.842 with one actor dead: the two do the same thing and one is enough. With four times as many trials, the mean harm falls from −0.064 to −0.029, and not evenly (we saw this afterwards): it almost disappears if the actor fails most of the time and hardly falls if it fails little.

The effect is common but small in most individuals, and large in a few. With 200 trials, the median ranges from −0.017 to −0.050, and between 2 and 11 of the 100 lose more than 0.3; with 800, the median does not go beyond −0.005.

The cause shows when the healthy actor is measured alone (figure S12b). The less the partner it grew up with failed, the worse it does without it, with no exception in either actor: with 800 trials and without `actor_1`, its gain is 0.925 if it grew up alone, 0.924, 0.904 and 0.736 if the partner worked 1/4, 2/4 and 3/4 of the time, and 0.401 if it always worked. This was the prediction that could have brought the explanation down. The other one, that in each of the 12 intermittent cases it would end up worse than the one raised alone, was met in 11. The failing actor does not get in the way: when it is there it gets the job done, and the other one learns little. If it is always absent, the other learns to do everything; if it never fails, nobody notices what the other does not know. The worst lies in between.

### S5.7 A rule with nothing to fit, and how far it goes

If the healthy actor only gets useful lessons when the other one is missing, in T trials it gets T(1 − q). Let g(T) be what an actor raised alone for T trials earns by itself. The rule says that one raised with a partner that works a fraction q of the time earns, by itself, g(T(1 − q)), and that the harm relative to an absent partner is (1 − q)·[g(T) − g(T(1 − q))]. Since g is measured separately, there is nothing to fit.

- **In the circuit**, the root mean square error is 0.059 over the 12 cases (the criterion written beforehand was 0.10 or less). It is right at 1/4 and 2/4; at 3/4 it errs more, too low with 200 trials (0.491 against 0.610 in the worst case) and too high with 800 (0.866 against 0.780).
- **In the minimal system**, it is 0.063 over 69 cases, but it almost always falls short (by 0.034 on average and 0.206 at most): something is also learned while the other one is there. The rule is a floor rather than an equality.
- **The worst partner changes with how much has been learned** (figure S12c). In the minimal system it works about half of the time with 100 trials (50 % in this run and 40 % when repeated with different random numbers), 70 % with 200, 80 % with 400, 90 % with 800, and 95 % with 1,600 and 3,200. In the long run, the most harmful partner is the one that hardly ever fails. The two predictions about this were not met as written, because they asked for it at every duration: with 50 trials no harm can be made out, and from 6,400 on there is no harm left to measure. The harm in this system is also small: 0.015 of reward at most.
- **The cause is the credit.** If the two agents share the credit for the action that won, the harm disappears (less than 0.001).

![Figure S12](figuras/figure_12.png)

**Figure S12.** Partners that fail at times. **a**, circuit: gain with an intermittent actor minus the gain with that actor dead, lesion before learning (average of the two actors in 100 individuals; bar: 95 % CI of the mean). **b**, circuit: gain of the healthy actor by itself; in gray, raised alone for T trials; in color, raised with an intermittent partner and placed at T(1 − q) (100 individuals; bar: 95 % CI). If the rule were exact, the points would fall on the line. **c**, minimal system: reward of the two together minus that of one alone, by how much the other one works; the symbol marks the most harmful partner (mean of 2,000 individuals; the 100-trial line continues outside the frame). Sources: `corrida_actores/` and `corrida_redundantes/informe_regla.txt`.

**It does not hold for people in general.** The rule assumes that nothing is learned while the other one gets the job done. We looked for real cases that could contradict it, and the closest ones do. In 25 children with cerebral palsy who practiced with a hand guiding them in 0, 25, 50, 75 or 100 % of the attempts, the rule would have said that 0 % was best and that each higher dose would be worse (Nobari et al., 2021). Four days later, and without help, the 75 % group made fewer errors (8.45) than those at 0 % (11.11), 25 % (11.71) and 100 % (11.93). It could not be told apart from the 50 % group (9.71; p 0.57), nor could the other groups from one another. That permanent help teaches no more than none does fit the general idea; that help three times out of four teaches more does not. There are five children per group, with a statistical power of 62 % according to its authors. In golf with a robotic arm, the group guided in half of the strokes improved and the one that practiced without guidance did not (Bested et al., 2019). Help often teaches people. In a high school, by contrast, an artificial intelligence that gave answers did worsen performance once it was taken away (17 % lower in an exam taken in the same class; Bastani et al., 2025), which goes in the direction of the rule. But another version, which gave hints instead of the solution, did not worsen it detectably: what kind of help it is matters, and not only how much, something the rule does not consider. Nor does it explain the mice of Quintana et al. (2023): according to it, six days of silencing in a third of the trials should have been enough to recover, and they were not. We leave it as what it is: a description of redundant parts that learn only from their own action.

### S5.8 Why: clean death

*(Parts 32, 33 and 37 of `INVESTIGACION.md`. The predictions were written before each run, in rounds; the explanation was completed after seeing the results of part 32, and part 37 tested it with predictions written beforehand.)*

**The chain.** Position p of the trial (steps since the light) belongs only to value region number (p % 4) + 1. With temporal differences, the weight of each moment copies that of the next. In an ideal circuit, with no noise or presence feature and with the reward always given, the end point can be worked out by hand. If `valor_4` is dead, the chain is cut at its last moment before the reward: everything before it is worth 0 and one jump remains. If it works a fraction q of the time, the value gets through each gap multiplied by q, and the jumps outside the reward add up to (1 + 2q)(1 − q³). With Monte Carlo all moments are worth the same whether or not the region is there: dead, there are two jumps at each gap; at times, only when it is missing. `valor_3` is the exception because it owns the last moment before the reward: dead, the reward is never announced.

| `valor_k` at 2/4 minus dead, precision | theory | ideal circuit, rate 0.1 | real circuit |
|---|---|---|---|
| TD: `valor_1`, `valor_2`, `valor_3`, `valor_4` | −0.128, −0.137, +0.214, −0.119 | −0.157, −0.165, +0.190, −0.149 | −0.053, −0.029, +0.211, −0.163 |
| MC: `valor_1`, `valor_2`, `valor_3`, `valor_4` | +0.164, +0.152, +0.171, +0.200 | +0.166, +0.152, +0.169, +0.197 | +0.110, +0.098, +0.154, +0.161 |

The signs of the real circuit were known before the theory was written, so they do not count as a test. With TD, the precision measured in the ideal circuit departs from the theory by up to 0.056 (0.03 was asked for: not met); this is the wobble of the weights, because with rate 0.01 and 40,000 trials it departs by 0.018. With MC, 0.004.

**The main prediction failed.** We thought the cause was each moment having a single owner. With the moments shared by the four regions, in the real circuit `valor_4` at times is still worse than dead (−0.137, in 20 of 20). When it is dead, the others cover for it and precision stays at 0.546, almost that of the healthy circuit (0.575). In the ideal shared circuit the effect disappears with time: D goes from −0.129 (200 trials) to −0.354 (1,000), −0.129 (4,000) and 0.000 (16,000) with TD, and from −0.295 to −0.004 between 200 and 1,000 with MC. With TD, silencing the failing one also has to travel along the chain.

**In another system.** The network of 10 modules, with the reward always given, no licking and a clock in 2-step boxes, learns to predict the reward for 8,000 episodes. Module at 2/4 minus dead, average of 11 pairs of module and signal, 20 individuals: with an owner, −0.017 with TD and +0.023 with MC; shared, −0.009 with TD and −0.007 with MC (this last control was added afterwards). All four have the same sign in all 20. With 32,000 episodes, the shared one with TD falls to −0.003 and is still negative in all 20; it was predicted to disappear, and that was not met.

| the region, at its moment | dead, with TD | dead, with MC |
|---|---|---|
| is the only one | clean: it silences what comes before; at times is worse, permanently | dirty: it jumps at each gap; at times is better |
| others cover for it | clean; at times is worse, until they silence it | clean; at times is worse, until they silence it |

**The test on intermediate rules.** The target of each moment becomes a mixture, TD(λ): the reward, plus (1 − λ) times the value of the next moment, plus λ times the target of the next moment. At the end point, the value that travels backwards is multiplied at each moment of the damaged region by m = λ + (1 − λ)q, and by m = λ if it is dead. With λ = 0 and λ = 1 it gives the same as the previous theory. The predictions were uploaded before simulating.

| `valor_4` at 2/4 minus dead, precision | λ = 0 | 0.25 | 0.5 | 0.75 | 1 |
|---|---|---|---|---|---|
| theory | −0.119 | −0.022 | +0.063 | +0.133 | +0.200 |
| ideal circuit (negative in, of 20) | −0.127 (20) | −0.027 (20) | +0.061 (0) | +0.133 (0) | +0.201 (0) |
| real circuit (negative in, of 20) | −0.056 (20) | −0.017 (15) | +0.055 (5) | +0.126 (4) | +0.161 (1) |

The theory places the change of sign at λ = 0.35, 0.39 and 0.31 for `valor_1`, `valor_2` and `valor_4`, and says that `valor_3` does not change; so it was in the ideal circuit. In the 80 precisions (4 regions, 4 levels of health and 5 rules; rate 0.01 and 40,000 trials) the largest difference is 0.021. The real circuit uses 200 trials and rate 0.02: it does not reach the end point, and in `valor_1` and `valor_2` the mean is no longer clearly negative with λ = 0 (+0.007 and −0.003). It is the same circuit, not a new system.

This raised another question: whether, conversely, damage reveals which rule a circuit uses. In a blind test with 60 secret values of λ, in the ideal circuit, the difference between failing at times and being dead guesses them with a median error of 0.025. But the dead region alone does better (0.001), so that comparison is unnecessary and we do not propose it.

**A limitation of the circuit.** With 16,000 trials instead of 200, and `valor_4` at 2/4, the values of the real circuit blow up in all 20 individuals, with an owner or shared; with the region healthy or dead, they do not. A small change in the weights grows by 0.00098 per trial with TD, rate 0.1 and the presence feature, and does not grow without the presence feature, with rate 0.02, or with MC at that rate (`estabilidad.py`). What makes them blow up is the randomness of the failures, not the rule on average. That a stable average is not enough is known in mathematics (Durmus et al., 2021). The results of this work use 200 trials, and `valor_4` at times is worse than dead with rate 0.02 as well (section S5.3).

### S5.9 In a maze of 1,000 places: the bottleneck

*(Part 38 of `INVESTIGACION.md`. The theory, the design and the predictions were uploaded before training any damaged network.)*

**The system.** There are 25 moments with 40 places each. From each place one moves, at random, to one of 3 places of the next moment; the links are different in each individual. Each place of the last moment pays 1 with a probability of its own, between 0.5 and 1. A network of 500 modules of 4 tanh units learns to predict the reward; input and output weights both learn, and each module sees 2 places of one moment. The damaged region occupies four moments (the 5th, 10th, 15th and 20th) and covers 4, 8, 12, 16 or 20 of the 20 modules of each. It is lesioned before learning and fails as a whole, moment by moment. There are 660 networks, 20 individuals per case, with 4 million walks each; the rate (0.02, falling to 0 in the second half) was chosen by looking only at the healthy network in 2 individuals.

**The theory.** The target of each place is the average of the places that follow it, and those of the region count only by m = λ + (1 − λ)q. If the region covers the whole moment, when dead it cuts the chain, as in the circuit. If it covers a part, value still arrives through the other paths: the earlier places expect something, and passing through the dead region leaves a large jump. This is different from other regions covering for the dead one at the same place (section S5.8): there the signal stays whole, here a gap remains.

Failing at times at 2/4 minus dead, in the share of the surprise that falls on the reward when it is omitted; in parentheses, in how many of 20 failing at times is worse:

| rule | covers 4 | 8 | 12 | 16 | 20 |
|---|---|---|---|---|---|
| TD, theory | +0.096 | +0.048 | +0.002 | −0.049 | −0.113 |
| TD, networks | +0.096 (0) | +0.048 (0) | +0.002 (7) | −0.050 (20) | −0.114 (20) |
| λ = 0.5, theory | +0.123 | +0.104 | +0.076 | +0.050 | +0.026 |
| λ = 0.5, networks | +0.124 (0) | +0.103 (0) | +0.076 (0) | +0.050 (0) | +0.025 (0) |
| MC, theory | +0.134 | +0.183 | +0.182 | +0.157 | +0.129 |
| MC, networks | +0.116 (0) | +0.158 (0) | +0.161 (0) | +0.142 (0) | +0.119 (0) |

With TD and with λ = 0.5, mean precisions depart from the theory by 0.002 at most. With MC, the noise of the reward keeps the network fluctuating (healthy, 0.701 versus 0.784 in the theory) and they depart more, but the signs are the same. The six predictions were met.

**What it does not prove.** With separate inputs, the network can learn any value at each place, so it arrives at the end point that the theory computes: this shows that the explanation holds in another problem and with random paths, not that it holds in a network whose modules share what they see. The change near 12 of 20 depends on this maze, on the health and on the measure. It measures surprise, not behavior.

## S6. Discussion

### S6.1 What it means for a lesion map

A lesion map is not a property of the regions alone. It depends on how the region fails and on how the rest learns:

- **An attenuated lesion hides the one that is needed**, and more so if the rest can compensate by learning. In two hand-built systems, a region that is needed comes to look dispensable, and in the third, while it learns poorly, it loses more than half of its value. Without learning the error does not go away: on average it is left with less than half (sections S4.4 and S4.5). With the third one well trained, attenuation hides more than intermittence only with heavy damage (1/4 health); with moderate or light damage, the two hide the one that compensates almost equally: what sets attenuation apart depends on how much damage there is and how much the rest can learn. In the clinic, a damaged region that keeps half-working in a patient who has already had time to readapt may appear in the map with a smaller role than it has.
- **If several damage levels can be measured, it is better to go through them than to choose one.** That corrects what attenuation hides, but not what intermittence inflates. And if one has to be chosen, the smallest is not for that reason the most faithful: if the system keeps learning, a small damage that weakens hides an indispensable part completely, and one that makes it fail at times shows it (section S4.7).
- **An intermittent lesion inflates the one that gets in the way when it fails**, and the region can leave the system worse than if it did not exist, if the system cannot silence it (test 1) or, in the circuit, because it learns with temporal differences (test 2). Temporal differences are not enough: they do not produce it in the module network (test 3) nor in the third system, where their error trains everyone (test 4). Since the dopamine circuit is believed to learn with temporal differences and its error is the learning signal for many (Schultz et al., 1997), intermittent or noisy inactivations in that circuit can make a region look more important than it is; this would have to be checked in each circuit.
- **Among redundant parts, one that fails at times can hide that the other one did not learn.** In our systems this worsens behavior more than absence does (sections S5.6 and S5.7), and in the long run the worst partner is the one that fails little. The useful question, then, is not only how much the damaged region contributes, but what the healthy one can do when left alone; in an artificial system that can be measured directly.
- **A redundant population needs to be treated as a group**, and its very redundancy depends on how the rest reads the population (average or sum), something a model usually decides without saying so. Its parts saying different things is not enough for single lesions to see them in behavior: it is worth measuring the signal too, not only what the animal or the patient manages to do.
- **In patients we did not see the signature of attenuation, but the opposite.** By arterial territory, a little damage costs a lot. One possible explanation, which we did not test, is that a territory is not a population of equal units, like our attenuated modules, but has critical parts. Others found the opposite in another disease: with white matter hyperintensities, cognition drops only past a volume threshold (Sasannia et al., 2026), so this shape should not be taken as general. The artificial systems say what can happen to a map and why; they do not guarantee that it dominates in a given cohort.

### S6.2 Relation to what is already known

The most direct precedent comes from the group that created multi-perturbation Shapley analysis, in an earlier method of theirs, functional contribution analysis. In artificial agents, the contributions change a lot depending on whether the lesioned neuron is silenced or made to fire at random (Aharonov et al., 2003). They then graded the lesion: the neuron transmits well most of the time and is wrong at times, with a frequency that can be lowered (Keinan, Meilijson and Ruppin, 2003). As it is lowered, the relative contribution of some neurons rises and that of others falls: it rises for a neuron with memory, because a rare error has long effects that frequent errors mask. That is, that failing at times changes the map, and not in the same direction for every region, was already known. There are two differences. They grade a single way of failing; we compare two, failing at times and being weakened, at the same health. And their network does not learn after the lesion. That matters for their conclusion, that very small lesions are the ones that best show what each part does in the intact network. With their method and a network that keeps learning, it holds for their form of damage and fails completely for the other (section S4.7).

That the form of damage changes the outcome has been known for decades in computational neuropsychology: connectionist models have been damaged by removing connections or units, adding noise to weights or activations, or scaling weights, and these forms are not equivalent (Hinton and Shallice, 1991; Guest, Caso and Cooper, 2020). In the interpretability of artificial networks, the conclusion of an ablation depends on what the switched-off part is replaced with (zero, the mean, samples from other examples, an optimized value; Li and Janson, 2024), and it is debated that an ablation may underestimate a component because those downstream adjust, even when intermediate doses are measured (Ahmad et al., 2026); that adjustment is immediate, not learned. In the validation of clinical mapping, Zavaglia et al. (2024) already used graded contributions, proportional to how much of the region is damaged, but of a single form and without learning after the lesion; and Ofir-Geva et al. (2023) already treated graded damage as a problem specific to perturbation Shapley, which they solve with a predictor. With learning after the lesion, the closest precedent is Bredenberg, Savin and Kiani (2024): in recurrent networks that keep learning, an inactivation applied on and off (half of the trials) takes much longer to compensate than a continuous one. That intermittent failure is harder to compensate was therefore already known; they do not build a map or compare with a network without that population. In animal experiments, a transient inactivation can have effects that a permanent lesion does not (Otchy et al., 2015; Wang et al., 2015), and silencing visual cortex intermittently impairs the task while silencing it in a sustained way allows recovery (Quintana et al., 2023); in those cases, the transient manipulation is worse because the rest has not yet adapted, whereas in our circuit the intermittent region is worse than dead after 200 trials of adaptation, because of the learning rule. In the clinic, "lesion load" is treated as a quantity (Seghier, 2023), without distinguishing how the region fails. That faulty activity can be worse than none has clinical precedents in paradoxical functional facilitation (Kapur, 1996) and in therapeutic lesions for Parkinson's disease. And that redundancy makes Shapley undervalue is proven in theory for negative interactions (Chang, Lee and Choi, 2025). Co-adaptation (Hinton et al., 2012) and critical periods in networks (Achille et al., 2019) are precedents for the effect of lesion timing. Owen is widely used in interpretability for groups of variables; we did not find it in brain lesion mapping.

The cause in section S5.6 is not new either. In multi-agent reinforcement learning, an agent that stops learning while another one gets the job done is called a "lazy agent" (Sunehag et al., 2017); in networks with several sources of information, the sources compete and only some are learned (Huang et al., 2022); in motor learning, the guidance hypothesis says that practicing with too much physical help harms what remains afterwards (Winstein et al., 1994); and with automation, the more the machine does, the worse people respond when it fails (Onnasch et al., 2014; in 9 studies the relation is moderate, τ = −0.34, one-tailed p 0.03, and they did not measure directly whether the skill is lost). With artificial agents it has already been seen that the partner that earns the team the most reward can be the worst one for what the other learns (Bhati et al., 2023).

The idea behind the rule of section S5.7 is also known, and in the study of automation it is written into models: the more reliable the help, the less the person practices (Singh et al., 2026), and using it can leave them worse off than not having it (Caosun and Aral, 2026). Nor is it new to compare help that fails with having no help: a synthesis of experiments places the limit near 70 % reliability, below which help is worse than nothing (Wickens and Dixon, 2007). There the harm comes from the times when the help is wrong, and the worst is unreliable help; in our systems it comes from what the other does not learn, and in the long run the worst is the one that hardly ever fails. What we add is therefore limited: measuring that effect, level by level, between redundant parts that learn together; a simple form, g(T(1 − q)), that can be checked without fitting anything; and seeing that the worst partner shifts with what has been learned. We did not find those three things, but the search was short and read mostly as abstracts (`INVESTIGACION.md`, parts 28 B and 29).

What we did not find done, in a review of PubMed (480 papers screened, 74 included), general searches and an artificial intelligence index (`INVESTIGACION.md`, parts 10, 15 and 29; the list is in `revision/cribado_pubmed.csv`): a ground-truth comparison of two forms of incomplete lesion within a mapping method, in a system that keeps learning, showing that they skew the map in opposite directions; and the use of the known property of temporal differences to explain when an intermittent region leaves things worse than dead, tested by changing one condition at a time. The general fact that failing at times can be worse than being absent is not ours: in robot teams, several models finish sooner without communication than with a very broken one (157 against 165 steps and 222 against 240 in one of them, with no error margins; Farjadnasab and Sirouspour, 2026), and in engineering it is a classic principle that a part that fails by going silent is easier to cover for than one that keeps giving bad signals (Schlichting and Schneider, 1983). That an error spreads to earlier moments with temporal differences was also known (Penedones et al., 2018). We did not find it used to explain why death is clean with one rule and not with the other (`INVESTIGACION.md`, parts 32 and 33). That predicting the next step is more fragile than using the reward when data are missing at times has already been proposed in robot control, with partial support (Meng et al., 2022). That the form of damage matters is not new, nor that failing at times shifts the map; what we propose as new is the direction of each distortion, its conditions and the test.

### S6.3 Limitations

- These are three small systems. Two are hand-built; the third is trained, but has 10 modules (to have exact Shapley values); its better-trained version only learns well with MC (88 %), not with TD (77 % at most). In the first two, the ground truth is set by the design: it serves to find out whether a method is right, not to say what the brain is like.
- The half "intermittent inflates the one that gets in the way" was shown in the circuit and explained by its mechanism, but was not replicated in the module network, neither with weak normalization nor learning with temporal differences (test 3), nor in the third system (test 4); section S5.8 proposes what produces it, with an explanation completed after seeing the results and later tested on intermediate rules and in a maze (section S5.9), where no maps were computed. In the network of 10 modules "worse than dead" did appear, but it was small and with another task and another measure.
- With temporal differences and a value region that fails at times, the circuit cannot be trained indefinitely: with 16,000 trials the values blow up (section S5.8).
- Several decisions were made by looking at the healthy system or at one individual before the twenty-individual runs, and some controls were added after seeing a result. Everything is recorded in the design documents, with date and reason.
- The actor results (sections S5.6 and S5.7) come from a single circuit, a single task and two actors that do exactly the same thing, plus a minimal system where the effect is very small. The mean is driven in good part by a few individuals. The rule is approximate, and the closest real cases do not follow it. Of the studies in people we read in full those of Nobari et al., Bastani et al. and Onnasch et al.; the others, as abstracts. The two that contradict the rule are small.
- The test of small lesions (section S4.7) comes from a single network of six modules. The lesion of Keinan et al. is for yes-or-no neurons; we carried it over to modules and measured its level by the frequency of the error, not by the information lost, and we rewrote their method. The counts without learning change with the way it is fitted; those with learning do not.
- Some predictions were not met, and others were met in part; they are reported as they were written.
- The 19-of-20 tendencies (test 1, and that with Monte Carlo the intermittent region is better than dead) only survive correction within their family, and the sign change of the order-4 interaction with the sum does not survive. All robust results survive even with all 6,649 cells together.
- The patient data have no ground truth, and come from a single time point per person. With the lesions of this cohort, a true exponent of 2 would be detected only 58 % of the time, so the value 0.42 may be inflated; the direction is safer. The cohort gathers people with aphasia, which can make small lesions look costlier; removing the smallest quarter did not change the direction, but does not rule this out. Nor does an image say whether a region fails at times, so that half remains untested in patients.
- The different dopamine signals are minimal versions, and the by-channel signal is broadcast to all regions. If each channel has its own circuit in the brain, losing one might switch off only that channel. What we say about the value error was looked at after seeing the result.

### S6.4 Next steps

Make the map with the attenuated lesion in large networks that others have already trained for real tasks (we made no maps in the maze), and test it on data from inactivations in animals; repeat the patient analysis with another cohort and by voxels, to find out why a little damage costs so much; look, in circuits that learn with dopamine, for whether intermittent inactivations inflate regions; and complete the literature review with Scopus or Web of Science: the one in this work covers all of PubMed, but for computer science it was a single pass, with a general search engine and an artificial intelligence index; it was done without a second reviewer, most papers were read only as abstracts, and its PubMed queries missed one of seven known papers (`INVESTIGACION.md`, parts 15 and 29).

## References

- Achille, A., Rovere, M. and Soatto, S. (2019). Critical learning periods in deep networks. ICLR 2019. https://arxiv.org/abs/1711.08856
- Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö. and Mariman, R. (2025). Generative AI without guardrails can harm learning: evidence from high school mathematics. PNAS, 122(26), e2422633122. https://doi.org/10.1073/pnas.2422633122 (correction of one author's affiliation, with no change to the results: https://doi.org/10.1073/pnas.2518204122)
- Bested, S. R., de Grosbois, J., Crainic, V. A. and Tremblay, L. (2019). The influence of robotic guidance on error detection and correction mechanisms. Human Movement Science, 66, 124-132. https://doi.org/10.1016/j.humov.2019.03.009
- Bhati, R., Gottipati, S., Mars, C. and Taylor, M. E. (2023). Curriculum learning for cooperation in multi-agent reinforcement learning. arXiv:2312.11768. https://arxiv.org/abs/2312.11768
- Caosun, M. and Aral, S. (2026). The augmentation trap: AI productivity and the cost of cognitive offloading. arXiv:2604.03501. https://arxiv.org/abs/2604.03501
- Carandini, M. and Heeger, D. J. (2012). Normalization as a canonical neural computation. Nature Reviews Neuroscience, 13, 51-62. https://doi.org/10.1038/nrn3136
- Chang, W., Lee, M. and Choi, J. (2025). Rethinking Shapley value for negative interactions in non-convex games. ICLR 2025. https://iclr.cc/virtual/2025/poster/29127
- Dabney, W., Kurth-Nelson, Z., Uchida, N., Starkweather, C. K., Hassabis, D., Munos, R. and Botvinick, M. (2020). A distributional code for value in dopamine-based reinforcement learning. Nature, 577, 671-675. https://doi.org/10.1038/s41586-019-1924-6
- Durmus, A., Moulines, E., Naumov, A., Samsonov, S. and Wai, H.-T. (2021). On the stability of random matrix product with Markovian noise: application to linear stochastic approximation and TD learning. COLT 2021, PMLR 134, 1711-1752. https://proceedings.mlr.press/v134/durmus21a.html
- Hinton, G. E., Srivastava, N., Krizhevsky, A., Sutskever, I. and Salakhutdinov, R. R. (2012). Improving neural networks by preventing co-adaptation of feature detectors. arXiv:1207.0580. https://arxiv.org/abs/1207.0580
- Kapur, N. (1996). Paradoxical functional facilitation in brain-behaviour research: a critical review. Brain, 119(5), 1775-1790. https://doi.org/10.1093/brain/119.5.1775
- Lee, R. S., Sagiv, Y., Engelhard, B., Witten, I. B. and Daw, N. D. (2024). A feature-specific prediction error model explains dopaminergic heterogeneity. Nature Neuroscience. Preprint: https://doi.org/10.1101/2022.02.28.482379
- Onnasch, L., Wickens, C. D., Li, H. and Manzey, D. (2014). Human performance consequences of stages and levels of automation: an integrated meta-analysis. Human Factors, 56(3), 476-488. https://doi.org/10.1177/0018720813501549
- Owen, G. (1972). Multilinear extensions of games. Management Science, 18(5, part 2), 64-79. https://doi.org/10.1287/mnsc.18.5.64
- Seghier, M. L. (2023). The elusive metric of lesion load. Brain Structure and Function, 228, 703-716. https://doi.org/10.1007/s00429-023-02630-1
- Wang, J., Bast, T., Wang, Y. C. and Zhang, W. N. (2015). Hippocampus and two-way active avoidance conditioning: contrasting effects of cytotoxic lesion and temporary inactivation. Hippocampus, 25(12), 1517-1531. https://doi.org/10.1002/hipo.22471
