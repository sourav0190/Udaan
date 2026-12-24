// Name: Sourav | Module 3 Assignment 4 - Task 5: Chat page handling busy, error/retry, and stop states
// Provider & Model: Connects only to server route /api/task2 (never calls a model from the browser).
// SDK hooks & classes used: useChat (with status, error, stop, regenerate), DefaultChatTransport, useState.

"use client";

import { useChat } from "@ai-sdk/react";
import { DefaultChatTransport } from "ai/ui";
import { useState, type FormEvent } from "react";

export default function ResilientChatPage() {
  const [input, setInput] = useState("");

  const { messages, sendMessage, status, error, stop, regenerate } = useChat({
    transport: new DefaultChatTransport({
      api: "/api/task2",
    }),
  });

  const isBusy = status === "submitted" || status === "streaming";
  const hasError = status === "error" || Boolean(error);

  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    const trimmed = input.trim();
    if (!trimmed || isBusy) return;
    sendMessage({ text: trimmed });
    setInput("");
  };

  return (
    <main className="mx-auto flex min-h-screen max-w-2xl flex-col gap-4 p-6">
      <header className="flex items-center justify-between">
        <h1 className="text-2xl font-semibold">Task 5: Resilient Streaming Chat</h1>
        <span className="rounded bg-gray-100 px-2 py-1 text-xs font-medium text-gray-700">
          Status: {status}
        </span>
      </header>

      <div className="flex-1 space-y-3 overflow-y-auto rounded-lg border p-4">
        {messages.length === 0 ? (
          <p className="text-sm text-gray-500">Ask anything to test streaming, stop, and retry states.</p>
        ) : (
          messages.map((message) => (
            <div key={message.id} className="rounded-md bg-gray-100 p-3">
              <div className="mb-1 text-xs font-semibold uppercase tracking-wide text-gray-600">
                {message.role}
              </div>
              <div className="whitespace-pre-wrap text-sm">
                {message.parts.map((part, idx) =>
                  part.type === "text" ? <span key={idx}>{part.text}</span> : null
                )}
              </div>
            </div>
          ))
        )}

        {isBusy && (
          <p className="text-xs italic text-blue-600">Assistant is generating a reply...</p>
        )}
      </div>

      {/* Friendly error banner with Retry action calling regenerate() */}
      {hasError && (
        <div
          role="alert"
          className="flex items-center justify-between rounded-md border border-red-300 bg-red-50 px-3 py-2 text-sm text-red-800"
        >
          <span>Something went wrong while generating the reply. Please try again.</span>
          <button
            type="button"
            onClick={() => regenerate()}
            className="ml-3 rounded bg-red-600 px-3 py-1 text-xs font-medium text-white"
          >
            Retry
          </button>
        </div>
      )}

      <form onSubmit={handleSubmit} className="flex gap-2">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Ask a question..."
          className="flex-1 rounded-md border px-3 py-2 text-sm"
          disabled={isBusy}
        />

        {/* Stop action shown only while a response is actively streaming */}
        {isBusy && (
          <button
            type="button"
            onClick={() => stop()}
            className="rounded-md border border-gray-400 bg-white px-4 py-2 text-sm font-medium text-gray-800"
          >
            Stop
          </button>
        )}

        <button
          type="submit"
          disabled={isBusy || !input.trim()}
          className="rounded-md bg-blue-600 px-4 py-2 text-sm font-medium text-white disabled:opacity-50"
        >
          Send
        </button>
      </form>
    </main>
  );
}
