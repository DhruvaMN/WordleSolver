import Test_ListOfWords
import Test_Algorithm as alg

list_of_words = Test_ListOfWords.list_of_words
AI_generated_base_list = list(alg.get_everything().keys())
keyword = ''
attempt = 1
colour_code = {
    'green': 106,
    'yellow': 226,
    'gray': 242
}
output = ''
brilliance_factor = 0

letters_correct_present = {}
letters_wrong_position = {}
letters_not_present = {}
iteration_count = 0


def remove_items(test_list, item):
    res = [i for i in test_list if i != item]
    return res


def colors_text(colour, text):
    num1 = str(colour_code[colour])
    return f"\033[38;5;{num1}m{text}\033[0;0m"


# for key in AI_generated_base_list:
#     iteration_count += 1
brilliance_factor = 0
for every_word in list_of_words:
    keyword = every_word
    attempt = 1
    alg.list_of_words = list_of_words
    letters_correct_present = {}
    letters_wrong_position = {}
    letters_not_present = {}
    while attempt <= 6:
        output = ''
        coloured = ''
        AI_generated_list = list(alg.get_everything().keys())
        if attempt == 1:
            key = AI_generated_list[0]
            word = key
        else:
            word = AI_generated_list[0]
        attempt += 1

        for index, letter in enumerate(word):
            if letter == keyword[index]:
                coloured += colors_text('green', letter)
                letters_correct_present[letter] = index
            elif keyword.__contains__(letter):
                coloured += colors_text('yellow', letter)
                letters_wrong_position[letter] = index
            else:
                coloured += colors_text('gray', letter)
                letters_not_present[letter] = index

        updated = alg.give_fav_outcomes(letters_correct_present=letters_correct_present,
                                        letters_not_present=letters_not_present,
                                        letters_wrong_position=letters_wrong_position, total_words=alg.list_of_words)

        alg.list_of_words = updated
        # print(coloured)
        if word == keyword:
            # print('YAY!')
            # print()
            brilliance_factor += attempt - 1
            break
print(f'{iteration_count+1}) WORD: {AI_generated_list[0]}\nBRILLIANCE FACTOR: {brilliance_factor/16}\n')