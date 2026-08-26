from typing import TypedDict


class QuestionSeed(TypedDict):
    category: str
    exercise_type: str
    prompt: str
    options: list[str]
    correct_answer: str
    explanation: str
    example: str


QUESTION_DATA: list[QuestionSeed] = [
    {
        "category": "Idioms",
        "exercise_type": "choose_meaning",
        "prompt": (
            "Every time the team met a target, management moved the goalposts. "
            "What does 'moved the goalposts' mean?"
        ),
        "options": [
            "Changed the rules or expectations after something had begun",
            "Made the original objective easier to achieve",
            "Delayed the project until more resources were available",
            "Divided one large target into several smaller ones",
        ],
        "correct_answer": (
            "Changed the rules or expectations after something had begun"
        ),
        "explanation": (
            "To move the goalposts means to unfairly change the conditions or "
            "expectations during a process."
        ),
        "example": (
            "The client moved the goalposts by requesting three extra features "
            "after approving the original specification."
        ),
    },
    {
        "category": "Idioms",
        "exercise_type": "contextual_use",
        "prompt": (
            "The early sales figures look encouraging, but they are based on a "
            "very small sample, so you should ___."
        ),
        "options": [
            "take them with a pinch of salt",
            "throw caution to the wind",
            "get them off your chest",
            "keep them under your hat",
        ],
        "correct_answer": "take them with a pinch of salt",
        "explanation": (
            "To take something with a pinch of salt means not to accept it as "
            "completely accurate or reliable."
        ),
        "example": (
            "Take online rumours with a pinch of salt until an official source "
            "confirms them."
        ),
    },
    {
        "category": "Idioms",
        "exercise_type": "gap_fill",
        "prompt": (
            "When the funding application was rejected, the organisers found "
            "themselves back to square ___."
        ),
        "options": ["one", "zero", "first", "start"],
        "correct_answer": "one",
        "explanation": (
            "To be back to square one means to return to the beginning after an "
            "attempt has failed."
        ),
        "example": (
            "The prototype failed its safety test, leaving the engineers back "
            "at square one."
        ),
    },
    {
        "category": "Phrasal verbs",
        "exercise_type": "contextual_use",
        "prompt": (
            "The two departments met to ___ the remaining differences before "
            "the product launch."
        ),
        "options": ["iron out", "bring up", "fall through", "turn down"],
        "correct_answer": "iron out",
        "explanation": (
            "To iron out a problem means to resolve its remaining difficulties "
            "through discussion or careful work."
        ),
        "example": (
            "We need one final meeting to iron out the details of the agreement."
        ),
    },
    {
        "category": "Phrasal verbs",
        "exercise_type": "gap_fill",
        "prompt": (
            "The company intends to ___ outdated equipment over the next "
            "eighteen months."
        ),
        "options": ["phase out", "carry over", "draw up", "set aside"],
        "correct_answer": "phase out",
        "explanation": (
            "To phase something out means to withdraw or discontinue it "
            "gradually."
        ),
        "example": (
            "The manufacturer will phase out the older model rather than stop "
            "production immediately."
        ),
    },
    {
        "category": "Phrasal verbs",
        "exercise_type": "contextual_use",
        "prompt": (
            "After reviewing the logs, the engineer was able to ___ the exact "
            "cause of the failure."
        ),
        "options": ["home in on", "brush up on", "stand in for", "come down with"],
        "correct_answer": "home in on",
        "explanation": (
            "To home in on something means to direct your attention towards a "
            "specific target or cause."
        ),
        "example": (
            "The investigation homed in on a configuration change made that "
            "morning."
        ),
    },
    {
        "category": "Advanced vocabulary",
        "exercise_type": "gap_fill",
        "prompt": (
            "Because several results still needed verification, the researchers "
            "described their conclusion as ___."
        ),
        "options": ["tentative", "inevitable", "redundant", "impartial"],
        "correct_answer": "tentative",
        "explanation": (
            "A tentative conclusion is provisional and may change when more "
            "evidence becomes available."
        ),
        "example": (
            "The committee reached a tentative agreement, subject to legal "
            "review."
        ),
    },
    {
        "category": "Advanced vocabulary",
        "exercise_type": "choose_meaning",
        "prompt": (
            "The director's response was deliberately ambiguous. What does "
            "'ambiguous' mean here?"
        ),
        "options": [
            "Open to more than one interpretation",
            "Supported by extensive evidence",
            "Expressed with unnecessary emotion",
            "Unrelated to the original question",
        ],
        "correct_answer": "Open to more than one interpretation",
        "explanation": (
            "Something ambiguous is unclear because it can be understood in "
            "more than one way."
        ),
        "example": (
            "The ambiguous wording allowed both sides to claim that they were "
            "correct."
        ),
    },
    {
        "category": "Advanced vocabulary",
        "exercise_type": "gap_fill",
        "prompt": (
            "The prosecution presented such ___ evidence that the earlier "
            "explanation became difficult to accept."
        ),
        "options": ["compelling", "arbitrary", "negligible", "sporadic"],
        "correct_answer": "compelling",
        "explanation": (
            "Compelling evidence is highly convincing and creates a strong "
            "reason to believe something."
        ),
        "example": (
            "She made a compelling case for investing in staff training."
        ),
    },
    {
        "category": "Grammar",
        "exercise_type": "gap_fill",
        "prompt": "Rarely ___ such a carefully supported proposal.",
        "options": ["have I seen", "I have seen", "did I saw", "I saw"],
        "correct_answer": "have I seen",
        "explanation": (
            "When a restrictive adverb such as 'rarely' begins a sentence, "
            "subject–auxiliary inversion is required."
        ),
        "example": "Seldom have we encountered such a complex technical issue.",
    },
    {
        "category": "Grammar",
        "exercise_type": "gap_fill",
        "prompt": (
            "Had the supplier warned us earlier, we ___ alternative arrangements."
        ),
        "options": [
            "could have made",
            "could make",
            "will have made",
            "had made",
        ],
        "correct_answer": "could have made",
        "explanation": (
            "'Had the supplier warned us' is an inverted third conditional. "
            "The result therefore uses 'could have' plus a past participle."
        ),
        "example": (
            "Had I known about the delay, I would have chosen a different route."
        ),
    },
    {
        "category": "Grammar",
        "exercise_type": "gap_fill",
        "prompt": (
            "It was the unexpected maintenance cost ___ the board reject the plan."
        ),
        "options": ["that made", "what made", "which it made", "who made"],
        "correct_answer": "that made",
        "explanation": (
            "This is a cleft sentence: 'It was' places emphasis on the cause, "
            "followed by 'that' and the rest of the clause."
        ),
        "example": (
            "It was the final interview that convinced her to accept the role."
        ),
    },
]