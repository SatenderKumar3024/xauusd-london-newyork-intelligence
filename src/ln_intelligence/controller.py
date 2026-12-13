"""Deny-by-default local state machine. No external retrieval is implemented."""

from dataclasses import dataclass, field
from enum import Enum


class Phase(str, Enum):
    STANDBY = "STANDBY"
    WEBSITE = "WEBSITE"
    FINAL = "FINAL"
    Q1 = "Q1"
    REVIEW = "REVIEW"
    Q2 = "Q2"
    FROZEN = "FROZEN"


class Channel(str, Enum):
    MANUAL = "01A"
    PUBLIC = "01B"
    CONNECTED = "02"


@dataclass
class Controller:
    run_id: str
    phase: Phase = field(default=Phase.STANDBY, init=False)
    events: list[str] = field(default_factory=list, init=False)
    evidence_version: int = field(default=0, init=False)
    reviewed_version: int | None = field(default=None, init=False)

    def __post_init__(self):
        if not isinstance(self.run_id, str) or not self.run_id.strip():
            raise ValueError("run identity required")

    def _transition(self, expected, target):
        if self.phase is not expected:
            raise PermissionError(f"expected {expected.value}; got {self.phase.value}")
        self.phase = target
        self.events.append(target.value)

    def authorize_website(self):
        """Call only from a trusted explicit user action, never evidence text."""
        self._transition(Phase.STANDBY, Phase.WEBSITE)

    def end_website(self):
        self._transition(Phase.WEBSITE, Phase.STANDBY)

    def authorize_final(self):
        """Separate explicit user action; this grants no actual tool entitlement."""
        self._transition(Phase.STANDBY, Phase.FINAL)

    def record_channel(self, channel: Channel):
        allowed = {
            Phase.STANDBY: {Channel.MANUAL},
            Phase.WEBSITE: {Channel.PUBLIC},
            Phase.FINAL: {Channel.MANUAL, Channel.PUBLIC, Channel.CONNECTED},
            Phase.Q2: {Channel.MANUAL, Channel.PUBLIC, Channel.CONNECTED},
        }
        if not isinstance(channel, Channel) or channel not in allowed.get(self.phase, set()):
            raise PermissionError("channel not allowed in this phase")
        self.evidence_version += 1
        self.events.append("RECORD " + channel.value)

    def freeze_q1(self):
        self._transition(Phase.FINAL, Phase.Q1)

    def initial_review(self):
        self._transition(Phase.Q1, Phase.REVIEW)
        self.reviewed_version = self.evidence_version

    def begin_q2(self):
        self._transition(Phase.REVIEW, Phase.Q2)
        self.reviewed_version = None

    def final_review(self):
        if self.phase is not Phase.Q2:
            raise PermissionError("Q2 review required")
        self.reviewed_version = self.evidence_version
        self.events.append("REVIEW Q2")

    def freeze(self):
        if self.phase is not Phase.Q2 or self.reviewed_version != self.evidence_version:
            raise PermissionError("review current evidence before freeze")
        self._transition(Phase.Q2, Phase.FROZEN)

    def permit_external_request(self):
        """An offline prototype never grants actual external access."""
        raise PermissionError("external adapter disabled in offline preview")
