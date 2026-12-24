// Name: Prachi | Module 3 Assignment 4 - Task 4: Server route returning validated structured data
// Provider & Model: OpenAI (gpt-4o-mini) via @ai-sdk/openai (stub fallback when no API key is set).
// SDK functions used: generateObject, NoObjectGeneratedError (from "ai"), z (from "zod"), openai.

import { openai } from "@ai-sdk/openai";
import { generateObject, NoObjectGeneratedError } from "ai";
import { z } from "zod";

// Swap provider/model on this single line.
const MODEL = openai("gpt-4o-mini");

// Fixed schema enforced by the SDK before our route code ever uses the object.
const TicketSchema = z.object({
  category: z.enum(["authentication", "billing", "bug", "feature_request", "other"]),
  urgency: z.number().int().min(1).max(5),
  summary: z.string().min(1),
  needsHuman: z.boolean(),
});

const SAMPLE_TICKET = `Subject: Cannot log in after password reset

Since yesterday I cannot log into my account on the mobile app.
I reset my password twice but it still says invalid credentials.
I have an important client demo in two hours and I am stuck.
Please help fast. - Meera`;

export async function GET(): Promise<Response> {
  // Stub fallback so the route still returns clean schema-validated JSON without a paid key.
  if (!process.env.OPENAI_API_KEY) {
    const stubTicket = TicketSchema.parse({
      category: "authentication",
      urgency: 5,
      summary: "Meera cannot log in on mobile after resetting her password twice before an urgent client demo.",
      needsHuman: true,
    });
    return Response.json({
      source: "stub (no OPENAI_API_KEY set)",
      ticket: stubTicket,
    });
  }

  try {
    const { object } = await generateObject({
      model: MODEL,
      schema: TicketSchema,
      temperature: 0,
      prompt: [
        "Extract structured triage data from the customer support ticket below.",
        "Return a category label, urgency score (1-5), one-line summary, and whether a human must step in.",
        "",
        SAMPLE_TICKET,
      ].join("\n"),
    });

    return Response.json({
      source: "gpt-4o-mini",
      ticket: object,
    });
  } catch (error) {
    // Handle missing/unparseable fields cleanly so broken data is never returned to callers.
    if (NoObjectGeneratedError.isInstance(error)) {
      return Response.json(
        {
          error: "Model output failed schema validation; no broken data returned.",
          detail: error.message,
        },
        { status: 422 }
      );
    }
    const message = error instanceof Error ? error.message : "Unknown server error";
    return Response.json({ error: `Extraction failed: ${message}` }, { status: 502 });
  }
}
