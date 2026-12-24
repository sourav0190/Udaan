# Name: Sourav | Module 3 Assignment 1 - Task 2: Measure how text is split and priced

import tiktoken

ENCODING_NAME = "cl100k_base"
RATE_PER_1000_TOKENS = 0.15  # USD per 1,000 input tokens

samples = [
    ("Common word", "hello"),
    ("Rare / long word", "electroencephalography"),
    ("Mixed-case technical term", "XMLHttpRequestHandler"),
    ("Non-English sentence (Hindi)", "आज मौसम बहुत सुहावना है और मैं पायथन सीख रहा हूँ।"),
    (
        "Full paragraph (English)",
        "Large language models do not read text character by character or word by word. "
        "Instead, a tokenizer splits incoming text into subword units called tokens. "
        "Common words often fit into a single token, while unfamiliar terms, code "
        "identifiers, and non-English scripts usually break into multiple smaller tokens, "
        "directly affecting both context-window usage and API billing.",
    ),
]

encoding = tiktoken.get_encoding(ENCODING_NAME)

print(f"Encoding: {ENCODING_NAME}")
print(f"Pricing : ${RATE_PER_1000_TOKENS:.2f} USD per 1,000 input tokens")
print("=" * 72)

total_tokens = 0
total_cost = 0.0

for label, text in samples:
    token_ids = encoding.encode(text)
    decoded_units = [encoding.decode([tid]) for tid in token_ids]
    token_count = len(token_ids)
    cost = (token_count / 1000) * RATE_PER_1000_TOKENS
    total_tokens += token_count
    total_cost += cost

    print(f"\n[{label}]")
    print(f"Original text : {text}")
    print(f"Token count   : {token_count}")
    print(f"Decoded units : {decoded_units}")
    print(f"Estimated cost: ${cost:.6f} USD")

print("\n" + "=" * 72)
print(f"Combined total tokens: {total_tokens}")
print(f"Combined total cost  : ${total_cost:.6f} USD")

# ---------------------------------------------------------------------------
# Why does a model struggle to count the letters in a word such as "strawberry"?
# A model receives integer token IDs rather than individual letters. Because
# "strawberry" is split into multi-letter subword chunks (such as "str", "aw",
# "berry"), the model does not directly see a list of single characters to count
# and must infer spelling from statistical training patterns instead.
#
# Why does the same sentence usually cost more in a non-English language than in English?
# Encodings like cl100k_base are trained primarily on English text, so common
# English words merge into single tokens. Non-English scripts (like Hindi or
# Arabic) have fewer dedicated subword tokens and often split into individual
# characters or raw UTF-8 byte tokens, producing far more tokens—and therefore
# higher billing—for the same meaning.
