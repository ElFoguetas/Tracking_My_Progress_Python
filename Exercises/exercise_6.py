""" Complete the solution so that it splits the string into strings of two characters in a list/array (depending on the language you use). 
If the string contains an odd number of characters then it should replace the missing second character of the final pair with an underscore ('_'). """

def solution(s):
    final_list = []
    string_list = list(s)
    pair = "" # If a string is empty its consider false
    if len(string_list) % 2 == 0:
        for letter in string_list:
            pair += letter
            if len(pair) == 2:
                final_list.append(pair)
                pair = ""
    else:
        for letter in string_list:
            pair += letter
            if len(pair) == 2:
                final_list.append(pair)
                pair = ""
        if pair: # If pair has at least one string so its not empty I add the underscore
            final_list.append(pair + "_")
    return final_list
        

print(solution("asdfadsf"))
print(solution("asdfads"))