from anthropic import Anthropic

client = Anthropic()

# The system prompt and tool definitions are the same every call.
# With caching, they are processed once and reused.
SYSTEM_PROMPT = """You are a financial analysis agent. You have access to
SEC filings, earnings transcripts, and market data tools. Always verify
numbers against primary sources before reporting them."""

# First call: system prompt is processed and cached
response_1 = client.messages.create(
    model="claude-sonnet-4-5-20250929",
    max_tokens=4096,
    system=[{
        "type": "text",
        "text": SYSTEM_PROMPT,
        "cache_control": {"type": "ephemeral"}  # Cache this block
    }],
    messages=[{"role": "user", "content": "Analyze Q3 revenue trends"}],
    tools=TOOL_DEFINITIONS,
)

# Second call: system prompt is served from cache (faster, cheaper)
response_2 = client.messages.create(
    model="claude-sonnet-4-5-20250929",
    max_tokens=4096,
    system=[{
        "type": "text",
        "text": SYSTEM_PROMPT,
        "cache_control": {"type": "ephemeral"}
    }],
    messages=[
        {"role": "user", "content": "Analyze Q3 revenue trends"},
        {"role": "assistant", "content": response_1.content},
        {"role": "user", "content": "Now compare with Q2"},
    ],
    tools=TOOL_DEFINITIONS,
)