"""The only place that talks to a model.

Every step in the observatory makes the same kind of call: a prompt goes in,
text (and sometimes validated data) comes out, and we learn what it cost.
Keeping that behind one small interface means the pipeline can be tested
with a scripted stand-in, and that a second provider is a second class
rather than a second pipeline.
"""

from __future__ import annotations

import asyncio
import json
import re
import urllib.request
from dataclasses import dataclass
from typing import Protocol


class StepFailed(Exception):
    """A model call did not produce a usable result."""

    def __init__(self, message: str, cost_usd: float = 0.0):
        super().__init__(message)
        self.cost_usd = cost_usd


@dataclass
class Reply:
    text: str
    data: dict | None
    cost_usd: float
    model: str
    auth: str = ""
    tokens: dict | None = None      # input, output, cache_read, cache_write


class Backend(Protocol):
    async def ask(self, *, prompt: str, model: str, web: bool = False,
                  schema: dict | None = None, max_usd: float | None = None,
                  effort: str | None = None) -> Reply: ...


def clean(text: str) -> str:
    """House style, enforced by code instead of by asking nicely.

    No artifact may contain an em-dash. Models reach for it constantly, so
    it is replaced here once rather than policed in every prompt.
    """
    text = re.sub(r"\s*—\s*", ", ", text)
    return text.strip()


def clean_data(value):
    if isinstance(value, str):
        return clean(value)
    if isinstance(value, list):
        return [clean_data(v) for v in value]
    if isinstance(value, dict):
        return {k: clean_data(v) for k, v in value.items()}
    return value


def json_from_text(text: str) -> dict | None:
    """Fallback for when a model answers with JSON in prose or a code fence."""
    fenced = re.search(r"```(?:json)?\s*(\{.*\})\s*```", text, re.S)
    candidate = fenced.group(1) if fenced else text[text.find("{"):text.rfind("}") + 1]
    try:
        value = json.loads(candidate)
    except (ValueError, TypeError):
        return None
    return value if isinstance(value, dict) else None


class AgentBackend:
    """Claude through the Claude Agent SDK, paid for by an API key.

    Each call starts a fresh, isolated agent:
    - no system prompt and no project settings, so nothing in this repo
      (not even CLAUDE.md) leaks into what the model is asked;
    - no tools at all, or web search and fetch only when `web=True`;
    - the API key from .env, never a logged-in Claude subscription.
    """

    WEB_TOOLS = ["WebSearch", "WebFetch"]
    TIMEOUT_SECONDS = 45 * 60      # one call; a research step can take a while

    def __init__(self, api_key: str):
        if not api_key:
            raise SystemExit(
                "No ANTHROPIC_API_KEY found. Paste your key into the .env file "
                "(copy .env.example if .env does not exist yet)."
            )
        self.api_key = api_key

    async def ask(self, *, prompt, model, web=False, schema=None, max_usd=None,
                  effort=None) -> Reply:
        from claude_agent_sdk import (ClaudeAgentOptions, ResultMessage,
                                      SystemMessage, query)

        tools = self.WEB_TOOLS if web else []
        options = ClaudeAgentOptions(
            model=model,
            system_prompt=None,
            tools=tools,
            allowed_tools=tools,
            permission_mode="dontAsk",
            setting_sources=[],
            effort=effort,
            max_budget_usd=max_usd,
            output_format={"type": "json_schema", "schema": schema} if schema else None,
            env={"ANTHROPIC_API_KEY": self.api_key},
        )
        result, auth = None, ""

        async def converse() -> None:
            nonlocal result, auth
            async for message in query(prompt=prompt, options=options):
                if isinstance(message, SystemMessage) and message.subtype == "init":
                    auth = str(message.data.get("apiKeySource", ""))
                elif isinstance(message, ResultMessage):
                    result = message

        try:
            await asyncio.wait_for(converse(), timeout=self.TIMEOUT_SECONDS)
        except asyncio.TimeoutError as exc:
            raise StepFailed(f"{model}: no answer within {self.TIMEOUT_SECONDS // 60} minutes") from exc
        except Exception as exc:  # the SDK raises after an error result
            if result is None:
                raise StepFailed(f"{model}: {exc}") from exc
        if result is None:
            raise StepFailed(f"{model}: the agent ended without a result")
        if auth and auth != "ANTHROPIC_API_KEY":
            raise StepFailed(
                f"the agent authenticated with '{auth}', not the API key in .env. "
                "Stopping so the run does not draw on a Claude subscription."
            )
        cost = float(result.total_cost_usd or 0.0)
        if result.is_error:
            reason = result.result or "; ".join(result.errors or []) or result.subtype
            raise StepFailed(f"{model}: {reason}", cost)
        text = (result.result or "").strip()
        data = result.structured_output if schema else None
        if schema and not isinstance(data, dict):
            data = json_from_text(text)
        if schema and data is None:
            raise StepFailed(f"{model}: no structured answer came back", cost)
        usage = result.usage or {}
        tokens = {"input": usage.get("input_tokens", 0), "output": usage.get("output_tokens", 0),
                  "cache_read": usage.get("cache_read_input_tokens", 0),
                  "cache_write": usage.get("cache_creation_input_tokens", 0)}
        return Reply(text=text, data=data, cost_usd=cost, model=model, auth=auth, tokens=tokens)


class OpenRouterBackend:
    """Any model on OpenRouter, for text-only steps.

    This exists for one purpose: comparing model families on the same
    material, the way the v1 observatory did. It cannot search the web, so
    the pipeline only uses it for exploration, scenario and framework lanes.
    """

    URL = "https://openrouter.ai/api/v1/chat/completions"

    def __init__(self, api_key: str):
        if not api_key:
            raise SystemExit("This model needs OPENROUTER_API_KEY in the .env file.")
        self.api_key = api_key

    async def ask(self, *, prompt, model, web=False, schema=None, max_usd=None,
                  effort=None) -> Reply:
        if web:
            raise StepFailed(f"{model}: OpenRouter lanes cannot do web research")
        slug = model.removeprefix("openrouter/")
        body = {"model": slug, "messages": [{"role": "user", "content": prompt}],
                "usage": {"include": True}}
        request = urllib.request.Request(
            self.URL, data=json.dumps(body).encode(),
            headers={"Authorization": f"Bearer {self.api_key}",
                     "Content-Type": "application/json"})

        def send() -> dict:
            with urllib.request.urlopen(request, timeout=900) as response:
                return json.loads(response.read())

        try:
            payload = await asyncio.to_thread(send)
            text = payload["choices"][0]["message"]["content"] or ""
        except Exception as exc:
            raise StepFailed(f"{model}: {exc}") from exc
        cost = float((payload.get("usage") or {}).get("cost") or 0.0)
        data = json_from_text(text) if schema else None
        if schema and data is None:
            raise StepFailed(f"{model}: no structured answer came back")
        return Reply(text=text.strip(), data=data, cost_usd=cost, model=model)


class Router:
    """Sends each call to the right provider, by the shape of the model id."""

    def __init__(self, anthropic_key: str, openrouter_key: str = ""):
        self._anthropic_key = anthropic_key
        self._openrouter_key = openrouter_key
        self._agent: AgentBackend | None = None
        self._openrouter: OpenRouterBackend | None = None

    async def ask(self, *, prompt, model, web=False, schema=None, max_usd=None,
                  effort=None) -> Reply:
        if model.startswith("openrouter/"):
            self._openrouter = self._openrouter or OpenRouterBackend(self._openrouter_key)
            backend: Backend = self._openrouter
        else:
            self._agent = self._agent or AgentBackend(self._anthropic_key)
            backend = self._agent
        return await backend.ask(prompt=prompt, model=model, web=web, schema=schema,
                                 max_usd=max_usd, effort=effort)


class Budget:
    """Counts dollars and stops the run before it overspends.

    The figure is the SDK's own estimate of each call. Treat the Console
    billing page as the truth and this as the brake.
    """

    class Reached(Exception):
        pass

    def __init__(self, limit_usd: float, per_call_usd: float, spent_usd: float = 0.0):
        self.limit = limit_usd
        self.per_call = per_call_usd
        self.spent = spent_usd

    def allowance(self) -> float:
        left = self.limit - self.spent
        if left <= 0.05:
            raise Budget.Reached(f"budget of ${self.limit:.2f} reached (${self.spent:.2f} spent)")
        return min(self.per_call, left)

    def add(self, usd: float) -> None:
        self.spent += usd
