(these are my hand-written notes when learning about Claude Code on deeplearning.ai)

# Claude Code: A highly agentic coding assistant

## What is Claude Code?

Claude Code is an agentic Coding Assistant. Once installed, and started in your codebase, it directly lets you interact and make changes to your codebase using simple instructions (as you chat with an assistant). 

- I tried running a demo, where I asked Claude to create a visualization to say hello in different languages. 

![demo](images/demo_app.png)

We interact with Claude or the assistant through a command line interface (CLI). The assistant has access to different models (such as Opus, Sonnet, Haiku for Claude), memory and tools, and works in a iterative manner where first it gather the context, formulate a plan, and then take the action based on users' input.

![cc](images/what_is_claude.png)

It can help with every step of the project:
1. Discover: exploring the codebase and history, search documentation, onboard and setup
2. Design: plan project, develop tech specs, define architecture
3. Build: implement code, write and execute tests, create commits and PRs
4. Deploy: automate CI/CD, configure environments, manage deployments
5. Support and scale: debug errors, large-scale refactor, monitor usage and performance.

So, overall, it can help with every step of a software development process. Super impressive!

**Security**: Claude code doesn't rely upon indexing the codebase. Indexing codebase generally requires sending the entire codebase to outside servers (it means creating a searchable structured representation of the codebase). Instead it uses features like "agentic search", where it uses one or many agents and sets of tools to understand what it is looking in codebase. This allows your code to be not completely added to context.

Codebase stays local (i.e., Claude Code doesn't upload or index your whole codebase, but the files it reads and the commands it runs are sent to Anthropic's servers so the model can work with them.)

**Claude's memory**: memory across sessions (claude.md) - we define style guidelines and common commands.

## Setup and Codebase Understanding

To setup claude, it was easy, I just need to install claude in my VS code. Open terminal and type -

(this needs node.js to be installed.)

```bash{}
npm install -g @anthropic-ai/claude-code
```

It asks me to login to my Claude Code account on the browser, take my permission to add, and then connects to the account.

### To run a sample code:

I cloned the sample code in the course repo, and then asked claude to run the code. Claude installed all the dependency for me. However, to run the file, I needed an Anthropic API key. I asked Claude to replace it with OpenAI, so it changed all my code, and made it to take OpenAI API key. 

I was able to run following commands inside vs-code:

```bash{}
> give me an overview of the codebase
```

```bash{}
> how are these documents processed
```

```bash{}
> trace the process of handling user's query from frontend to backend
```

```bash{}
>  draw a diagram that illustrates this flow
```
This command opened a web page illustrative the flow of the codebase:

![diagram](images/claude_diagram_example.png)

### Claude commands:

**`/init`**: Created CLAUDE.md file in the project root.  

```bash{}
>  /init
```

![init](images/init_command.png)

