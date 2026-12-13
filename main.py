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
S       -> NP_Sg VP_Sg | NP_Pl VP_Pl

NP      -> NP_Sg | Np_Pl
NP_Sg   -> D_Sg N_Sg
NP_Pl   -> D_Pl N_Pl

VP_Sg   -> V_Sg | V_Sg NP | V_Sg Adj
VP_Pl   -> V_Pl | V_Pl NP | V_Pl Adj

D_Sg    -> 'the' | 'a' | 'that'
D_Pl    -> 'the' | 'those'
N_Sg    -> 'girl' | 'dog' | 'house' | 'boy' | 'cracker' | 'goose'
N_Pl    -> 'girls' | 'dogs' | 'houses' | 'boys' | 'crackers' | 'geese'
V_Sg    -> 'is' | 'runs' | 'likes' | 'eats'
V_Pl    -> 'are' | 'run' | 'like' | 'eat'
Adj     -> 'good' | 'big' | 'happy' | 'fast'

""")

parser = ChartParser(grammar)


def check_sentence(sentence_bundle):
    sentence, is_correct = sentence_bundle
    tokens = sentence.lower().replace(".", "").split()

    if is_correct:
        expected = "A"
    else:
        expected = "-"

    parses = list(parser.parse(tokens))
    if parses:
        actual = "A"
    else:
        actual = "-"

    print(f"{'':<30}{'Exp':<4}Act")
    result = f"{sentence:<30}{expected:<4}{actual}"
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
        ("A boys are happy.", False),
        ("A goose is happy.", True),
        ("Those geese is happy.", False),
        ("Those geese are happy.", True),
        ("The girls is happy.", False),
        ("The girls are happy.", True),


    ]
    print("--------------------------------------------------------")

    print("TEST SENTENCES")
    results = []
    for sentence_bundle in test_sentences:
        results.append(check_sentence(sentence_bundle))
        print("--------------------------------------------------------")

    print(f"{'TEST':<30}{'Exp':<4}Act")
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

        print(f"{'GENERATED':<30}{'Exp':<4}Act")
        print("\n".join(results))
        print("--------------------------------------------------------")






