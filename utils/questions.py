"""Workplace scenario question bank with randomization."""

from __future__ import annotations

import random
from dataclasses import dataclass

import streamlit as st


@dataclass(frozen=True)
class Question:
    id: str
    category: str
    level: int
    prompt: str
    context: str
    difficulty: str
    tips: str


def _q(qid, cat, lvl, prompt, context, diff, tips):
    return Question(qid, cat, lvl, prompt, context, diff, tips)


QUESTION_BANK: list[Question] = [
    # Communication L1-L5
    _q("comm_l1_1", "communication", 1, "Introduce yourself to a new team.", "You joined a cross-functional squad today. Keep it warm and professional in 30–45 seconds.", "easy", "Name, role, one strength, openness to collaborate."),
    _q("comm_l1_2", "communication", 1, "Explain a delay to your manager.", "A vendor missed a deadline and your task slipped by two days.", "easy", "Own the impact, share cause, give revised ETA."),
    _q("comm_l1_3", "communication", 1, "Ask a clarifying question in a meeting.", "Leadership shared vague goals for Q3.", "easy", "Be specific; show you listened."),
    _q("comm_l2_1", "communication", 2, "Summarize a long email thread.", "Ten replies deep on a policy change.", "medium", "Situation, decisions, open questions, your ask."),
    _q("comm_l2_2", "communication", 2, "Give constructive feedback to a peer.", "Their slides were hard to follow.", "medium", "Behavior, impact, suggestion, invite dialogue."),
    _q("comm_l2_3", "communication", 2, "Present a status update in standup.", "You're 70% done but blocked on legal review.", "medium", "Yesterday, today, blockers."),
    _q("comm_l3_1", "communication", 3, "Facilitate alignment between two teams.", "Product wants speed; engineering wants stability.", "medium", "Reflect both views; propose trade-offs."),
    _q("comm_l3_2", "communication", 3, "Respond to a tough client email.", "Client says your team 'doesn't listen.'", "hard", "Empathy first, facts second, next step third."),
    _q("comm_l4_1", "communication", 4, "Deliver bad news to stakeholders.", "Launch date moves out six weeks.", "hard", "Transparency, rationale, mitigation plan."),
    _q("comm_l5_1", "communication", 5, "Influence without authority.", "You need another department to reprioritize your request.", "hard", "Shared goals, mutual benefit, clear ask."),

    # Teamwork
    _q("team_l1_1", "teamwork", 1, "Welcome a new teammate.", "They seem nervous in their first standup.", "easy", "Warmth, offer help, set expectations."),
    _q("team_l1_2", "teamwork", 1, "Offer help when a colleague is overloaded.", "They mentioned working late three nights.", "easy", "Specific offer, not vague 'let me know.'"),
    _q("team_l2_1", "teamwork", 2, "Resolve a misunderstanding about task ownership.", "Both of you thought the other would send the report.", "medium", "No blame; clarify RACI going forward."),
    _q("team_l2_2", "teamwork", 2, "Celebrate a team win.", "Your squad shipped ahead of schedule.", "medium", "Credit others, tie to impact."),
    _q("team_l3_1", "teamwork", 3, "Mediate when two peers disagree on approach.", "Debate is getting heated in a planning session.", "medium", "Pause, paraphrase, find shared criterion."),
    _q("team_l4_1", "teamwork", 4, "Onboard remote teammates across time zones.", "New hires in APAC join your US-led team.", "hard", "Async norms, documentation, inclusion."),
    _q("team_l5_1", "teamwork", 5, "Rebuild trust after a missed commitment.", "Your team failed to deliver a promised milestone.", "hard", "Accountability, learning, concrete repair steps."),

    # Problem solving
    _q("prob_l1_1", "problem_solving", 1, "Describe how you'd troubleshoot a customer complaint.", "Users say checkout is slow on mobile.", "easy", "Reproduce, measure, hypothesize, test."),
    _q("prob_l2_1", "problem_solving", 2, "Prioritize three urgent bugs.", "Sales demo tomorrow; one bug is cosmetic.", "medium", "Impact, urgency, effort matrix."),
    _q("prob_l2_2", "problem_solving", 2, "Propose a workaround when blocked.", "Third-party API is down until Friday.", "medium", "Short-term fix + long-term plan."),
    _q("prob_l3_1", "problem_solving", 3, "Analyze root cause of recurring incidents.", "Same outage happened twice this month.", "medium", "5 Whys, systemic fixes."),
    _q("prob_l4_1", "problem_solving", 4, "Design a decision with incomplete data.", "Must choose vendor today with partial benchmarks.", "hard", "Assumptions, risks, reversible vs irreversible."),
    _q("prob_l5_1", "problem_solving", 5, "Lead post-mortem without blame culture.", "Outage affected 20% of users.", "hard", "Facts, timeline, actions, learning."),

    # Conflict resolution
    _q("conf_l1_1", "conflict_resolution", 1, "De-escalate a tense Slack thread.", "Teammate used sharp tone about your PR.", "easy", "Assume good intent, move to call."),
    _q("conf_l2_1", "conflict_resolution", 2, "Address passive-aggressive behavior.", "Colleague says 'fine' but misses deadlines.", "medium", "Private conversation, specific examples."),
    _q("conf_l3_1", "conflict_resolution", 3, "Negotiate competing priorities with a peer.", "You both need the same designer this week.", "medium", "Interests not positions."),
    _q("conf_l4_1", "conflict_resolution", 4, "Handle conflict between your reports.", "They stopped collaborating after a disagreement.", "hard", "Facilitate, norms, follow-up."),
    _q("conf_l5_1", "conflict_resolution", 5, "Resolve cross-department conflict at director level.", "Sales promises features engineering can't build.", "hard", "Shared KPI, escalation path, policy."),

    # Leadership
    _q("lead_l1_1", "leadership", 1, "Motivate a discouraged teammate.", "They feel their work 'doesn't matter.'", "easy", "Connect work to impact, small wins."),
    _q("lead_l2_1", "leadership", 2, "Delegate a high-visibility task.", "You can't lead the presentation alone.", "medium", "Context, authority, support, check-ins."),
    _q("lead_l3_1", "leadership", 3, "Give a vision talk to your team.", "Strategy shifted toward enterprise customers.", "medium", "Why, what changes, what stays."),
    _q("lead_l4_1", "leadership", 4, "Coach an underperformer.", "Missed goals two quarters; attitude is good.", "hard", "Expectations, support plan, timeline."),
    _q("lead_l5_1", "leadership", 5, "Lead through organizational change.", "Restructure creates role uncertainty.", "hard", "Transparency, empathy, stability anchors."),

    # Stakeholder / executive communication
    _q("exec_l1_1", "stakeholder_communication", 1, "Answer 'What do you do?' to an executive.", "Elevator ride with the CFO.", "easy", "Outcome-focused, no jargon."),
    _q("exec_l2_1", "stakeholder_communication", 2, "Request budget for a tool.", "Need $50k for analytics platform.", "medium", "ROI, risk of not doing it."),
    _q("exec_l3_1", "stakeholder_communication", 3, "Present quarterly results to leadership.", "Metrics mixed: revenue up, churn up.", "medium", "Headline, drivers, actions."),
    _q("exec_l4_1", "stakeholder_communication", 4, "Push back on unrealistic executive ask.", "CEO wants feature in two weeks.", "hard", "Trade-offs, options, recommendation."),
    _q("exec_l5_1", "stakeholder_communication", 5, "Brief the board on a crisis.", "Data breach under investigation.", "hard", "Facts known, actions taken, next update."),
]

# Expand bank with additional variants per level
_EXTRA = []
for cat, prefix in [
    ("communication", "comm"),
    ("teamwork", "team"),
    ("problem_solving", "prob"),
    ("conflict_resolution", "conf"),
    ("leadership", "lead"),
    ("stakeholder_communication", "exec"),
]:
    scenarios = [
        (1, "Share a quick win from this week.", "Team morale is low after a tough sprint.", "easy"),
        (2, "Explain a technical concept to a non-technical partner.", "Marketing needs to understand A/B test results.", "medium"),
        (3, "Propose a process improvement.", "Meetings run over and decisions stall.", "medium"),
        (4, "Align executives on a controversial decision.", "Two VPs disagree on market entry timing.", "hard"),
        (5, "Close a high-stakes presentation with a clear ask.", "You have 60 seconds left with the CEO.", "hard"),
    ]
    for i, (lvl, prompt, ctx, diff) in enumerate(scenarios, start=1):
        _EXTRA.append(_q(f"{prefix}_x{i}", cat, lvl, prompt, ctx, diff, "Be concise, structured, and audience-aware."))

QUESTION_BANK.extend(_EXTRA)


SKILL_TEST_QUESTIONS = [
    {
        "id": "st_1",
        "prompt": "When giving feedback, what should come first?",
        "options": ["Your emotional reaction", "Specific observed behavior", "A comparison to others", "A written warning"],
        "correct": 1,
    },
    {
        "id": "st_2",
        "prompt": "Best way to open a difficult conversation?",
        "options": ["Accuse them immediately", "Ask permission and state intent", "Cc their manager", "Ignore it"],
        "correct": 1,
    },
    {
        "id": "st_3",
        "prompt": "In executive updates, lead with:",
        "options": ["Every detail", "The headline outcome", "Your weekend plans", "Technical stack"],
        "correct": 1,
    },
    {
        "id": "st_4",
        "prompt": "When two teammates conflict, first step is:",
        "options": ["Pick a side publicly", "Listen and paraphrase both views", "Reassign both", "Escalate to HR immediately"],
        "correct": 1,
    },
    {
        "id": "st_5",
        "prompt": "A strong spoken answer usually has:",
        "options": ["No structure", "Clear opening, body, close", "Only jargon", "Maximum length"],
        "correct": 1,
    },
]


def get_questions_for_level(category: str, level: int) -> list[Question]:
    return [q for q in QUESTION_BANK if q.category == category and q.level == level]


def pick_question(category: str, level: int) -> Question | None:
    used = set(st.session_state.get("used_question_ids", []))
    pool = [q for q in get_questions_for_level(category, level) if q.id not in used]
    if not pool:
        # Reset used for this level/category combo if exhausted
        level_ids = {q.id for q in get_questions_for_level(category, level)}
        st.session_state["used_question_ids"] = [
            uid for uid in used if uid not in level_ids
        ]
        pool = get_questions_for_level(category, level)
    if not pool:
        return None
    question = random.choice(pool)
    st.session_state.setdefault("used_question_ids", []).append(question.id)
    return question
