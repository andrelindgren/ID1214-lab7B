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
S            -> NP_Living_Sg VP_Living_Sg | NP_Living_Pl VP_Living_Pl
S            -> NP_Thing_Sg VP_Thing_Sg | NP_Thing_Pl VP_Thing_Pl

NP           -> NP_Living_Sg | NP_Living_Pl | NP_Thing_Sg | NP_Thing_Pl
NP_Living_Sg -> D_Sg N_Living_Sg
NP_Living_Pl -> D_Pl N_Living_Pl
NP_Thing_Sg  -> D_Sg N_Thing_Sg
NP_Thing_Pl  -> D_Pl N_Thing_Pl

VP_Living_Sg -> V_Sg | V_Obj_Sg NP | Be_Sg AP_Living | V_Sg Adv
VP_Living_Pl -> V_Pl | V_Obj_Pl NP | Be_Pl AP_Living | V_Pl Adv
VP_Thing_Sg  -> Be_Sg AP_Thing
VP_Thing_Pl  -> Be_Pl AP_Thing

D_Sg         -> 'the' | 'a' | 'that'
D_Pl         -> 'the' | 'those'

N_Living_Sg  -> 'girl' | 'dog' | 'boy' | 'goose'
N_Living_Pl  -> 'girls' | 'dogs' | 'boys' | 'geese'
N_Thing_Sg   -> 'house' | 'cracker'
N_Thing_Pl   -> 'houses' | 'crackers'

Be_Sg        -> 'is'
Be_Pl        -> 'are'
V_Sg         -> 'runs' | 'eats'
V_Pl         -> 'run' | 'eat'
V_Obj_Sg     -> 'likes' | 'eats'
V_Obj_Pl     -> 'like' | 'eat'

AP_Living    -> Adj_Living | Adv_Degree Adj_Living
AP_Thing     -> Adj_Thing | Adv_Degree Adj_Thing

Adj_Living   -> 'good' | 'big' | 'happy' | 'fast'
Adj_Thing    -> 'good' | 'big' | 'expensive' | 'red'

Adv          -> 'fast' | 'carefully'
Adv_Degree   -> 'very' | 'too'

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
    result = f"{sentence:<35}{expected:<4}{actual}"
    print(result)

    if parses:
        for tree in parses:
            tree.pretty_print()

    return result


def generate_sentences():
    all_sentences = list(generate(grammar=grammar, depth=20))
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
        ("The girl likes the dogs.", True),
        ("The girls run a girl.", False),
        ("A boy runs that boy.", False),
        ("The girl likes.", False),
        ("The girl runs a house.", False),
        ("The boy is.", False),
        ("The girl eats happy.", False),
        ("That boy runs fast.", True),
        ("That house runs fast.", False),
        ("That goose eats carefully", True),
        ("The house is too expensive.", True),
        ("The girl runs very red. ", False),
        ("The boys are very happy.", True),
        ("A cracker is red.", True),
        ("The dog is very.", False),
        ("Girl runs.", False),


    ]
    print("--------------------------------------------------------")

    print("TEST SENTENCES")
    results = []
    for sentence_bundle in test_sentences:
        results.append(check_sentence(sentence_bundle))
        print("--------------------------------------------------------")

    print(f"{'TEST':<35}{'Exp':<4}Act")
    print("\n".join(results))
    print("--------------------------------------------------------")


    generate_new = True
    if generate_new:

        print("GENERATED SENTENCES")
        generated_sentences = generate_sentences()
        results = []
        for sentence in generated_sentences:
            results.append(check_sentence((sentence, True)))
            print("--------------------------------------------------------")

        print(f"{'GENERATED':<35}{'Exp':<4}Act")
        print("\n".join(results))
        print("--------------------------------------------------------")






