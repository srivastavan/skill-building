(these are my handwritten notes while watching lecture)

# Module 1: Observed Behavior

In this model, we will treat LLM as a block box, and try to look at the observed behavior from input to output.

## 1.1 The autoregressive loop

Let's look at LLM as a black-box. When we ask a query to an LLM, it gives us a response. However, the response was built one piece at time (token by token) using a process called **autoregressive generation.** 

![ar](images/m1-im1.png)

Autoregressive means LLM is generating one token at a time in a loop, and each new token is dependent on the previous generated ones, and that's how the loop continues to move.

First, your input query is converted into a series of tokens, and then some more tokens are added (such as system prompt, start and end, and special tokens such as "no think"). All of this is part of context window, and then the model computes the probability for the next token. Selects the token such as max prob (greedy sampling) or random sampling, and again add the generated token back to the input token and continues the loop till it reaches the stop signal (which could be max token, max context window, or end symbol).

![ar](images/m1-im2.png)

