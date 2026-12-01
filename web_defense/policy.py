"""Finite, route-scoped admission controls. Scores cannot execute actions."""

import math
from dataclasses import dataclass

ROUTES = ("page", "work", "login", "missing", "webhook", "api")
WINDOW = 0.5
MAX_RULES = 8
TTL = 1.25
MAX_SPAN = 2.5
COOLDOWN = 1.5


@dataclass(frozen=True)
class Proposal:
    client: str
    route: str
    score: float
    consecutive: int
    reason: str


@dataclass(frozen=True)
class Rule:
    start: float
    until: float


class ActionEngine:
    def __init__(self, enabled=False):
        self.enabled = enabled
        self.rules = {}
        self.cooldown = {}

    def expire(self, now):
        for key, rule in tuple(self.rules.items()):
            if now >= rule.until:
                del self.rules[key]
                self.cooldown[key] = rule.until + COOLDOWN
        self.cooldown = {key: until for key, until in self.cooldown.items() if until > now}

    def propose(self, proposal, now, clients):
        self.expire(now)
        if (
            type(proposal) is not Proposal
            or type(proposal.client) is not str
            or proposal.client not in clients
            or type(proposal.route) is not str
            or type(proposal.reason) is not str
            or (proposal.route, proposal.reason)
            not in {
                ("work", "client_cost_pressure"),
                ("login", "client_failed_login"),
                ("missing", "client_missing_routes"),
                ("webhook", "client_bot_pressure"),
                ("page", "client_page_pressure"),
            }
            or type(proposal.consecutive) is not int
            or not 2 <= proposal.consecutive <= 64
            or type(proposal.score) not in {float, int}
            or not math.isfinite(proposal.score)
            or not 0 <= proposal.score <= 1_000_000
        ):
            return "rejected"
        key = (proposal.client, proposal.route)
        if not self.enabled:
            return "observe"
        if key in self.cooldown:
            return "cooldown"
        current = self.rules.get(key)
        if current is None and len(self.rules) >= MAX_RULES:
            return "capacity"
        start = current.start if current else now
        until = min(now + TTL, start + MAX_SPAN)
        if current and until <= current.until:
            return "unchanged"
        self.rules[key] = Rule(start, until)
        return "renewed" if current else "applied"

    def cancel(self, now):
        self.enabled = False
        self.rules.clear()
        self.cooldown.clear()
