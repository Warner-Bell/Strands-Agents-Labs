/**
 * TS Lab 1: Getting Started
 * =========================
 * The TypeScript counterpart to Python `labs/lab-01-getting-started`.
 * Creates an agent with one custom, Zod-typed tool and asks it a question
 * that requires the tool.
 *
 * Verified against @strands-agents/sdk v1.15.0 on Node 22:
 *   - `tool({...})` builds a tool from a Zod inputSchema + callback
 *   - `new Agent({ tools })` constructs (no credentials needed)
 *   - `agent.invoke(...)` runs the model-driven loop (needs a model provider;
 *     defaults to Amazon Bedrock / Claude Sonnet 4.6)
 *
 * Run:
 *   npm install
 *   # configure AWS credentials for Bedrock (see ../README.md), then:
 *   npm start
 */
import { Agent, tool } from '@strands-agents/sdk'
import z from 'zod'

// A custom tool: the callback runs locally; the model decides when to call it.
const letterCounter = tool({
  name: 'letter_counter',
  description:
    'Count occurrences of a specific letter in a word (case-insensitive).',
  inputSchema: z
    .object({
      word: z.string().describe('The input word to search in'),
      letter: z.string().describe('The single letter to count'),
    })
    .refine((data) => data.letter.length === 1, {
      message: "The 'letter' parameter must be a single character",
    }),
  callback: (input) => {
    const { word, letter } = input
    const lowerWord = word.toLowerCase()
    const lowerLetter = letter.toLowerCase()
    let count = 0
    for (const char of lowerWord) {
      if (char === lowerLetter) count++
    }
    return `The letter '${letter}' appears ${count} time(s) in '${word}'`
  },
})

async function main(): Promise<void> {
  // The agent constructs with no credentials; only invoke() calls a model.
  // By default it uses Amazon Bedrock with Claude Sonnet 4.6 - pin a
  // model explicitly in production (see the model-providers docs).
  const agent = new Agent({
    tools: [letterCounter],
  })
  console.log('✅ Agent constructed with the letter_counter tool.')

  const message = `Tell me how many letter R's are in the word "strawberry" 🍓`
  console.log(`\nAsking: ${message}\n`)

  try {
    const result = await agent.invoke(message)
    console.log(result.lastMessage)
  } catch (err) {
    console.error(`\nError invoking the agent: ${(err as Error).message}`)
    console.error(
      '💡 Make sure model provider credentials are configured ' +
        '(AWS credentials with Amazon Bedrock access by default). ' +
        'The agent above still constructed successfully.'
    )
  }
}

main()
