# Analysis
This program takes a text sentences as input and (with very limited vocabulary and grammatical rules) determines if the 
sentence has correct grammar.

The program can also generate new sentences by following these rules.

It does this by only accepting sentences that can follow all rules and create a complete parse tree.


The grammar we implemented was Nouns, Verbs, Determinants, Adjectives, Adverbs.
This was split up into singular and plural.
The "be" verbs, "is" and "are", were placed in in its own class.
This was further split up into "Living" and "Things" nouns in order to avoid for example nonsense like "A house eats".
Verbs were split up into of they needed an object or not.
Additionally, adjectives and adverbs got some simple rules to where they where allowed to be placed.

It was noticed quickly that it is impossible to create rules that covers everything because the combination of which nouns
can use which verbs and adjectives requires context knowledge about the words themselves and would need extremely many rules.

---
# Task 1-3: Implementation
See code

# Task 4: Constraints
WE split the nouns up into ```N_Living``` and ```N_Thing```. 

We also made it so things cannot use verbs except for is/are. I call is/are for ```Be_Sg``` and ```Be_Pl```.

To handle plurality we divided sentences up into either bing singular or plural. For example:

```N_Living_Sg  -> 'girl'``` 

```N_Living_Pl  -> 'girls'```

# Task 5: Extension
We added adjectives and adverbs (with degree as well) so that one can write 

```That goose eats carefully.```

```The house is too expensive.```

We also added which verbs were allowed by if it needs an object or not. So 
```The girl runs a house.``` is rejected but ```The girl runs.``` is accepted.

---

# Task 6: Results
```
TEST                               Exp Act
The girl likes the dog.            A   A
A boy likes that house.            A   A
The crackers are good.             A   A
The girl eats.                     A   A
The dog runs.                      A   A
Those boys run fast.               A   A
The house is big.                  A   A
The dog is happy.                  A   A
The crackers run.                  -   -
The house likes the girl.          -   -
The house is happy.                -   -
A boys are happy.                  -   -
A goose is happy.                  A   A
Those geese is happy.              -   -
Those geese are happy.             A   A
The girls is happy.                -   -
The girls are happy.               A   A
The girl likes the dogs.           A   A
The girls run a girl.              -   -
A boy runs that boy.               -   -
The girl likes.                    -   -
The girl runs a house.             -   -
The boy is.                        -   -
The girl eats happy.               -   -
That boy runs fast.                A   A
That house runs fast.              -   -
That goose eats carefully          A   A
The house is too expensive.        A   A
The girl runs very red.            -   -
The boys are very happy.           A   A
A cracker is red.                  A   A
The dog is very.                   -   -
Girl runs.                         -   -

                              Exp Act
The house is too expensive.        A   A
                              S                                 
           ___________________|________                          
          |                       VP_Thing_Sg                   
          |                    ________|_________                
     NP_Thing_Sg              |               AP_Thing          
  ________|__________         |         _________|_________      
D_Sg             N_Thing_Sg Be_Sg  Adv_Degree          Adj_Thing
 |                   |        |        |                   |     
the                house      is      too              expensive

```
```
GENERATED                          
A dog likes those crackers.        
The boy is very happy.             
A goose is too happy.              
That goose eats that boy.          
A boy likes those geese.           
The dog likes the girls.          
A boy likes the cracker.          
That goose likes those geese.      
The goose eats a house.            
Those geese like the house.        
```

# Questions
1. Parsing only needs to check that the sentence is following the rules. Generation can be bit more tricky because it is using the rules to generate sentences and it could go on recursively forever if the rules allow it. 
2. As a tree that gets broken up into branches which gets further broken up into branches until the leafs are the actual words.
3. Essentially, if there isn't a rule that covers the sentence then it will be invalid.
    * "The house is happy." is invalid because happy is only in ```Adj_living``` and not in ```Adj_Thing``` and house is a thing.
    * "A boys are happy." is invalid becasue "a" is determinant for a singular ```D_Sg``` but boys is a plural noun ```N_Living_Pl ``` and they have no rule together.
4. Right now it can only handle the words we have inserted. So any new words wouldnt work. But even using the words available it cannot handle if they are used in a another way then specified. For example "The happy girl runs." doesnt work because our grammar doesnt allow adjectives before nouns, only after is/are.
