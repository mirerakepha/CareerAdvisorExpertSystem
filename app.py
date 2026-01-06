import streamlit as st

# --- Paste KnowledgeBase, Rule, InferenceEngine classes here ---
# (COPY exactly from your notebook)

class KnowledgeBase:
    def __init__(self):
        self.facts = {}
    
    def add_fact(self, fact, value=True):
        self.facts[fact] = value
    
    def has_fact(self, fact):
        return self.facts.get(fact, False)

class Rule:
    def __init__(self, conditions, conclusion, priority=1):
        self.conditions = conditions      # list of facts
        self.conclusion = conclusion      # career
        self.priority = priority
    
    def is_applicable(self, kb):
        return all(kb.has_fact(cond) for cond in self.conditions)

class InferenceEngine:
    def __init__(self, rules):
        self.rules = rules

    def forward_chaining(self, kb):
        applicable_rules = []

        for rule in self.rules:
            if rule.is_applicable(kb):
                applicable_rules.append(rule)

        if not applicable_rules:
            return None

        # Conflict resolution: highest priority, then most conditions
        applicable_rules.sort(
            key=lambda r: (r.priority, len(r.conditions)),
            reverse=True
        )

        return applicable_rules[0].conclusion

    def backward_chaining(self, kb, goal):
        for rule in self.rules:
            if rule.conclusion == goal:
                if rule.is_applicable(kb):
                    return True
        return False
        

st.title("🧠 Career Advisor Expert System")

facts = {}

questions = {
    "likes_math": "I like Mathematics",
    "likes_programming": "I like Programming",
    "likes_data": "I like Data Analysis",
    "likes_security": "I like Cybersecurity",
    "likes_electronics": "I like Electronics",
    "likes_hardware": "I like Hardware",
    "likes_creativity": "I am Creative",
    "likes_design": "I like Design",
    "likes_helping_people": "I like Helping People",
    "likes_teaching": "I like Teaching",
    "likes_biology": "I like Biology",
    "likes_business": "I like Business",
    "likes_leadership": "I like Leadership",
    "likes_law": "I like Law",
    "likes_argument": "I enjoy Debating"
}

kb = KnowledgeBase()

for fact, label in questions.items():
    if st.checkbox(label):
        kb.add_fact(fact)

if st.button("Get Career Recommendation"):
    engine = InferenceEngine(rules)
    career = engine.forward_chaining(kb)
    st.success(f"Recommended Career: {career}")


st.title("🧠 Career Advisor Expert System")

facts = {}

questions = {
    "likes_math": "I like Mathematics",
    "likes_programming": "I like Programming",
    "likes_data": "I like Data Analysis",
    "likes_security": "I like Cybersecurity",
    "likes_electronics": "I like Electronics",
    "likes_hardware": "I like Hardware",
    "likes_creativity": "I am Creative",
    "likes_design": "I like Design",
    "likes_helping_people": "I like Helping People",
    "likes_teaching": "I like Teaching",
    "likes_biology": "I like Biology",
    "likes_business": "I like Business",
    "likes_leadership": "I like Leadership",
    "likes_law": "I like Law",
    "likes_argument": "I enjoy Debating"
}

kb = KnowledgeBase()

for fact, label in questions.items():
    if st.checkbox(label):
        kb.add_fact(fact)

if st.button("Get Career Recommendation"):
    engine = InferenceEngine(rules)
    career = engine.forward_chaining(kb)
    st.success(f"Recommended Career: {career}")
