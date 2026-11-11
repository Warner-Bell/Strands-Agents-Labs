# Human-Readable Python: Strands Agents Edition

**How to read Python code like you're having a conversation**

---

## The Basic Agent Call

Here's a simple Strands agent in "human speak":

```
Hey Python, go grab the Agent builder from the toolbox called strands
    from strands import Agent

Alright, build me a new agent - I'll call him "robot" - and tell him he's a helpful pirate  
    robot = Agent(system_prompt="You are a helpful pirate.")

Hey robot, what's 2 + 2? Save whatever he says in a box called "response"
    response = robot("What's 2 + 2?")

Python, open that box and show me what robot said
    print(response)
```

---

## Line-by-Line Breakdown

### Line 1: The Import
```python
from strands import Agent
```
**"Hey Python, go grab the Agent builder from the toolbox called strands."**

- `from strands` = the toolbox/library where the thing lives
- `import Agent` = the specific tool you're grabbing
- You're telling Python: "I need this thing, go get it for me"

---

### Line 2: Building the Agent
```python
robot = Agent(system_prompt="You are a helpful pirate.")
```
**"Build me a new agent. I'll call him 'robot'. Tell him he's a helpful pirate."**

- `robot` = the name YOU pick (could be anything: `bob`, `my_agent`, `pirate_buddy`)
- `Agent()` = "build me one of those"
- `system_prompt="..."` = the personality/instructions you tape to its forehead

---

### Line 3: Asking a Question
```python
response = robot("What's 2 + 2?")
```
**"Hey robot, what's 2 + 2? Whatever you say, I'm saving it in a box called 'response'."**

- `robot(...)` = talking to the agent you built
- `"What's 2 + 2?"` = your question/prompt
- `response =` = "catch the answer and store it here"

---

### Line 4: Showing the Answer
```python
print(response)
```
**"Python, open that box and show me what's inside."**

- `print()` = display something on screen
- `response` = the box where you saved the agent's answer

---

## The Conversation Flow

Think of it like this:

1. **You → Python**: "Get me the tools"
2. **You → Agent**: "Here's who you are"
3. **You → Agent**: "Answer this question"
4. **You → Python**: "Show me what it said"

---

## More Examples

### Adding Tools
```
Hey Python, also grab the "tool" decorator from strands
    from strands import Agent, tool

I'm creating a tool called "add_numbers" - it takes two numbers and adds them
    @tool
    def add_numbers(a: int, b: int) -> int:
        return a + b

Build me an agent called "math_buddy" and give him the add_numbers tool
    math_buddy = Agent(system_prompt="You help with math.", tools=[add_numbers])

Hey math_buddy, add 5 and 3 for me
    response = math_buddy("Add 5 and 3")
```

### Multiple Turns (Conversation)
```
Build me an agent called "chef"
    chef = Agent(system_prompt="You are a helpful chef.")

Hey chef, what should I make for dinner?
    response = chef("What should I make for dinner?")

Cool, how do I make that? (continuing the conversation)
    response = chef("How do I make that?")
```

---

## Quick Reference

| Code | Human Translation |
|------|-------------------|
| `from X import Y` | "Go grab Y from the X toolbox" |
| `name = Agent(...)` | "Build an agent and call it 'name'" |
| `system_prompt="..."` | "Here's your personality/instructions" |
| `response = agent("...")` | "Answer this, save it in 'response'" |
| `print(response)` | "Show me what's in that box" |
| `tools=[...]` | "Here are the tools you can use" |
| `@tool` | "This function is a tool the agent can use" |

---

## When Things Go Wrong

Error messages in human speak:

```
ModuleNotFoundError: No module named 'strands'
```
**"Python can't find that toolbox. Did you install it?"**
Fix: `pip install strands-agents`

---

```
NameError: name 'robot' is not defined
```
**"You're talking to someone who doesn't exist yet. Did you build them first?"**
Fix: Make sure you created the agent before trying to talk to it.

---

```
TypeError: Agent() missing 1 required positional argument: 'system_prompt'
```
**"You forgot to tell the robot something important when building it."**
Fix: Add the `system_prompt="..."` part.

---

```
ValidationError: Invalid model_id
```
**"That brain doesn't exist. Check the spelling or pick a different one."**

---

## Choosing Your Robot's Brain

Different brains (models) for different jobs:

```
Build me an agent using Claude's brain (smart, good at reasoning)
    robot = Agent(
        system_prompt="You are helpful.",
        model_id="global.anthropic.claude-sonnet-4-6"
    )

Build me a cheaper/faster robot using Nova Lite
    robot = Agent(
        system_prompt="You are helpful.",
        model_id="us.amazon.nova-lite-v1:0"
    )

Build me the budget option using Nova Micro
    robot = Agent(
        system_prompt="You are helpful.",
        model_id="us.amazon.nova-micro-v1:0"
    )
```

**Rule of thumb:**
- Complex reasoning → Claude Sonnet
- General tasks → Nova Lite  
- Simple/fast tasks → Nova Micro

---

## Teaching Your Robot to Use Real Tools

Tools let your robot DO things, not just TALK about things.

```
Hey Python, grab the tool decorator too
    from strands import Agent, tool

I'm making a tool that checks the weather - the description helps the robot know when to use it
    @tool
    def get_weather(city: str) -> str:
        """Get the current weather for a city."""
        return f"It's sunny in {city}"

Build me an agent and give him the weather tool
    weather_bot = Agent(
        system_prompt="You help with weather questions.",
        tools=[get_weather]
    )

Hey weather_bot, what's the weather in Austin?
    response = weather_bot("What's the weather in Austin?")
```

**What happens:**
1. You ask about weather
2. Robot thinks: "I have a weather tool, let me use it"
3. Robot calls `get_weather("Austin")`
4. Robot gets the answer and tells you

---

## Robot Memory (Conversation State)

Agents remember what you talked about within a conversation:

```
Build me a chef agent
    chef = Agent(system_prompt="You are a helpful chef.")

Hey chef, I have chicken and rice
    response = chef("I have chicken and rice. What can I make?")

What about that second idea? (chef remembers what he just said)
    response = chef("Tell me more about the second option.")

How long will it take? (chef still remembers the context)
    response = chef("How long will that take to cook?")
```

**The robot remembers everything in THIS conversation.** Start a new conversation = fresh memory.

---

## Common Python Patterns

Beyond Strands - general Python in human speak:

| Code | Human Translation |
|------|-------------------|
| `[a, b, c]` | "A list - bunch of things in a row" |
| `{"name": "Bob", "age": 30}` | "A dictionary - box with labeled compartments" |
| `def do_thing():` | "A recipe I can reuse later" |
| `if x > 5:` | "If this is true, do the next thing" |
| `for item in items:` | "Do this for each thing in the list" |
| `while True:` | "Keep doing this forever (until I say stop)" |
| `try: ... except:` | "Try this, but if it breaks, do this instead" |
| `class Dog:` | "A blueprint for building dogs" |
| `dog = Dog()` | "Build me a dog using that blueprint" |

### Examples in Human Speak

```
Make a list of my favorite foods
    foods = ["pizza", "tacos", "sushi"]

Go through each food and tell me about it
    for food in foods:
        print(f"I love {food}!")

If I have more than 5 foods, I have too many favorites
    if len(foods) > 5:
        print("That's a lot of favorites!")
```

---

## The Conversation Flow (Visual)

```
┌─────────┐     "go grab Agent"      ┌─────────┐
│   YOU   │ ──────────────────────►  │ PYTHON  │
└─────────┘                          └─────────┘
     │                                    │
     │  "build me an agent"               │
     │ ◄──────────────────────────────────┘
     │
     ▼
┌─────────┐     "what's 2+2?"        ┌─────────┐
│   YOU   │ ──────────────────────►  │  AGENT  │
└─────────┘                          └─────────┘
     │                                    │
     │  "it's 4!"                         │
     │ ◄──────────────────────────────────┘
     │
     ▼
┌─────────┐     "show me response"   ┌─────────┐
│   YOU   │ ──────────────────────►  │ SCREEN  │
└─────────┘                          └─────────┘
```

---

## Why This Matters

Code is just instructions written in a specific format. When you read it as a conversation between you and the computer, it stops being scary hieroglyphics and becomes... just talking to your robot friend.

Every line is either:
- **Getting something** (imports)
- **Building something** (creating agents/variables)
- **Asking something** (calling functions)
- **Showing something** (print/output)

That's it. Everything else is just details.
