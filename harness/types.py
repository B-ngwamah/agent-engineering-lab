"""Chapter 2, step 1: the forms every part of the harness shares.

ToolCall  = the order ticket the model writes
Reply     = everything the model sends back in one go
Tool      = a card describing one tool on the menu
Model     = the job advert: anything with next(system, tools, messages) -> Reply

See tasks/ch2-build-it.md, step 1.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Protocol


# TODO: ToolCall
@dataclass
class ToolCall:
    id: str  #the id of the tool so it could be referenced
    name: str # the name of the tool so we know what tool is being used
    args: dict[str,Any] #additional information about the tool

# TODO: Reply
@dataclass
class Reply:
    text: Any #Any text that comes with the reply but it is usually blank
    calls:list [ToolCall]=field(default_factory=list) #If the are multiple tools called by the model, they will go here
    raw: Any = None # This is the full text that comes back from the model call
    stop: str = "end_turn" #This is when a call ends
    input_tokens: int = 0 
    output_tokens: int = 0 



# TODO: Tool (name, description, params, and a `schema` property)
@dataclass
class Tool:
    name: str #The name of the tool
    description: str #This is what the tool does and what will be fed to the model
    params: dict[str,dict] #This allows for personalisation of the tool and the schema it needs to be
    fn: Callable[..., str]
    effect: str = "read"
    @property
    def schema(self):
        return {
            "type": "object",
            "properties": self.params,
            "required": list(self.params),
        }

# TODO: Model (a Protocol with one method, next)
class Model(Protocol):
    def next(self,system:str,
             tools: list["Tool"],
             messages: list[dict])-> Reply:
        ...
        
