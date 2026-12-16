import re

def count_smileys(arr):
    count_smile = 0
    for smile in arr:
        if re.search(r"[:;][-~]?[)D]", smile): # with RE I can use Regex in python so is easier to find the smiling face, with search I found any coincidence an with ? I am telling that it can be include but its not mandatory
            count_smile += 1
    return count_smile #the number of valid smiley faces in array/list

print(count_smileys([':)', ';(', ';}', ':-D']))