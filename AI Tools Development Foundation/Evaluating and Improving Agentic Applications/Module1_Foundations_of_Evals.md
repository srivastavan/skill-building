(These are my handwritten notes while watching course on DeepLearning.AI on AI Evals)

# Foundations of Evals

## WHy Evals Matter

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
