// Name: Prachi | Module 3 Assignment 4 - Task 3: Chat page wired to the streaming route
// Provider & Model: Connects only to server route /api/task2 (never calls a model from the browser).
// SDK hooks & classes used: useChat (from "@ai-sdk/react"), DefaultChatTransport (from "ai/ui"), useState.

"use client";

import { useChat } from "@ai-sdk/react";
import { DefaultChatTransport } from "ai/ui";
import { useState, type FormEvent } from "react";

export default function ChatPage() {
  const [input, setInput] = useState("");

  // useChat manages conversation state and streaming updates automatically.
  const { messages, sendMessage, status } = useChat({
    transport: new DefaultChatTransport({
      api: "/api/task2",
    }),
  });

  const isBusy = status === "submitted" || status === "streaming";

  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    const trimmed = input.trim();
    if (!trimmed || isBusy) return;
    sendMessage({ text: trimmed });
    setInput("");
  };

  return (
    <main className="mx-auto flex min-h-screen max-w-2xl flex-col gap-4 p-6">
      <h1 className="text-2xl font-semibold">Task 3: Streaming Chat</h1>

      <div className="flex-1 space-y-3 overflow-y-auto rounded-lg border p-4">
        {messages.length === 0 ? (
          <p className="text-sm text-gray-500">Send a message to start chatting.</p>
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
      </div>

      <form onSubmit={handleSubmit} className="flex gap-2">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Ask a question..."
          className="flex-1 rounded-md border px-3 py-2 text-sm"
          disabled={isBusy}
        />
        <button
          type="submit"
          disabled={isBusy || !input.trim()}
          className="rounded-md bg-blue-600 px-4 py-2 text-sm font-medium text-white disabled:opacity-50"
        >
          {isBusy ? "Sending..." : "Send"}
        </button>
      </form>
    </main>
  );
}
