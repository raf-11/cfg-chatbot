'''from core.generator import generate

sentence, steps, tree = generate()

print("Sentence:", sentence)
print("\nDerivation:")
for step in steps:
    print(step)
'''
from core.generator import generate
from visualization.tree import generate_tree

sentence, steps, tree = generate()

graph = generate_tree(tree)
graph.render("parse_tree", view=True)