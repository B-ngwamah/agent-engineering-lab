"""Chapter 2, step 2: plug adapters, one per provider.

Each adapter translates the harness's simple types into one provider's
format on the way out, and turns the provider's answer back into a Reply
on the way in. The rest of the code never sees a provider's format.

See tasks/ch2-build-it.md, step 2.
"""
from __future__ import annotations

import json
from .types import Reply, Tool, ToolCall
from anthropic import Anthropic 
from openai import OpenAI


class ClaudeModel:
    """Anthropic Messages API adapter."""
    def __init__(self,model="claude-opus-5-5",max_tokens=4000,client = None):
        self.client = client or Anthropic()
        self.model = model
        self.max_tokens = max_tokens

    def next(self,system,tools,messages):
        claude_tools = []
        for tool in tools:
            claude_tools.append({
                "name": tool.name,
                "description":tool.description,
                "input_schema": tool.schema,
            })
        response = self.client.messages.create(
            model = self.model,
            max_tokens = self.max_tokens,
            system = system,
            messages=messages,
            tools=claude_tools,
            )
        text = ""                          # empty pile for words
        calls = []                         # empty pile for tickets
        for block in response.content:     # pick up each item
            if block.type == "text":       # is it words?
                text += block.text
            elif block.type == "tool_use": # is it a ticket?
                calls.append(ToolCall(
                    id=block.id,
                    name=block.name,
                    args=block.input,
                ))
        return Reply(
             text=text,
             calls=calls,
             stop=response.stop_reason,
             raw=response,
             input_tokens=response.usage.input_tokens,
             output_tokens=response.usage.output_tokens,
        )


class OpenAIModel:
    """OpenAI Responses API adapter."""
    # TODO: __init__
    def __init__(self,model="gpt-6.3-astra",max_tokens=4000,client = None):
        self.client = client or OpenAI()
        self.model = model
        self.max_tokens = max_tokens

    def next(self,system,tools,messages):
        opennai_tools = []
        for tool in tools:
            opennai_tools.append({
                "type":"function",
                "name":tool.name,
                "description":tool.description,
                "parameters":tool.schema,
            })
        response = self.client.responses.create(
            model=self.model,
            max_output_tokens=self.max_tokens,
            instructions=system,
            input=messages,
            tools=opennai_tools,
        )
        calls = []                             # empty pile for tickets
        for item in response.output:           # pick up each item
            if item.type == "function_call" and response.status != "incomplete":   # is it a ticket?
                calls.append(ToolCall(
                    id=item.call_id,
                    name=item.name,
                    args=json.loads(item.arguments),
                ))
        if response.status == "incomplete":
            stop = "max_tokens"
        elif calls:
            stop = "tool_use"
        else:
            stop ="end_turn"
        return Reply(
            text=response.output_text,
            calls=calls,
            raw=response,
            stop=stop,
            input_tokens=response.usage.input_tokens,
            output_tokens=response.usage.output_tokens,
        )


