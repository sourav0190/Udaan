// Name: Prachi | Module 3 Assignment 4 - Task 2: Streaming route with a system prompt
// Provider & Model: OpenAI (gpt-4o-mini) via @ai-sdk/openai (stub stream fallback if key absent).
// SDK functions used: streamText, convertToModelMessages, createUIMessageStream, createUIMessageStreamResponse, UIMessage.

import { openai } from "@ai-sdk/openai";
import {
  convertToModelMessages,
  createUIMessageStream,
  createUIMessageStreamResponse,
  streamText,
  type UIMessage,
} from "ai";

// Allow enough runtime for streamed replies to finish before the server cuts off.
export const maxDuration = 30;

// Swap provider/model on this single line.
const MODEL = openai("gpt-4o-mini");

// System instruction pinning tone, length, format, one MUST, and one MUST NOT.
const SYSTEM_INSTRUCTION = [
  "You are a concise, friendly software engineering tutor.",
  "Tone: clear, encouraging, and beginner-friendly.",
  "Length and format: reply in at most 3 short sentences or 3 concise bullet points.",
  "MUST ALWAYS: explain technical terms in plain English with a tiny example when helpful.",
  "MUST NEVER: ask the user for API keys, passwords, or personal credentials.",
].join(" ");

export async function POST(req: Request): Promise<Response> {
  const body = (await req.json()) as { messages?: UIMessage[] };
  const messages = body.messages ?? [];

  // If no API key is set in .env.local, stream a deterministic stub reply in UI message format.
  if (!process.env.OPENAI_API_KEY) {
    const stream = createUIMessageStream({
      execute: ({ writer }) => {
        const textId = "stub-text-1";
        writer.write({ type: "text-start", id: textId });
        writer.write({
          type: "text-delta",
          id: textId,
          delta:
            "This is a streamed stub reply because OPENAI_API_KEY is not set in .env.local. " +
            "Your system instruction is active and ready for live streaming!",
        });
        writer.write({ type: "text-end", id: textId });
      },
    });
    return createUIMessageStreamResponse({ stream });
  }

  // Convert rich UI messages from useChat into the ModelMessage shape expected by the LLM.
  const modelMessages = await convertToModelMessages(messages);

  const result = streamText({
    model: MODEL,
    system: SYSTEM_INSTRUCTION,
    messages: modelMessages,
    temperature: 0.4,
    maxOutputTokens: 220,
  });

  return result.toUIMessageStreamResponse();
}
