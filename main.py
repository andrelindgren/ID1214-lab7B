import random
import nltk
from nltk import CFG
from nltk.parse import ChartParser
from nltk.parse.generate import generate


"""
##########################
Word list
##########################
The girl likes the dog.
A boy likes that house.
The crackers are good.
The girl eats.
The dog runs.
Those boys run fast.
The house is big.
The dog is happy.


The crackers run.
The house likes the girl.
The house is happy.

#########################
the a
that those

girl dog house
boy boys
crackers 

is are
run runs
likes eats

fast big happy good

"""

"""
##########################
Original grammar
##########################

S   -> NP VP
NP  -> D N
VP  -> V | V NP | V Adj
D   -> 'the' | 'a' | 'that' | 'those'
N   -> 'girl' | 'dog' | 'house' | 'boy' | 'boys' | 'crackers'
V   -> 'is' | 'are' | 'run' | 'runs' | 'likes' | 'eats'
Adj -> 'good' | 'big' | 'happy' | 'fast'
"""


grammar = CFG.fromstring("""
S   -> NP VP
NP  -> D N
VP  -> V | V NP | V Adj
D   -> 'the' | 'a' | 'that' | 'those'
N   -> 'girl' | 'dog' | 'house' | 'boy' | 'boys' | 'crackers'
V   -> 'is' | 'are' | 'run' | 'runs' | 'likes' | 'eats'
Adj -> 'good' | 'big' | 'happy' | 'fast'

""")

parser = ChartParser(grammar)


def check_sentence(sentence_bundle):
    sentence, is_correct = sentence_bundle
    tokens = sentence.lower().replace(".", "").split()

    if is_correct:
        expected = "Accepted"
    else:
        expected = "Rejected"

    parses = list(parser.parse(tokens))
    if parses:
        actual = "Accepted"
    else:
        actual = "Rejected"

    print(f"{'':<30}{'Expected':<10}Actual")
    result = f"{sentence:<30}{expected:<10}{actual}"
    print(result)

    if parses:
        for tree in parses:
            tree.pretty_print()

    return result


def generate_sentences():
    all_sentences = list(generate(grammar=grammar, depth=10))
    random_sentences = random.sample(all_sentences, 10)
    formatted_sentences = []
    for s in random_sentences:
        formatted_sentences.append(" ".join(s).capitalize() + ".")
    return formatted_sentences


if __name__ == '__main__':


    # sentence, expected result
    test_sentences = [
        ("The girl likes the dog.", True),
        ("A boy likes that house.", True),
        ("The crackers are good.", True),
        ("The girl eats.", True),
        ("The dog runs.", True),
        ("Those boys run fast.", True),
        ("The house is big.", True),
        ("The dog is happy.", True),
        ("The crackers run.", False),
        ("The house likes the girl.", False),
        ("The house is happy.", False),

    ]
    print("--------------------------------------------------------")

    print("TEST SENTENCES")
    results = []
    for sentence_bundle in test_sentences:
        results.append(check_sentence(sentence_bundle))
        print("--------------------------------------------------------")

    print(f"{'TEST':<30}{'Expected':<10}Actual")
    print("\n".join(results))
    print("--------------------------------------------------------")


    generate_new = False
    if generate_new:

        print("GENERATED SENTENCES")
        generated_sentences = generate_sentences()
        results = []
        for sentence in generated_sentences:
            results.append(check_sentence((sentence, True)))
            print("--------------------------------------------------------")

        print(f"{'GENERATED':<30}{'Expected':<10}Actual")
        print("\n".join(results))
        print("--------------------------------------------------------")






