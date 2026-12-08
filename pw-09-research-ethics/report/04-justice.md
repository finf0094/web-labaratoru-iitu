# 4. Justice: Fairness in Participant Selection and Treatment

## 4.1 The principle

Justice asks "who ought to receive the benefits of research and bear its burdens?" [@belmont1979]. The Belmont Report (Part C, 3. Selection of Subjects) warns against choosing participants because they are "readily available" or easy to manipulate, and against excluding groups from the benefits. The lecture adds a practical side: research with poorer communities is fair only if it does not take their time without return, and working only with people who are "available and enthusiastic" may leave the most vulnerable even more marginalised [@iied2014]. APA Principle D, Justice, asks researchers to make sure that their "potential biases" do not lead to unjust practices, and Principle E names race, ethnicity, language and socioeconomic status among the differences to respect [@apa2017].

## 4.2 Justice in the pilot: who carries the burden

The pilot targets students in remote regions of Kazakhstan, because that is where the network problem lives: Kazakh proctoring systems are estimated to need about 1 Mbit/s, which remote settlements may not have [@team2026article]. Choosing them is justified — they are the group that will benefit — but it is also a risk: they are easy to burden (time, mobile data, stress) and their voices are rarely heard. The selection rules in Table 4 keep the burden proportional.

: Table 4. Justice in participant selection and treatment

| Group or situation | Risk of injustice | Measure in the pilot |
|------------------------|------------------------------|----------------------------------------------|
| Students in remote regions | Carry the burden of testing (time, mobile data) | Mobile data compensated; results shared with them first; they also receive the improved system |
| Urban students with good internet | Excluded, so the comparison is biased | Include them as a comparison group; the same procedure for both |
| Students with old or weak computers | The device tier "none" makes an attempt count as unproctored and shows a marker | Record the device tier of every participant; report whether low tiers concentrate in some regions; markers are context only |
| Students with disabilities or who read aloud | Head movement or speaking triggers flags | Per-student exceptions: the examiner can stop tracking chosen signals (e.g. voice) for one student |
| Darker skin, poor lighting, glasses, headscarf | Face detector misses the face more often | Measure false-flag rates per subgroup; dark frames never produce "no face"; human review |
| Students under 18 | Cannot give full consent themselves | Not included: the pilot recruits university students aged 18 and over |
| Kazakh-, Russian- and English-speaking students | Consent not understood | Information sheet and interface in all three languages |

University students are normally adults, so the special protections for children do not apply; the age check is still part of the consent form. If the system is later tried in schools or colleges with students under 18, parental permission and the child's own assent will be required.

## 4.3 "A network drop is never a violation" as a principle of justice

In most proctoring systems a lost connection closes the session or raises suspicion. This is not a neutral technical rule: it moves the cost of bad infrastructure onto the students who live where the infrastructure is bad. The platform's rule that a network drop is never a violation is therefore a justice rule, not only a usability feature. It is written into the team's principles ("the exam works without internet: everything is written to the device and delivered later") and into the consent screen ("Losing the network is not a violation") [@examrepo2026]. The pilot must check that the rule holds in practice: the proportion of flags per student should not grow with the number of network drops.

## 4.4 Dilemma 3: the detector flags students with darker skin more often

*Scenario.* After the pilot the team finds that "no face" markers appear about twice as often for students with darker skin as for others, mostly in poorly lit rooms.

*Analysis.* This is not hypothetical. Yoder-Himes et al. analysed about 357 students and found that students with darker skin tones and Black students were significantly more likely to be flagged for review by a commercial proctoring product, and women with the darkest skin most of all [@yoderhimes2022]. Burgess et al. showed similar problems in the face classifier of a widely used legal exam suite [@burgess2022], and Buolamwini and Gebru found the largest errors of commercial face-analysis systems for darker-skinned women [@buolamwini2018]. A system that flags one group more often makes that group carry more suspicion, more reviews and more stress. Even if a human decides in the end, the extra attention itself is a burden [@isbell2023].

*Decision.* (1) The team publishes the subgroup result honestly, as a limitation, instead of hiding it. (2) The "no face" marker gets a lower weight in review priority; the platform's calibration page already lowers the weight of a marker kind that examiners mostly dismiss (down to ×0.25) and never decides anything automatically [@examrepo2026]. (3) The preflight check advises on lighting before the exam starts. (4) The team does **not** collect faces to retrain the model: since 6 December 2026 the team uses only ready pre-trained models and does not gather training data [@examrepo2026]. Instead it compares other pre-trained detectors and thresholds on the pilot's aggregated results. Skin tone is recorded only if the participant agrees, by self-report or by a coarse scale, and only for this analysis.
