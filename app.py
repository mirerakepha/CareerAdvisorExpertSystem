import streamlit as st

# =========================
# KNOWLEDGE BASE
# =========================
class KnowledgeBase:
    def __init__(self):
        self.facts = {}

    def add_fact(self, fact):
        self.facts[fact] = True

    def has_fact(self, fact):
        return self.facts.get(fact, False)


# =========================
# RULE
# =========================
class Rule:
    def __init__(self, conditions, conclusion, priority=1):
        self.conditions = conditions
        self.conclusion = conclusion
        self.priority = priority

    def is_applicable(self, kb):
        return all(kb.has_fact(cond) for cond in self.conditions)


# =========================
# INFERENCE ENGINE
# =========================
class InferenceEngine:
    def __init__(self, rules):
        self.rules = rules

    def forward_chaining(self, kb):
        applicable = []

        for rule in self.rules:
            if rule.is_applicable(kb):
                applicable.append(rule)

        if not applicable:
            return "No suitable career found"

        applicable.sort(
            key=lambda r: (r.priority, len(r.conditions)),
            reverse=True
        )

        return applicable[0].conclusion


# =========================
# RULE BASE
# =========================
rules = [
    Rule(["likes_math", "likes_programming"], "Software Engineer", 3),
    Rule(["likes_math", "likes_data"], "Data Scientist", 3),
    Rule(["likes_security", "likes_programming"], "Cybersecurity Analyst", 3),
    Rule(["likes_electronics", "likes_hardware"], "Embedded Systems Engineer", 3),
    Rule(["likes_helping_people", "likes_biology"], "Doctor", 3),
    Rule(["likes_teaching", "likes_helping_people"], "Teacher", 2),
    Rule(["likes_creativity", "likes_design"], "Graphic Designer", 2),
    Rule(["likes_business", "likes_leadership"], "Business Manager", 2),
    Rule(["likes_law", "likes_argument"], "Lawyer", 2),
    Rule(["likes_creativity", "likes_writing"], "Content Writer", 1),
]


# =========================
# STREAMLIT UI
# =========================
st.title("Career Advisor Expert System")
st.write("Select the options that describe you:")

questions = {
    "likes_math": "I like Mathematics",
    "likes_programming": "I like Programming",
    "likes_data": "I like Data Analysis",
    "likes_security": "I like Cybersecurity",
    "likes_electronics": "I like Electronics",
    "likes_hardware": "I like Hardware",
    "likes_helping_people": "I like Helping People",
    "likes_biology": "I like Biology",
    "likes_teaching": "I like Teaching",
    "likes_creativity": "I am Creative",
    "likes_design": "I like Design",
    "likes_business": "I like Business",
    "likes_leadership": "I like Leadership",
    "likes_law": "I like Law",
    "likes_argument": "I enjoy Debating",
    "likes_writing": "I like Writing",
}

kb = KnowledgeBase()

for fact, label in questions.items():
    if st.checkbox(label, key=fact):  
        kb.add_fact(fact)

if st.button("Get Career Recommendation"):
    engine = InferenceEngine(rules)
    career = engine.forward_chaining(kb)
    st.success(f"Recommended Career: {career}")
