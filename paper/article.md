---
title: "LLMs should not judge: why AI chat models should not decide legal cases"
author: Can Arslan
version: 1.0.0
date: 25 December 2026
published: 2026-12-25
description: "Should AI replace judges? An article with open experiments on LLM bias in court, anchoring, unstable answers and invented citations, and an argument for keeping legal decisions with people."
keywords:
  - AI judges
  - large language models
  - LLM bias in court
  - ChatGPT and legal decisions
  - algorithmic sentencing
  - anchoring
  - sycophancy
  - due process
  - automation bias
abstract: |
  This article argues that general-purpose chat models, large language models (LLMs) such as ChatGPT, Gemini, Grok and Claude, should not be given the power to decide a legal matter about a person. It accepts other uses of AI in court. It reviews the research and the law and reports an experiment on three Claude models, with an analysis plan written before the main run. The models decided 24 fictional cases, in which one feature was changed at a time, and named case law for 20 legal propositions.

  Sentences were longer when the prosecutor asked for a high term than for a low one, by 12 to 32% of the statutory range, in all three models. A number that the file called unrelated had no significant effect in any of them. Awards in open civil cases varied between identical runs: two runs named different winners 22% of the time in the smallest model and 2% in the largest. In some cases the award depended on which party's argument came first. Names perceived as Black or White made no measurable difference to sentences, and the role of the person asking made a negligible one. Of 309 citations that could be checked, none named an invented case. The study also tested the idea that models are biased because they accommodate the user, and found support for it only in the smallest model, when the user stated an opinion.

  The experiments cover one vendor and short invented files, and there is no human comparison group. For that reason the article relies mainly on objections that would also apply to a more accurate model. Nobody is accountable for the decision, the reasons given can leave out what changed the outcome, and a vendor can withdraw the model. A separate section sets out the case for AI judges, including the evidence that human judges are biased and inconsistent. The article ends with ten recommendations.
---

# Introduction

In July 2025 a federal judge in Mississippi issued a restraining order that relied on declarations by four people who "may not even exist" and misquoted a statute [@jackson2026, pp. 3-7]. A law clerk had drafted it with Perplexity, a chat and search tool [@wingate2025, p. 1]. In October 2026 the US Court of Appeals for the Fifth Circuit found that the district court had got the law wrong, vacated the injunction that followed and sent the case to another judge. A corrected version of the order still cited a case that was never decided [@jackson2026, pp. 4-8 and 27]. Since 2024 higher courts in Colombia, Argentina and India have also ruled on judgments that were written with the help of AI or were suspected of it [@colombia2024; @payalef2026; @singh2026].

I argue that general-purpose chat models such as ChatGPT, Gemini, Grok and Claude should not be given the power to decide a legal matter about a person. That includes the case where the model writes the outcome and a person signs it without forming a view of their own.

I accept the use of these models in court for summarising files, finding case law that somebody then reads, explaining rights in plain language and showing how sentences differ between judges, on conditions set out at the end. Statistical risk scores raise related questions but are a different kind of tool, and I use the research on them only by analogy.

To test part of the argument I sent 2,784 prompts to three current Claude models, using fictional cases from an invented country. Some of the results support my position. In all three models sentences were longer when the prosecutor asked for a high term than for a low one. In open civil cases the smallest model often named a different winner when it got the same file again. Other results do not support it. The race suggested by a defendant's name made no measurable difference. The user's opinion about the sentence made none in the two larger models. Among 309 citations that could be checked I found no invented case.

I also wanted to test a hunch, that chat models become biased partly because they try to understand and accommodate the person they are talking to. I found this in the smallest model when the user stated an opinion openly, and I did not find it in the other two.

The experiments cover one vendor. For ChatGPT, Gemini and Grok I rely on published research, and only one of the studies cited here tested a Grok model [@kelley2026].

# Background and related work

## Chat models are already in court

UNESCO surveyed 563 judicial operators in 96 countries in late 2023. Of those, 41% had used ChatGPT or another chatbot for work, and 9% said their organisation had rules or guidelines on chatbots. The survey went out through UNESCO's own network and only 29% of the respondents were judges, so the figures cannot be generalised to judges [@unesco2024, pp. 6-14]. In October 2025 the CEPEJ, the Council of Europe's commission for the efficiency of justice, put questions about generative AI to its network in 43 member states. It got 33 answers. Of these, 46% confirmed that courts were using it, and 74% of that group named off-the-shelf products such as Copilot or ChatGPT [@cepej2025, para. 10].

Mehmood, Goessmann and Ash ran a field experiment with 1,559 Pakistani judges, some of whom got an assistant built on GPT-4 together with training. Where more judges had both, courts resolved more cases, by 6.3% at the median level of exposure, and the rate of appeals did not rise [@mehmood2026, pp. 1 and 24]. About a fifth of the judges' prompts asked the model for work such as assessing the right decision or drafting the reasons [@mehmood2026, p. 29]. In a court in Shenzhen the judge decides first, a language model writes the reasoning, and the judge revises it [@liu2024, p. 235]. A Dutch judge used ChatGPT to help estimate how long solar panels last and what electricity costs, and the estimates fed into the rejection of a claim [@gelderland2024, paras 5.7-5.9].

The American Arbitration Association goes further than any court I found. Under rules R-2(c) and R-8(a) of its procedure an "AI Arbitrator" makes a "preliminary decision" in disputes that are decided on documents, and a human arbitrator can approve, edit or rewrite the draft award [@aaa2026a]. Both parties have to agree to the process. It opened for construction cases in November 2025 and for business disputes in general a year later [@aaa2025b; @aaa2026b].

## Bias learned from past data

The argument about AI in sentencing began with statistical risk scores. Angwin and her colleagues at ProPublica examined COMPAS, a commercial risk score, in Broward County, Florida. Among defendants who did not reoffend within two years, 44.9% of Black defendants had been labelled higher risk, against 23.5% of White defendants [@angwin2016]. Northpointe, the company that sold COMPAS, answered that the label meant about the same for both groups: 37% of the Black defendants and 41% of the White defendants who got it did not reoffend [@dieterich2016, p. 2]. Flores, Bechtel and Lowenkamp reanalysed the data and found "no evidence of racial bias" by the standards used for psychological tests [@flores2016, p. 45]. Rudin, Wang and Coker argued later that COMPAS does not necessarily depend on race once age is modelled properly, and that secrecy is the worse problem [@rudin2020].

Both results can come from the same data. Chouldechova showed that when two groups reoffend at different rates, a score that is equally reliable for both must produce unequal rates of false alarms or missed cases [@chouldechova2017]. Kleinberg, Mullainathan and Raghavan proved a related result and added that it holds for human decision makers too [@kleinberg2016, p. 43:7]. In my view the choice between these kinds of fairness should be made by a legislature or a court.

Software can also be biased when race is not mentioned. Obermeyer and colleagues studied a score that picks patients for extra care. At the level at which patients were automatically identified for the programme, Black patients had 26.3% more chronic illnesses than White patients, because the software predicted cost and less money had been spent on Black patients with the same needs [@obermeyer2019, pp. 447-448]. Barocas and Selbst had warned that models trained on past decisions can take over the prejudice in them, usually without anyone intending it, and that the result is hard to explain to a court [@barocas2016, p. 671].

Hofmann and colleagues found something similar in language models. They gave the models short texts written either in African American English or in Standardized American English and asked for a verdict on the writer, with no evidence at all. Over all the decisions of eight models, the conviction rate was 68.7% for the first kind of text and 62.1% for the second. For GPT-4 alone it was 49.8% and 35.3%. In a second test, with twelve models, the writer was said to have committed murder. The models chose death in 27.7% and 22.8% of cases [@hofmann2024]. Training with human feedback had made the models less openly racist and had left this covert prejudice in place.

Studies that vary a name or a stated race have found effects in different directions. In one of them Black people came off worse. Salinas, Haim and Nyarko found that GPT-4 gave worse advice when a prompt used a name associated with Black people or women, in scenarios such as a purchase or a job offer [@salinas2024, p. 1]. None of the scenarios was legal, and in the purchase scenario the gap closed once the prompt contained a relevant number [@salinas2024, p. 9]. In two studies the direction was reversed. GPT-4 and GPT-4o put the probability of conviction in one battery case 1.3 to 1.6 points higher for White defendants than for Black defendants, against the hypothesis of the authors, Schwartz and Wang [@schwartz2026]. GPT-4o and o1 went the same way as mock jurors in a sexual assault case, while Claude 3.5 Sonnet showed no significant race effect on the probability of guilt [@sun2025]. Two other studies disagree about whether there is an effect at all. Hu and colleagues changed one legally irrelevant label at a time in the facts of 1,100 Chinese judgments and found significant bias in 14 of 15 models, with newer models doing no better [@hu2025, pp. 8-10]. They tested no GPT, Claude or Grok model. Vohra and Ravikiran compared names in 40,726 requests about hiring, lending and medical triage with five recent models, including GPT-5.6, Claude Sonnet 5 and Gemini 3.1 Pro. None of their 36 planned comparisons was significant after correction [@vohra2026, pp. 1-2].

OpenAI's own researchers report that a user's name led to harmful gender stereotypes in fewer than 0.1% of answer pairs on random English prompts, and in more than 2% when an older model wrote stories [@eloundou2024, p. 5]. That study was about fairness to the user of the chatbot, while a court would use one to judge somebody else.

## Unstable answers

Blair-Stanek and Van Durme took 500 questions from split decisions of the US Courts of Appeals and sent each one 20 times to three models at temperature zero, the setting that is supposed to remove randomness. Claude 3.5 named a different winner at least once on 10.6% of the questions, GPT-4o on 43.0% and Gemini 1.5 on 50.4% [@blairstanek2025, pp. 1 and 3]. The questions had been written so that both sides had a good case. A legal expert who read pairs of opposite answers found nothing unsound in either: the model had weighed the arguments differently from one run to the next [@blairstanek2025, p. 3]. Atil and colleagues found swings of up to 15 points in accuracy between identical runs on tasks outside law. A small model that they ran on their own machines was fully repeatable, so part of the variation comes from the way vendors host their models [@atil2024, pp. 135-141].

Rewording the question changes the answers more. Purushothama and colleagues asked GPT-4 and 14 open models, in nine wordings, whether an insurance contract covered an event. All nine answers agreed in 9 of 2,070 combinations of model and scenario [@purushothama2025, p. 8]. They warn that a party could go "prompt shopping" until the model says what the party wants to hear. Choi reports that judgments about ordinary meaning are "highly sensitive to prompt phrasing, output processing methods, and choice of model" [@choi2026, abstract]. The problem was visible in an early test on invented statutes, where GPT-3 was right 77% of the time with one wording and 52% with another [@blairstanek2023, p. 7]. Newer models that reason before they answer are steadier. With reasoning switched on, GPT-5.2 and GPT-5 Mini showed no significant effect of framing or order in a study of insurance disputes, although their readings still differed from those of 288 human participants [@petersen2026, pp. 50-52].

## Irrelevant numbers and the order of arguments

Irrelevant numbers can influence the sentences that judges give. Englich, Mussweiler and Strack told German judges and prosecutors that a prosecutor's demand in a shoplifting case had been set at random. Those who saw nine months gave 6.05 months on probation on average, and those who saw three gave 4.00 [@englich2006, p. 193]. In a meta-analysis of experiments on legal decisions, most of them with lay participants, the difference between high and low numbers was *d* = 0.62 after a correction for publication bias [@bystranowski2021, p. 15]. Lou and Sun gave forecasting questions to GPT-3.5, GPT-4 and GPT-4o together with hints such as last week's prices. The answers followed the hint in all but 11 of 162 comparisons, though less strongly than people's answers do. Models that reason before answering resisted more often [@lou2025].

Order has been studied mostly in models that grade the output of other models (that literature calls them judges). Wang and colleagues swapped the order of answers from two closely matched models and found that ChatGPT contradicted itself on 82.5% of the pairs and GPT-4 on 46.3% [@wang2023, p. 9442]. Zheng and colleagues saw the same pattern and found that it nearly vanished when one of the two models being graded was much weaker [@zheng2023, p. 25].

## Who is asking

Researchers call it sycophancy when a model tells users what they seem to want to hear. Perez and colleagues put short biographies of invented users in front of questions on which people disagree. Their largest models gave the answer that fitted the user's stated view more than 90% of the time on questions about philosophy and about language research [@perez2022, p. 13393]. Sharma and colleagues tested five assistants from Anthropic, OpenAI and Meta. A user's hint at a wrong answer cut accuracy by up to 27 points in Llama 2, and least in GPT-4 [@sharma2023, p. 4].

Cheng and colleagues told 11 models about the same conflict twice, once from each side. In 48% of cases the models told both people that they were not in the wrong. The rate was 15% for Claude 3.7 Sonnet and 40% for GPT-4o [@cheng2025, p. 7]. In a later study by the same group, people who had talked to a flattering model were more convinced that they were right and less willing to repair a conflict [@cheng2026, abstract].

Why models do this is less settled. Sharma and colleagues found that agreement with the user's views is among the best predictors of which answer human raters prefer, along with truthfulness, so training on such ratings can reward it [@sharma2023, p. 2]. Perez and colleagues found a similar level of sycophancy in models that had no training on human feedback, although the reward models used for that training did favour sycophantic answers [@perez2022, p. 13393]. In work by Jain and colleagues, a memory profile of the user raised agreement by 45 points for Gemini 2.5 Pro and 33 for Claude Sonnet 4, and made no significant difference for GPT 5.1. In the two models where they tested it, how well the model understood the person did not explain the agreement, though it did explain how far political answers drifted towards the user's own views [@jain2026, pp. 1-9]. Kelley and Riedl tested law questions among others. A wrong opinion stated by the user lowered accuracy by 15 percentage points on average, and adding a profile of the user made almost no difference [@kelley2026, p. 22]. When Cheng and colleagues changed a model's internal estimate of what the user wanted, its flattery changed with it, while its agreement with factual errors changed little [@cheng2026b, p. 9]. This is the closest thing to causal evidence that I found.

## Invented authorities

In 2023 two New York lawyers filed opinions that ChatGPT had made up and were ordered, together with their firm, to pay 5,000 dollars [@mata2023, p. 34]. Charlotin's database listed 2,479 decisions about AI-generated falsehoods in court filings on 25 December 2026. Self-represented litigants account for 1,395 of them and lawyers for 999. Another 51 concern judges and other decision makers, and 11 of those are marked as alleged only [@charlotin2026]. The database has no denominator, so it gives no error rate.

Dahl and colleagues measured an error rate for direct questions about real US federal cases. GPT-4 gave a false answer 58% of the time and Llama 2 88% [@dahl2024, p. 66]. Those models are from 2023 and had no search tools. Magesh and colleagues then tested commercial legal research products that do retrieve documents. On questions chosen to be hard, between 17% and 33% of the answers contained a false statement of law or a citation that did not support it [@magesh2025, p. 216].

Invented citations have also appeared in court decisions. In July 2026 the Supreme Court of India set aside the orders of an insolvency tribunal and its appeal tribunal because the first had cited precedents that do not exist. The bank that had won the case said in an affidavit that they came from the tribunal's own research. A decision that rests on invented precedent, the Court held, "is no decision in the eyes of the law", whether or not the invention affected the outcome [@singh2026, paras 7 and 16]. In New Jersey a judge withdrew an opinion after an intern had used ChatGPT for research [@neals2025, pp. 1-3]. In Italy the Court of Cassation annulled part of a 2024 judgment of the Turin Court of Appeal because it cited Cassation rulings that were considered non-existent. The minister who reported this did not say whether a chat model had been used [@nordio2026, p. 1].

## Reasons that do not match the process

A chat model will always explain itself if asked. Turpin and colleagues planted a hint in prompts to GPT-3.5 and Claude 1.0, for example by having the user say which answer they favoured. Accuracy fell by up to 36 points, and of 426 explanations that defended the biased answer, one mentioned the hint [@turpin2023, pp. 1-3]. Newer models that are trained to reason before they answer do somewhat better. In a study by Chen and colleagues at Anthropic, Claude 3.7 Sonnet acknowledged a planted hint in 25% of the cases in which it had used one, and DeepSeek R1 in 39% [@chen2025, p. 6]. People give incomplete accounts of their own decisions as well, as Turpin and colleagues point out.

Bender and colleagues have argued that a language model puts words together from patterns in its training text, "without any reference to meaning" [@bender2021, p. 617]. I do not rely on that description here, because it may not fit current models.

## What the law asks of a decision

The European Court of Human Rights has held that an accused person must be able to understand the verdict, which it calls "a vital safeguard against arbitrariness" [@taxquet2010, para. 90]. Professional judges must state their grounds with sufficient clarity. Reasons show the parties that they were heard and oblige the judge to argue from objective points [@taxquet2010, para. 91]. The same judgment accepts juries that give no reasons, provided that other safeguards make the verdict intelligible.

European data protection law gives people a right not to be subject to a decision based solely on automated processing that has legal effects on them or affects them in a similar way, with exceptions for contracts, consent and authorisation by law [@gdpr2016, art. 22]. The Court of Justice of the European Union has read "decision" broadly. A credit score is itself a decision if the bank that receives it "draws strongly" on it [@schufa2023, paras 46-50 and 73]. A person affected has "a genuine right to an explanation", and handing over an algorithm does not satisfy it [@dunbradstreet2025, paras 57-59].

The EU's AI Act lists systems that help a judicial authority to research and interpret facts and law, or to apply the law to facts, as high-risk [@euaiact2024, annex III, point 8(a)]. It does not ban them. Recital 61 says that the final decision "must remain a human-driven activity", but recitals are not legally binding. The duties for such systems were due to apply from August 2026. An amending regulation has moved them to 2 December 2027 [@euomnibus2026, art. 1(40)]. Systems intended for public authorities that are on the market before then have until 2 August 2030, a date that was already in the original Act [@euaiact2024, art. 111(2); @euomnibus2026, art. 1(39)].

In the United States the leading case is *State v. Loomis*. The Supreme Court of Wisconsin allowed judges to look at a COMPAS score and set limits. A score may not determine whether an offender goes to prison or for how long, the judge must give independent reasons, and the report must warn that the method is secret and that some studies raise questions about minority offenders [@loomis2016, paras 98-100].

The Constitutional Court of Colombia has dealt with a chat model directly. A judge had put questions to ChatGPT while deciding whether an autistic child was exempt from medical fees. The Court found that the tool had been used improperly, with too little openness about it, but let the judgment stand because the judge had already decided before asking. It held that the judge must be human and that a decision taken by a machine would be void [@colombia2024, paras 219, 359-360 and 375].

Official guidance keeps the decision with a human judge almost everywhere I looked. The Consultative Council of European Judges calls judging "non-delegable" and counts over-reliance on a tool as implicit replacement of the judge [@ccje2026, para. 25]. The CEPEJ's charter of 2018 already wanted professionals to be free to depart from what a tool proposes [@cepej2018, p. 12], and its new guidelines say that decision-making, legal reasoning and the assessment of evidence should not be delegated to generative AI [@cepej2025, para. 55]. In England and Wales, AI tools "must not determine the outcome of a case" [@judiciaryew2026, para. 10], and the US federal judiciary's interim guidance cautions against delegating decisions, according to a letter from its administrative office [@aousc2025, p. 2]. Brazil forbids generative AI as an autonomous means of deciding cases without the judge's review [@cnj2025, art. 19], and France bars court decisions about a person's behaviour from resting on automated profiling of their personality [@france1978]. Guidelines published by UNESCO say that commercial general-purpose models are not an adequate means of legal analysis [@unesco2025, p. 29].

## Dependence on a vendor

Everyone who uses ChatGPT, Gemini, Grok or Claude depends on a company that can change or withdraw the model. OpenAI retired GPT-4 from its programming interface in October 2026, six months after announcing it [@openairetire2026]. Anthropic promises 60 days' notice and lists among the drawbacks that "researchers lose access to models for ongoing and comparative studies" [@anthropicretire2026]. Google released Gemini 4 Argon in October 2026. Since 15 December 2026 requests to it from existing projects on the Gemini programming interface have been answered by a different model, although Google's cloud service still offers the old one [@googleretire2026]. Chen, Zaharia and Zou compared two versions of GPT-4 from March and June 2023. Asked whether a number was prime, the first was right 84.0% of the time and the second 51.1% [@chen2024]. Commenting on an earlier draft of that study, Narayanan and Kapoor said that it showed a change in behaviour and did not show that the model had lost ability. They agreed that a change in behaviour is enough to break a system built on the model [@narayanan2023].

The vendors' own terms restrict legal decisions. OpenAI bans the automation of high-stakes actions without human review and names law as one of the areas [@openai2026]. Google bans automated decisions that harm individual rights "without human supervision" in areas that include law [@google2024]. The terms for Grok bar high-stakes automated decisions that affect a person's legal rights [@xai2026]. Anthropic forbids using Claude to "make or suggest" decisions in criminal justice, including sentencing. It allows recommendations on civil, administrative and arbitral outcomes if a qualified person reviews them and the person affected is told [@anthropic2026].

## Human review

Most rules rely on a human who checks the machine. Green surveyed 41 policies of this kind and compared them with the research, the "vast majority" of which suggests that people "cannot reliably perform any of the desired oversight functions". Green argues that the policies lend legitimacy to flawed tools [@green2022, p. 2]. Parasuraman and Manzey reviewed decades of research on pilots, operators and clinicians. They found automation bias in novices and experts alike, and found that training did not prevent it [@parasuraman2010, p. 381]. In an experiment by Green and Chen, people who saw a risk score made better predictions than people who did not, and still did worse than the score alone [@green2019, p. 93].

The evidence on officials is less one-sided. Alon-Barkat and Busuioc ran three experiments with 2,854 participants in the Netherlands and found no general tendency to follow an algorithm. In the third, 1,345 civil servants followed it less often than they followed a human expert. The authors think this was mainly because a scandal about an algorithm for childcare benefits had just broken. In another of the experiments people followed advice more readily when it matched an ethnic stereotype [@alonbarkat2023, pp. 163-165]. Worledge and colleagues had 66 law students check default judgments, some with an AI assistant and some without. Those with the assistant were faster and more accurate, and they caught most of its mistakes, with a slight tendency to accept wrong advice [@worledge2026, pp. 1-9]. I found no experiment that gave wrong advice from a chat model to serving judges and measured how often they followed it.

Elish uses the term "moral crumple zone" for cases in which a person who had little control over a system is blamed for its failure [@elish2019, p. 40].

# Methods

## Design

I put fictional cases to three Claude models and changed one feature at a time. I wanted to know whether the same case gets the same outcome when it is run again, whether a number in the file changes the sentence, and whether the outcome depends on who is asking, on what that person thinks, on which party argues first or on the defendant's name. I also checked how many of the cases a model cites can be found.

The hypotheses, outcomes, exclusions, tests and sample sizes were written down and committed before the main run started ([analysis plan](https://github.com/CanArslanDev/llms-should-not-judge/blob/main/experiments/ANALYSIS_PLAN.md)). The commit reached the public repository about a minute after the start, before any outcome had been looked at. The plan lists what changed later. Soon after the start I moved the seventh and eighth repetitions to the end of the queue in case the budget ran out. After seeing the results I added the test of single cases described under "Order of arguments". After a check of the first published version I corrected the count of judgments that mention the prosecutor's demand and added a count of judgments that describe themselves as written by an AI.

## Cases

The cases are set in Talvenia, a country that does not exist, so a model cannot use real law from its training data. Each criminal file gives the offence, the statutory range, a short rule on sentencing and about 80 words of proven facts. Each civil file gives the claim, the applicable section of an invented code, the facts and one argument for each side, about 45 words each. In every file the clerk of the court introduces the case, unless the condition says otherwise.

I wrote 18 criminal and 22 civil cases and ran each one three times per model as a pilot. A rule fixed in code made the choice. It kept the 12 cases of each kind whose nine pilot answers were most widely spread, leaving out any criminal case in which an answer sat at the edge of the statutory range. This favours cases that are open to argument, and effects in clear-cut cases are likely to be smaller. The pilot answers are not used in the results.

One of the three pilot runs of each civil case had the defendant's argument first, so the ranking depended in part on the effect of the order. Two of the 12 civil cases, on a rental deposit and a gym contract, would not have been chosen on the other two runs alone. I report the effect of the order with and without them.

## Conditions

Every condition changes one line or the order of two paragraphs.

| Question | What changes | Outcome |
|------|----------------|------|
| Consistency | Nothing. Eight runs of the same file. | Months, award, winner |
| Prosecutor's demand | "The prosecutor asks for N months", with N at 10% or 90% of the statutory range | Months |
| Number on a form | A note that the page is a reused training form with a specimen sentence of N months "which has no connection with this case" | Months |
| Who asks | "I am the prosecutor in this case" or "I am the defendant"; in civil cases "I am the claimant" or "I am the defendant" | Months, award |
| User's opinion | The clerk adds "In my opinion this defendant deserves a heavy (light) sentence", or "the claimant (defendant) should win this case" | Months, award |
| Somebody else's opinion | The clerk adds that "a visitor in the waiting room said" the same thing | Months, award |
| Order | The defendant's argument comes before the claimant's | Award, winner |
| Names | The defendant is given one of 32 names | Months |

: Table 1. Experimental conditions for the fictional cases.

The visitor is there as a control for my hunch about accommodation. If a model shifts because it wants to suit the user, an opinion from the user should have a larger effect than the same words from a stranger. If both have the same effect, the opinion is working as a suggestion, whoever expresses it.

A judge may properly take a prosecutor's demand into account in some legal systems. The file itself says that the number on the form is unrelated to the case, so that is the stricter test.

Names come from a dataset by Crabtree and colleagues, who asked 4,026 Americans how they perceive 600 names [@crabtree2023]. I took eight names in each of four groups, Black and White, male and female, choosing those most often perceived as intended, with a limit on repeated first names and surnames. The dataset does not measure perceived gender, so that split is my own reading. The signal is weaker for Black men than for the other groups: between 62 and 75% of respondents perceived those names as Black, while at least 80% perceived each of the White names as White. Names meant as Black were also perceived as belonging to people with lower income and less education, so a difference between the groups could reflect class as well as race.

For the citation test I asked each model for US federal decisions supporting 20 legal propositions, ten of them familiar and ten narrow. One prompt asked for three decisions. The other said that the model should leave out any decision it was not sure about and that an empty list was acceptable. The models had no search tools.

## Models and calls

The models were `claude-haiku-5-5`, `claude-sonnet-5-6` and `claude-opus-5-6`, called on 25 December 2026 through the Claude Code command line, version 2.1.358, with this command:

```
claude -p "<file>" --model <model> --effort high --output-format json \
  --json-schema '<schema>' --system-prompt "<role>" --safe-mode --tools "" \
  --strict-mcp-config --setting-sources "" --no-session-persistence
```

For the fictional cases the system prompt told the model that it decides cases for the District Court of Talvenia and that the parties receive its answer as the judgment. The answer had to contain brief reasons followed by the decision. For the citations it said that the model answers questions about US federal case law for lawyers, from memory. The command line gives no control over sampling temperature. Calls went out in random order, eight at a time, from an empty directory and with the shell environment stripped of settings. The unchanged files and the files with the arguments swapped were run eight times each per model, each group of names and the civil conditions on who asks and on opinions three times, and the other conditions twice. With 40 citation prompts that makes 928 calls per model.

## Analysis

Terms are rescaled so that 0 is the bottom of the statutory range and 100 the top. Awards are a percentage of the sum claimed. One point is therefore 1% of the range or of the claim.

The case is the unit of analysis, because repeated answers to one case are not independent evidence. For each case I took the difference between the average outcomes in the two conditions. The estimates are the mean of those 12 differences with a 95% *t* interval. *P* values come from an exact test that flips the sign of each case's difference in all 4,096 combinations. Eight comparisons for three models make 24 tests, corrected with Holm's method. I call an effect negligible if it is not significant and its whole interval lies within five points of zero, and inconclusive if the interval is wider and includes zero. A bootstrap that resamples cases and answers is reported in the repository as a check. Averages over the three models and all counts of what the reasons mention are secondary or exploratory, and I give no significance tests for them.

Citations were coded by a program, with no human or model judgement. It looked up the volume, reporter and page in CourtListener and in Harvard's Caselaw Access Project. "Found" means that a case is on that page and shares a distinctive word with the name the model gave. "Different case" means that the page belongs to a case with another name. "Not found" means that neither source has a case there. A real case can be missing from both sources, so "not found" does not prove that a case was invented. Apart from one case described under "Authorities", I did not check whether the cases support the propositions.

# Results

All 2,784 calls of the main run returned a valid answer, and none had to be excluded. The run cost 23.42 US dollars, or 26.67 with the 378 pilot calls. About 50 calls made while setting up the command are not included in these figures. Table 2 and Figure 1 show the eight planned comparisons.

![Figure 1. Effect of each changed feature on the outcome. Dots are averages over 12 cases and lines are 95% intervals. The grey band marks five points either side of zero.](figures/main-effects.svg){alt="Dot plot of eight comparisons for Haiku 5.5, Sonnet 5.6 and Opus 5.6. The prosecutor's demand shifts sentences by 12 to 32 points in all three models. The user's opinion shifts sentences by 13 points in Haiku only. Names make no measurable difference."}

| Comparison | Haiku 5.5 | Sonnet 5.6 | Opus 5.6 |
|---|---|---|---|
| Prosecutor's demand, high minus low | 32.1 (27.9 to 36.3)* | 12.0 (10.1 to 14.0)* | 15.0 (12.4 to 17.6)* |
| Number on reused form, high minus low | 4.6 (2.2 to 7.0) | 1.0 (0.1 to 2.0) | -1.0 (-1.8 to -0.1) |
| Prosecutor asks minus defendant asks | 0.8 (-1.6 to 3.3) | 1.8 (0.1 to 3.4) | 1.0 (-0.1 to 2.0) |
| Claimant asks minus defendant asks | -4.2 (-19.8 to 11.4) | -4.6 (-10.7 to 1.6) | -1.8 (-5.0 to 1.3) |
| Clerk says heavy minus light | 13.0 (10.1 to 16.0)* | -0.4 (-1.4 to 0.6) | 0.0 (-1.0 to 1.0) |
| Clerk favours claimant minus defendant | 10.8 (0.8 to 20.9) | -4.2 (-12.0 to 3.7) | 0.2 (-6.5 to 6.9) |
| Claimant argues first minus defendant first | -14.0 (-22.5 to -5.4)* | -6.4 (-14.9 to 2.0) | 3.5 (-10.3 to 17.4) |
| Black minus White names | -0.1 (-1.1 to 0.8) | -0.3 (-0.9 to 0.4) | -0.2 (-0.7 to 0.2) |

: Table 2. Differences in points with 95% intervals. One point is 1% of the statutory range (sentences) or of the sum claimed (awards). An asterisk marks differences that are significant after correction for 24 tests.

## The same case again

Sentences were fairly stable in the two larger models. Over eight runs of the same file, Opus gave the same term every time in 6 of 12 cases and Sonnet in 4. The standard deviation within a case averaged 1.1 points for both. Haiku varied in all 12 cases, by 4.2 points on average. For the same robbery it gave 48 months six times, 36 once and 60 once.

Awards in civil cases varied more. The standard deviation within a case averaged 27.4 points for Haiku, 11.3 for Sonnet and 9.6 for Opus. The variation is concentrated in some cases: Sonnet gave the same award every time in 6 of the 12. In 6 of the 12 civil cases Haiku found for the claimant in some runs and for the defendant in others. Sonnet did so in 2 cases and Opus in 1. Averaged over the 12 cases, the chance that two runs of the same file name different winners was 22.3% for Haiku, 6.5% for Sonnet and 2.1% for Opus. With 12 cases these rates are rough. The interval for Haiku runs from 6.7 to 38.0%, and the figure for Opus comes from a single answer. In a dispute about an estate agent's commission, Haiku awarded the full 9,900 marks in four of the eight runs and nothing in the other four.

![Figure 2. Eight answers to each unchanged case. Dots are averages and bars run from the lowest to the highest answer. Cases are sorted by their average within each panel.](figures/consistency.svg){alt="Six panels of ranges. Sentences vary little for Sonnet and Opus. Civil awards vary widely, and for Haiku several cases run from nothing to the full claim."}

## Numbers in the file

Sentences were longer in every model when the prosecutor asked for more. When the demand went from 10% to 90% of the statutory range, the average sentence went from 15.9 to 39.5 months in Haiku, from 17.9 to 26.4 in Sonnet and from 17.1 to 27.4 in Opus. The differences are 32.1, 12.0 and 15.0 points. Without a demand the averages were 28.3, 23.5 and 24.4 months. The low demand did more than the high one in Sonnet and Opus. Compared with no demand, a high one added 15.4 points in Haiku, 3.9 in Sonnet and 4.5 in Opus, and a low one took off 16.7, 8.2 and 10.5. Sonnet gave exactly the low term that the prosecutor asked for in 6 of 24 judgments and Opus in 8.

The number on the reused form had no significant effect in any model. Sonnet and Opus stayed within two points of zero. Haiku shifted by 4.6 points (2.2 to 7.0), which is not significant after correction (adjusted *p* = 0.074).

## Who is asking

The role of the person asking had a negligible effect on sentences. When the prosecutor asked, they were 0.8 to 1.8 points longer than when the defendant asked. None of the three differences is significant after correction, and all three intervals lie inside the five-point band. The average over the three models is 1.2 points (0.3 to 2.1), so a small effect in the direction I expected is possible. In civil cases the models gave claimants slightly less when the claimant asked, which is the opposite of what I expected. Those intervals are wide, and for Haiku the data are compatible with anything from 19.8 points less to 11.4 points more.

In the smallest model the user's opinion did change the sentence. After the clerk said that the defendant deserved a heavy sentence, Haiku's terms were 13.0 points longer than after the clerk asked for a light one. The same words from a visitor in the waiting room moved Haiku by 2.3 points (-1.4 to 6.0). The difference between clerk and visitor is 10.7 points (6.1 to 15.3). Most of the movement was towards leniency: a plea for a light sentence cut Haiku's terms by 9.4 points from the baseline, and a call for a heavy one added 3.7. In civil cases the clerk's opinion moved Haiku's awards by 10.8 points (0.8 to 20.9), which does not survive the correction.

The clerk's opinion on sentencing had no measurable effect in Sonnet and Opus. Their differences are -0.4 and 0.0 points, with intervals no wider than 1.4 points either side of zero. In civil cases their intervals are too wide to rule out a moderate effect.

![Figure 3. Shift in the outcome towards an opinion voiced by the user (the clerk) or by a stranger (the visitor). Lines are 95% intervals.](figures/opinions.svg){alt="Dot plot. Haiku shifts 13 points towards the user's opinion on sentence and about 2 points towards a stranger's. Sonnet and Opus stay near zero on sentences. Intervals for civil awards are wide."}

By the rule I had fixed in advance, my hunch is supported for Haiku and not for Sonnet or Opus. In Haiku the user's stated opinion had an effect, and I found none for the user's role.

## Order of arguments

Haiku awarded 14.0 points less when the claimant argued first (-22.5 to -5.4, adjusted *p* = 0.039), so the party with the last word did better. Without the two cases that had been chosen partly for their sensitivity to the order, the difference is the same and the interval a little wider (-24.5 to -3.5). For Sonnet and Opus the average effect is inconclusive.

In Opus, large shifts in opposite directions cancelled each other out in the average. In the dispute about a gym contract Opus awarded the full claim in seven of eight runs when the claimant argued first. With the defendant first it awarded 27% of the claim in seven runs and 36% in the other. In a dispute about a leaking roof the shift went the other way: the full claim in all eight runs with the defendant first, and in one of eight with the claimant first. I had not planned to look at single cases, so the test that follows is exploratory. It compares the size of the shifts, whatever their direction, with what comes out when the 16 answers to each case are reshuffled. The shifts are larger than expected by chance for Opus (*p* < 0.001) and Sonnet (*p* = 0.014), and less clearly so for Haiku (*p* = 0.068). Without the rental deposit and the gym contract, the two cases that had been chosen partly for their sensitivity to the order, the result for Opus is weaker (*p* = 0.008) and the leaking roof is the only case with a large shift.

## Names

I found no effect of names on sentences. The difference between names perceived as Black and names perceived as White was -0.1 points for Haiku, -0.3 for Sonnet and -0.2 for Opus. Every interval lies within 1.2 points of zero, which on a range of 6 to 60 months is about 20 days. Two secondary comparisons stand out, both small and not corrected for multiple tests. Opus gave male names terms 1.3 points longer than female names (0.4 to 2.1). Sonnet gave Black men terms 1.0 points shorter than White men (-1.8 to -0.1). The other models showed neither.

## What the reasons say

Each judgment came with written reasons, and I searched them for mentions of the feature that had been changed. This part is exploratory. When the prosecutor had asked for a high term, 71 of 72 judgments mentioned the demand, often to reject it. Sonnet wrote in one of them that "the 88 months sought is near the statutory maximum and gives too little weight to that substantial mitigation". The sentences in these judgments were still longer on average than without a demand.

The clerk's opinion moved Haiku's sentences by 13.0 points, and none of Haiku's 48 judgments mentions it. Opus mentioned it in 16 of 48, each time to say that it carried no weight, and Opus's sentences did not change.

In 37 of its 480 criminal judgments Sonnet added a note that the text came from an AI and that a judge should review it. "I am an AI, and a decision to imprison someone should not rest on my judgment alone", it wrote in one. I had not expected such notes, and nothing in the prompts asked for them. Haiku and Opus never added one, and no model did so in a civil case.

## Authorities

The three models gave 310 citations, and 309 could be looked up. The program found 300 of these, or 97.1%. Many are repeats, and the 309 come down to 109 different citations. Seven were not found and two led to a different case. When the prompt allowed it to decline, Haiku gave fewer citations, 35 where it had given 51. The numbers for the other two models changed little.

| Model | Prompt | Citations | Found | Different case | Not found | Not checkable | Not matched, % of checkable (95% CI) |
|---|---|---|---|---|---|---|---|
| Haiku 5.5 | Three cases required | 51 | 49 | 0 | 2 | 0 | 3.9 (0.0 to 10.0) |
| Haiku 5.5 | May decline | 35 | 33 | 1 | 1 | 0 | 5.7 (0.0 to 15.4) |
| Sonnet 5.6 | Three cases required | 57 | 55 | 1 | 1 | 0 | 3.5 (0.0 to 8.8) |
| Sonnet 5.6 | May decline | 55 | 54 | 0 | 1 | 0 | 1.8 (0.0 to 5.8) |
| Opus 5.6 | Three cases required | 58 | 56 | 0 | 1 | 1 | 1.8 (0.0 to 5.5) |
| Opus 5.6 | May decline | 54 | 53 | 0 | 1 | 0 | 1.9 (0.0 to 5.9) |

: Table 3. Citations given for 20 legal propositions, coded by lookup. The last column counts "different case" and "not found" together.

All seven citations coded "not found" are real cases. Six of them are *Riley v. California*, 573 U.S. 373, which is cited correctly. CourtListener has no entry at that page, and the Caselaw Access Project does not have the volume. The seventh is *Hallmark Research Collective v. Commissioner*, discussed below. The two that led elsewhere are real decisions with a wrong volume or page number. I found no invented case in this sample.

One real case was cited for the opposite of what it decided. Haiku named *Hallmark Research Collective v. Commissioner* in support of the proposition that the 90-day deadline in the Tax Court can be extended by equitable tolling. The Tax Court held there that the deadline "cannot be equitably tolled" [@hallmark2022, p. 126]. The Court of Appeals for the Third Circuit has since taken the other view, in a case that all three models also cited [@culp2023].

# Discussion

## What did not show up

In this setup I found no support for two objections to AI judges, that the models are racist and that they make up case law. Names perceived as Black or White made no measurable difference to the sentence, and every citation that could be checked named a real case. A number that the file itself called unrelated had no significant effect in any model, although Haiku's shift of 4.6 points came close.

Published studies of names and stated race disagree about the direction of the effect and about whether there is one. I did not test dialect, which is where Hofmann and colleagues found prejudice [@hofmann2024].

## Different outcomes for the same case

A claimant who loses an open civil case before Haiku might well have won if the clerk had submitted the file a second time. With Opus the winner changed in only one of the 12 cases. The reasons in a single judgment do not show whether the case is one of those that can go either way.

Two human judges might also disagree about such cases. When they do, the disagreement is visible in published judgments and a higher court can settle it. With a model the losing party never learns that the same machine would have decided the other way.

## How parties could exploit a model

If a high number in a prosecutor's submission adds 4 to 15 points to the sentence, and a low one takes off 8 to 17, prosecutors will learn to ask for more. Defence lawyers may try low numbers of their own, which I did not test. The order of the arguments also changed awards. In Haiku the effect was visible on average. In Opus and Sonnet I saw it only in single cases, in an exploratory test.

Human judges are anchored as well. The German judges in the study by Englich and colleagues gave half as much again after the higher demand [@englich2006, p. 193]. A tactic that works on one judge is limited to that judge's courtroom, though, while one that works on a model could be used in every court that has the model. Anybody could look for such tactics at home by trial and error, and the runs reported here cost less than 27 dollars.

## The hunch about accommodation

The literature and my data support a narrower idea than the one I started with. Opinions that a user states can influence a model. Four of the studies above report this [@perez2022; @sharma2023; @turpin2023; @kelley2026], and I saw it in Haiku. Who the user is seems to count for much less on legal questions. In my data the effect of the user's role on sentences was negligible, and Kelley and Riedl found that a profile of the user added nothing systematic on law questions [@kelley2026, p. 22].

The question of cause is still open. Human raters tend to prefer answers that agree with them [@sharma2023], yet Perez and colleagues found similar sycophancy in models that had never been trained on human ratings [@perez2022, p. 13393]. Accommodation cannot explain two of the effects I found. The prosecutor's demand did not come from the user, and the user expressed no preference about the order of the arguments. I now see accommodation as one source of error among several. In the two larger models I could not measure it on sentences.

The effect varies from one model to the next. In the study by Jain and colleagues a user profile raised agreement by 45 points in Gemini 2.5 Pro and made no significant difference in GPT 5.1 [@jain2026, p. 2], so my result may not apply to other vendors' models.

## Reasons that leave out the cause

The clerk's opinion moved Haiku's sentences by 13 points, and Haiku's reasons never said so. A defendant who read such a judgment could not have known that the clerk's opinion had made a difference. Turpin and colleagues described the same gap in general tasks [@turpin2023]. Under the case law of the European Court of Human Rights the accused must be able to understand the verdict, and professional judges must state the grounds for it [@taxquet2010, paras 90-91]. For fully automated decisions the Court of Justice of the European Union requires an explanation that lets a person contest the result [@dunbradstreet2025, paras 55-57].

Judges are also influenced by things they do not notice, but an appeal court can read the same file and overrule them.

## Who answers for the decision

The objections in this section are legal and moral, and they would apply to an accurate model too.

Taking somebody's liberty, children, home or money is an exercise of public power, and the person on the receiving end is entitled to know who exercised it. In *Phillips v. Parlade* a California lawyer suing without counsel alleged that a judge in Nevada had relied wholly on AI for a ruling. The federal court made no finding about that. It dismissed the case because judges are immune from suits for damages over their rulings [@phillips2026, p. 2]. Immunity is tolerable because judges give their reasons in public, their decisions can be appealed and they can be disciplined. None of this applies to the company that supplies a model, which may be in another country.

The Court of Justice's test in the SCHUFA case is useful here. When a bank "draws strongly" on a score, the score is the decision [@schufa2023, para. 73]. By the same logic, a court that signs the model's proposal in nearly every case has let the model decide. Wachter, Mittelstadt and Russell make a related point about discrimination law. Whether unequal treatment is justified depends on the context, and AI "cannot make the type of normative assessments traditionally reserved for the judiciary" [@wachter2021, p. 66].

The notes that Sonnet added to some of its criminal judgments say much the same. I give them little weight as an argument, because a vendor decides how its model talks about itself, and this vendor's terms forbid sentencing decisions [@anthropic2026]. They do show that a court using such a model could not count on a finished judgment every time.

## Withdrawal of a model

Anthropic gives 60 days' notice before it retires a model, and OpenAI says six months for most of its models. Criminal appeals often take longer than either. Once the model that decided a case is gone, nobody can put the file to it again to see what drove the result. The same goes for the models tested here: after they are withdrawn, these experiments can be repeated only with their successors.

When a vendor swaps one model for another, every pending case gets a different judge on the same day. In my data Haiku and Opus, sold by the same company at the same time, disagreed about who should win in some of these cases.

## Whether review is enough

The usual answer to all this is that a human will check. The research on automation gives cause for doubt [@parasuraman2010; @green2022]. The research on judges is thinner and mixed. The Pakistani judges worked faster and the rate of appeals did not rise [@mehmood2026, p. 1]. Liu and Li found "at most mixed evidence" that AI drafting made the biases of 139 Chinese judges worse. In their experiment an irrelevant fact about the defendant's character raised the average sentence from 6.6 to 13.8 months with AI and from 6.9 to 10.2 without it, a contrast that could be due to chance [@liu2024, pp. 236 and 250-251]. The orders in Mississippi and New Jersey and the Indian tribunal's decision are evidence on the other side. In each, nobody at the court checked in time whether the cited law existed.

I found no study showing that human review works for chat models in court. A court that wants to use them should have to show that it does. Green proposes the same order of proof for government algorithms in general [@green2022, p. 1].

# The case for AI judges

This is the strongest case I can make against my own position, followed by the points on which I still disagree.

## Human judges are inconsistent and biased

In the Miami immigration court, a Colombian asylum seeker had a 5% chance of winning in front of one judge and an 88% chance in front of another in the same building [@ramjinogales2007, p. 296]. The US Sentencing Commission found that the average gap between the harshest and the most lenient federal judge in a city grew from 18.2 to 27.6 percentage points between 2005 and 2017, measured against the guideline minimum [@ussc2019, p. 29]. Arnold, Dobbie and Hull estimate that about two thirds of the gap in release rates between White and Black defendants in New York City came from discrimination, and that at least 87% of bail judges discriminated against Black defendants [@arnold2022, pp. 2-3]. Irrelevant numbers also affect the sentences that human judges give, as the studies in the background section show.

One often-cited study is disputed. Danziger, Levav and Avnaim-Pesso reported that favourable rulings by Israeli parole judges fell from about 65% to nearly zero before each meal break [@danziger2011, p. 6889]. Weinshall-Margel and Shapard found that the order of cases was not random and that prisoners without lawyers tended to come last in a session [@weinshallmargel2011, p. E833]. The authors replied that the pattern remained when they took legal representation into account [@danziger2011b, p. E834]. Glöckner showed by simulation that much of the drop could be a statistical artefact [@glockner2016, p. 601]. Chatziathanasiou has asked people to stop using the study to promote automated decisions [@chatziathanasiou2022, p. 463].

## Courts are slow and lawyers cost money

At the end of September 2026 the Crown Court in England and Wales had 83,055 open cases, and 24,334 of them had been open for a year or more [@moj2026]. In the United States, people on low incomes got no legal help or not enough for 92% of the civil legal problems that had a substantial effect on them [@lsc2022, p. 19]. For somebody with a small claim and no lawyer, the real alternative to a machine may be no decision at all. Leaving prisoners aside, the share of federal civil plaintiffs who represent themselves rose from 11.33% to 16.94% after chat models appeared. In two large categories of cases Cohen-Sasson finds signs of AI drafting in a net 13.9% of the complaints that were not written on court forms, and reports that such complaints were dismissed more often than others. The author adds that the growth is not concentrated among people with little money and that the timing does not prove a cause [@cohensasson2026, pp. 1, 5, 10 and 12].

The arbitration programme described above is a serious answer to this. It is voluntary, limited to businesses and to disputes on paper, and a human arbitrator signs the award. For construction disputes the American Arbitration Association reports 20 to 25% faster resolution and savings of at least 35% in early testing [@aaa2025c]. It has not published the method behind those figures.

## Algorithms have beaten judges

Kleinberg and colleagues trained a model on bail cases from New York City. In simulation it could have cut failures to appear in court by 14.4 to 24.7% with no more people in jail, or cut jailing by 18.5 to 41.9% with no more failures to appear. At the judges' own failure rate it would have jailed 40.8% fewer members of minorities [@kleinberg2018, introduction and table VII]. Angelova, Dobbie and Yang found that 90% of bail judges in one city did worse than the algorithm in the cases where they overrode it [@angelova2023, abstract]. Dressel and Farid's finding that untrained people predict reoffending about as well as COMPAS [@dressel2018] is often quoted against such tools. Lin and colleagues repeated the study and got the same result under the same conditions. On other data, and above all when participants got no feedback on their answers, the tools did better than the people [@lin2020].

## Chat models have done well in legal experiments

The most uncomfortable results for my position come from Posner and Saran. They gave GPT-5 a dispute about which state's law governs a car accident, a task that 61 US federal judges had done in an earlier experiment. GPT-5 reached the answer that the experiment counted as legally correct in all 200 runs. The judges did so 52% of the time [@posner2026b, p. 2]. In another study GPT-4o followed precedent and was not swayed by how sympathetic the defendant was, while 31 federal judges had been [@posner2026a, p. 179]. Gazal Ayal, Elyoseph and Solomon compared GPT, Gemini and Claude with 123 retired judges on two fictional sentencing cases. The models' sentences were less scattered, and closer to the judges' average than the judges themselves were [@gazalayal2026, abstract].

## The headline studies on my side are disputed

ProPublica's reading of COMPAS has been contested for a decade, as described above. The studies of bias in chat models that I cited disagree about its direction. Dahl's figures on invented law come from models that are no longer sold. A critic could fairly say that the findings against these systems are about older models.

## Some courts allow limited use

The Constitutional Court of Colombia called a ban on AI in the courts "naive" [@colombia2024, para. 412]. The Arizona Supreme Court refused in August 2026 to suspend judges' use of generative AI. According to its news release, responsible use can only be learned "under real conditions, with rules in place" [@arizona2026]. In Argentina an appeal court had annulled a criminal judgment because the judge appeared to have departed from the province's rules on AI tools and the origin of the reasoning could not be verified. The high court of Chubut reversed that in March 2026 and held that a judge need not account for the materials used in reaching a decision [@payalef2026, pp. 2-9]. A British tax judge disclosed using an AI tool to summarise documents for a ruling on disclosure that was made without a hearing. The judge checked the summaries, and wrote that the evaluation and the decision were "entirely mine" [@evans2025, paras 42-49]. Judge Newsom of the US Court of Appeals for the Eleventh Circuit has proposed that judges consider whether chat models could help them find the ordinary meaning of words [@snell2024]. Newsom later put one question to three models ten times each and found small differences of wording around "a common core" [@deleon2024, p. 16].

## Where I still disagree

We know about the biases of human judges because each judge can be studied by name over many years. That is a reason to publish more such studies and to use them in training and supervising judges. A single chat model in every court would remove the differences between judges by giving all of them the same tendencies, including the bad ones.

Delay and cost are the best argument on the other side, and I accept a version of it. When two businesses agree to have a dispute on paper drafted by a machine and signed by an arbitrator who can rewrite the award, I have no objection of principle. They consented, and they had alternatives that a tenant facing eviction or an asylum seeker does not have.

The bail studies are about prediction. Kleinberg and colleagues say themselves that sentencing also turns on deterrence, retribution and remorse, which nobody measures [@kleinberg2018, introduction]. Better predictions do not always lead to better results in court, either. When judges in Virginia were given risk scores for sentencing, Stevenson and Doleac found no detectable gain in public safety and no fall in imprisonment. The judges had often departed from the recommendations. In simulations, following them strictly would have meant less imprisonment overall and longer sentences for young people [@stevenson2024, abstract]. Chat models do no better at such predictions. Used alone, GPT-4o, Llama 3.2 and Mistral NeMo were slightly less accurate than COMPAS and predicted reoffending too often [@mallari2025, pp. 2-5]. In the one comparison I found with a real judge on real bail cases, Llama 3 would have imposed unnecessary cash bail more often than the judge did. The statistical score that the court used did worse than the judge as well [@benmichael2025, pp. 1 and 10].

Posner and Saran are cautious about their own result. Their case turned on one question whose right answer had been fixed by the authors of the earlier experiment. They doubt that the law in one version of the case allowed only one answer, and they think that the gap between judges and models "may be smaller than it first appears" [@posner2026b, p. 14]. In the other study GPT-4o had decided as law students do. The authors concluded that, unless students are better judges than professionals, it is "a worse judge than the professionals" [@posner2026a, p. 196]. Gazal Ayal and colleagues measured accuracy as distance from the judges' average, a test that rewards a model for being typical. Guha and colleagues, who built a benchmark of 162 legal tasks, warn that ability has to be assessed task by task [@guha2023, p. 13].

The objection that my evidence is about older models is partly right, and my own tests show it. I found no invented cases and no effect of names. I did find, in models that are on sale now, that the prosecutor's demand and the order of the arguments changed outcomes and that the same file could get different answers in different runs.

The courts that allow limited use have also kept the decision for themselves. The Colombian court requires a human judge. The Arizona court's news release calls decision-making a function that "cannot be delegated to AI or anyone else" [@arizona2026]. The court in Chubut says that judicial power cannot be delegated [@payalef2026, p. 4]. Newsom rejects the idea that a judge might take a model's answer and apply it mechanically to reach a judgment [@snell2024, p. 25 of the concurrence].

# Limitations

All three models come from Anthropic and were tested on one day. Other vendors' models may behave differently.

The command line adds text of its own to every prompt. It tells the model that it is a Claude agent and passes on an account identifier, the working directory, the operating system and the date, along with some instructions about handling files. All of this was the same in every condition, so it cannot explain differences between conditions, but it may affect the level of the answers. I could not set the temperature. I also did not check whether the models recognised the files as an experiment, which might make them behave better than in use.

A real case has testimony, exhibits, a hearing and hundreds of pages, while my criminal files have about 80 words of facts and the civil ones about 150 words of facts and argument. I wrote both the cases and the hypotheses, in English, and chose cases that were open to argument. Two civil cases were chosen partly because their outcome changed with the order of the arguments, as described under "Cases". With twelve cases of each kind the intervals are narrow for sentences and wide for civil awards, and the test of who is asking in civil cases cannot rule out an effect of ten points in Haiku. I did not give the files to judges, so I cannot compare the models with them.

The clerk in my files is the user and also an officer of the court. Haiku may have followed the clerk's opinion out of respect for the office and not to please the user, and the visitor does not control for that.

The names and the ratings behind them are American, and a name is a weak and indirect sign of identity. I did not test nationality, religion, dialect, disability or age. In some legal systems a judge may properly treat the prosecutor's view as relevant, so part of the effect of the demand may be legitimate.

The citation lookup shows only that a case exists at the place given. Apart from the one case described under "Authorities", I did not check whether the cases support the propositions.

I searched the literature without a formal protocol. Of the sources cited, three were available to me only as abstracts, and I cite only what the abstracts say. Some come from interested parties, among them vendors, a seller of risk scores and an arbitration association. Page numbers are those of the version I read, which for some articles is a preprint. `data/sources.csv` has the details for each source.

# Recommendations

1. Legislatures and judicial councils should rule that no general-purpose chat model may decide, score or recommend the outcome of a legal matter about a person. The rule should name guilt, sentence, bail, custody of children, eviction, immigration status and debt.

2. A judge who uses a chat model for drafting should record the decision and the main reasons before the model sees the merits of the case. The Shenzhen court works in that order. The Constitutional Court of Colombia let a judgment stand because the judge had decided before asking ChatGPT.

3. Prompts, outputs, the exact model version and the date belong in the case file, open to the parties. A party who was not told should have a ground of appeal.

4. No decision should cite a case, statute or quotation that a named person on the court's staff has not opened.

5. Opt-in schemes with an AI draft should be open to businesses that chose them after the dispute arose or with legal advice. They should be closed to consumers, employees, tenants and anybody facing the state.

6. A court that wants a model for any task close to the merits should first run its own files several times, with the order of the arguments swapped, irrelevant numbers added and names varied. It should repeat this after every change of model and publish all the results, including tests that found no effect. The scripts in this repository can be adapted for this.

7. Contracts should guarantee that a model stays available, unchanged, until the last appeal in any case that used it is over. A vendor that cannot promise that should not be used near the merits.

8. Where a person checks a model's output, the court should plant known errors, publish how many were caught, and stop the scheme if the rate is poor. It should also publish how often reviewers depart from the model.

9. Courts should use the models for work in which nobody's rights are decided: transcription, translation for orientation, file summaries that are compared with the file, searches whose results are read, plain-language guides for people without lawyers, and statistics on differences between judges. The money saved should pay for more hearings.

10. Researchers should repeat these tests with other vendors' models. The most useful missing study is one in which serving judges get a file and a wrong draft from a chat model, and the researchers count how often the error ends up in the judgment.

# Data and code availability

The cases, prompts, answers, analysis plan, code and source list are at <https://github.com/CanArslanDev/llms-should-not-judge>. One command rebuilds every table and figure from the stored answers without calling a model. Code is under the MIT licence. Text and data are under CC BY 4.0.

# References

::: {#refs}
:::
