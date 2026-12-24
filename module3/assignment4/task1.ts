// Name: Sourav | Module 3 Assignment 4 - Task 1: Server route returning one complete answer
// Provider & Model: OpenAI (gpt-4o-mini) via @ai-sdk/openai (single-line swap; stub fallback if key absent).
// SDK functions used: generateText (from "ai"), openai (from "@ai-sdk/openai").

import { openai } from "@ai-sdk/openai";
import { generateText } from "ai";

// Swap provider/model on this single line without touching the rest of the route.
const MODEL = openai("gpt-4o-mini");

const FIXED_PROMPT = "Share one interesting science fact in two clear sentences.";

export async function GET(): Promise<Response> {
  // If no key is configured in .env.local, return a safe fixed stub preserving the response shape.
  if (!process.env.OPENAI_API_KEY) {
    return Response.json({
      text: "Honey never spoils: sealed pots of edible honey over 3,000 years old have been found in ancient Egyptian tombs. Its low moisture content and natural acidity prevent bacteria and fungi from growing.",
      model: "stub (no OPENAI_API_KEY set)",
      usage: { inputTokens: 12, outputTokens: 34, totalTokens: 46 },
    });
  }

  try {
    // Single-shot call waits for the entire answer before returning JSON.
    const { text, usage } = await generateText({
      model: MODEL,
      prompt: FIXED_PROMPT,
      temperature: 0.2,
      maxOutputTokens: 120,
    });

    return Response.json({
      text,
      model: "gpt-4o-mini",
      usage,
    });
  } catch (error) {
    const message = error instanceof Error ? error.message : "Unknown server error";
    return Response.json({ error: `Model request failed: ${message}` }, { status: 502 });
  }
}
