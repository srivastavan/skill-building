(These are my handwritten notes while watching course on DeepLearning.AI on AI Evals)

# Moduel 1: Foundations of Evals

## 1.1 WHy Evals Matter

- In traditional software development, when we build tools, we can test whether the software is performing according to our expectations (set of rules) by building a suite of test. Beacuse the code is deterministic, even if we run the code multiple times, we will get the same result.

- Now, this is different with AI agents. Everytime the AI agent interacts with a user, its feedback is generated probabilistically, so we cannot guarantee it will give the same feedback if we run it again and again.

For example, the video showed me an example of a fictious Clothing brand (Northwind). The catalog has information about product names, sizes, proces, inventory, and product details.

Suppose the client ask "What should I wear for my camping trip in Winter?". The agent works toward a goal. 

Goal: a winter camping outfit
Instructions: It will follow instructions given in th eprompt
Tools: It will use tools like search catalog, check stock and add to cart.

However, due to probabilistic nature of the agent, we have some challenges in testing whether it is working correctly:

- If we check it once based on its response, it might give second repsonse for the query incorrect. (same request can produce different decisions)
- If we check whether the answer is reasonable and miss the judgement, it might be the case that agent has made the wrong judgement and might make the same mistake again. (A reasonable answer can hide a bad decision)
- If we directly check the final outcome, it might add incorrect outfit, but successfully completed its goal of searching catalog, checking stock and adding to cart. (The result doesn't show what the agent did)
- We cannot anticipate what people might ask the agent, e.g., their need for winter camping might get burried in a longer description (people ask in ways you can't anticipate) and what new possible path they might go or ask as a follow-up (every reply opens new paths). 

![eval](images/eval-1.png)

SO three main raesons AI apps are harder to test:
- Behaviour changes run to run
- Mistakes can look like success
- Too many situations to cover.

SO how to solve? Evals (which are systematic evaluation) that gives us clear evidence and you can prove it's working, instead of saying "I think it's working". It copmares agent behavior against what the task requires, grounded in realistic situations and also uses repeated runs.

We should evaluate our agents before and after evey change. We can start by looking at a small set of examples, find where the agent is struggling, implement a small change in instruction, model or tool, and then check whether the change was good and whether they hold up across a wider range of situations by doing a systematic evaluations.

![eval](images/eval-2.png)

## 1.2 The Evals Process - Part 1

Suppose when you are building a agent, you look at a few failure cases and solved them. However, solving one failure at a time leaves you guessing, so you do not know -
- whether you solved the broader problem?
- or broke something in the process?

So, instead eval gives you an effective and systematic way of evaluating your tool. It consists of four major processes -

![eval](images/eval-3.png)

1. Observe - you analyze how agent should do and how it should actually behave. You look for situtations it might fail, and use error analysis to identify and group the failures you observed.
2. Benchmark - you used what you learn to build and refine a reusable set of test cases with clear criteria for judging whether the agent succeeds. 
3. Evaluate - Use evaluators to judge the results and measure how well the agent performs.
4. Improve - use those findings to make changes and then test again.

They form an ongoing cycle, each round informing the next. And once people start using the sytem, monitor how people are using the system, and bring back any problem you find back in the cycle.

### Analyzing agent behavior:

But to know when agent is doing something wrong, we need to know what it should have done. So we start by defining a set of requirements:
- What to accomplish?
- What to get right?
- What to avoid?

If we haven't decided what's acceptable, it is important to first list them. For instance, if the northwind customer leaves their size, should the agent should ask first, and suggest first. 

SOme time the first problem to address is the **gap in your own understanding of what the job requires**.

### Setting Requirements 

To set the requirements, focus on three key things:
- customer needs
- company policies (what the agent should follow)
- work with people who know the work

**Make your expecatations explicit**. YOu will notice some requirements are not so clear in the beginning, so clarify them and add to the list as you learn.

### Conduct error analysis

![eval](images/eval-4.png)

With those goals and requirements in mind, you can begin error analysis. You look closely at a few examples (**you don;t need a formal eval system or metrics to begin learnign what needs improvement**), you examine its actual behavior against your requirements, and group the errors you noticed into a set of patterns (so you can recognize broader problems instead of treating every mistake as a separate issue).

### Benchmark

The problems you identified in error analysis will give you a starting point to build test cases and define a set of criteria. 

- Each case describes the situation you want the agent to handle and what you expect it todo. 
- YOu collect these cases in an evaluation set, so that you can check how best agent performs in those situations.
- You include examples of **past failures** (because you wanted to check them), but you also need to include **everyday work** that agent must do well, along with **challenging situations** where it might struggle.

Reuse the same cases to check what improved and whether anything got worse. As you discover new problems or update your requirements, you continue to update your test sets, so it keeps continuing to test what matters.

### Rubric

Next, you need a clearly written guide (called rubric) to judge whether the agent met your requirements. 

In the rubric, we need to define:
- what to check in each result
- what counts as PASS or FAIL
- information needed to decide
- pass/fail examples, explaination of why to show how they apply the criteria

**Need to be specific what counts as meeting each requirement, so that we do not leave too much open to interpretation**

You also need to cover different requirements of the task separately. 

YOu can then try the rubric on real results to see whether it is clear enough to use. If you cannot decide, whether a result meets the requirement, **you may need more information on rubric or a clearer requirement**. 

(continue Part 2)



