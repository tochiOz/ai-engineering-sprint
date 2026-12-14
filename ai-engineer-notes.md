# AI Engineering
### AI Engineering is the work of turning an already created model into a product that is reliable, cheap and safe to use. A car is a good example. One team forges its own engine. Another team buys a strong engine and builds the car around it. The second team's skill is in the brakes, the steering and knowing how the car behaves at speed. That second team is the AI engineer.
## 3 layers of AI Engineering
### Application Layer: This is the top layer, that holds prompts, context, tools, guardrails, the interface, evaluation and feedback. Most AI Engineers live here
### Model Layer: This is the middle layer, its holds pretraining, finetuning the model to make them cheaper to run. most labs and platforms work here
### Infrastructure is the bottom layer. It hold chips, serving software and data platforms.

## Adaptation Ladder
### 1. Prompt
### 2. Context and Retrival
### 3. Tools and Agents
### 4. Finetuning
### 5. Pretraining

### Note: Fast iteration, in AI Engineering takes minutes, since a prompt edit is a deploy.
### Evaluation, is the hard part.


## Tokenization & Encoding
### Models only work with numbers, so every prompt is first chopped into tokens, and each token is turned into a number.

## Why shouldn't you estimate tokens with a fixed ratio?

### Here's an interview-style answer based on your experiment:

### "Because the ratio isn't fixed. It depends on the tokenizer, the language and the type of content. The common rule of about 4 characters per token comes mostly from OpenAI's tokenizers. When I measured with Claude's token-counting endpoint, plain English came out at about 2.8 characters per token, so the rule would have undercounted by about 40%.

### It also changes a lot with content. Code came out at about 2.4 characters per token, and an Igbo phrase at about 1.0, nearly one token per character, because the tokenizer learned very few merges for a language with little training data. On top of that, every API message adds a fixed wrapper overhead, which was about 8 tokens in my test.

###  Undercounting tokens means underestimating cost and overflowing the context window. So I use a fixed ratio only for rough back-of-envelope estimates, and I measure with the actual model's tokenizer for anything that affects budget or limits."