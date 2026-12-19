""" Write a function that takes in a string of one or more words, 
and returns the same string, but with all words that have five or more letters reversed (just like the name of this kata). 
Strings passed in will consist of only letters and spaces. Words will be separated by exactly one space. 
There will be no leading or trailing spaces. """

def spin_words(sentence):
    word = ""
    early_sentence = []
    new_sentence = []
    
    for letter in sentence:
        word += letter
        if letter == " ":
            early_sentence.append(word.strip())
            word = ""
    if word:
        early_sentence.append(word.strip())
        
    for words in early_sentence:
        if len(words) >= 5:
            new_sentence.append(words[::-1])
        else:
            new_sentence.append(words)
            
    return " ".join(new_sentence)

print(spin_words("Hola Como Estas"))

# Explanation: I create a word variable to help me save every word from the sentence to a list named early_sentence
# then a run every letter from the sentence and if a detect an space I make an append to the early_sentence and restart word variable
# The I make sure if word if empty if not I make another append so I dont lose any word
# then in a for an if else statement i need to see if an element from the list has more than 5 letters
# if an item has more i append the element but in reverse if not a just append the element