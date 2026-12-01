from dotenv import load_dotenv       # like: import 'dotenv/config'
from anthropic import Anthropic      # like: import Anthropic from '@anthropic-ai/sdk'

load_dotenv()                        # loads ANTHROPIC_API_KEY from .env into the environment (like process.env)
client = Anthropic()                 # like: const client = new Anthropic()

msg = client.messages.create(        # like: await client.messages.create({...}), but synchronous, so no await
    model="claude-sonnet-5-5",
    max_tokens=300,
    messages=[{"role": "user", "content": "Explain RAG to a JS developer in 3 sentences."}],
)

print(msg.content[0].text)           # like: console.log(msg.content[0].text)
