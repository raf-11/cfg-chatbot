import random
from grammar.rules import GRAMMAR, START_SYMBOL
from core.intent_mapper import detect_intent, detect_topic


# ---------- TREE NODE ----------
class Node:
    def __init__(self, symbol):
        self.symbol = symbol
        self.children = []


def is_non_terminal(symbol):
    return symbol in GRAMMAR


# ---------- ORIGINAL GENERATOR (YOU LOST THIS) ----------
def generate(symbol=START_SYMBOL, derivation_steps=None):
    if derivation_steps is None:
        derivation_steps = []

    node = Node(symbol)

    if not is_non_terminal(symbol):
        return symbol, derivation_steps, node

    production = random.choice(GRAMMAR[symbol])
    derivation_steps.append(f"{symbol} → {' '.join(production)}")

    sentence_parts = []

    for sym in production:
        result, derivation_steps, child_node = generate(sym, derivation_steps)
        node.children.append(child_node)
        sentence_parts.append(result)

    return " ".join(sentence_parts), derivation_steps, node

# ---------- INPUT-BASED GENERATION WITH TREE ----------
def generate_from_input_with_tree(user_input, last_topic=None):

    intent = detect_intent(user_input)
    topic = detect_topic(user_input)

    if last_topic and user_input.lower() in ["view", "show", "check"]:
        topic = last_topic

    derivation_steps = []

    root = Node("S")
    intent_node = Node(intent)

    root.children.append(intent_node)

    rule = random.choice(GRAMMAR[intent])

    derivation_steps.append(f"S → {intent}")
    derivation_steps.append(f"{intent} → {' '.join(rule)}")

    sentence_parts = []

    for token in rule:
        if token == "Topic":
            intent_node.children.append(Node(topic))
            sentence_parts.append(topic)
        else:
            intent_node.children.append(Node(token))
            sentence_parts.append(token)

    sentence = " ".join(sentence_parts)

    return sentence, derivation_steps, root