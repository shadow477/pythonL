alphabets = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.lower()
numPick = '1234567890'

string_input = input('Enter a string: ').lower()

input_lenght = len(string_input)

string_output = ''



for i in range(input_lenght):
    character = string_input[i]
    location_character = alphabets.find(character)
    newlocatton  = location_character + 3
    string_output = string_output+ alphabets[newlocatton]
    


print(string_output)
    
    


