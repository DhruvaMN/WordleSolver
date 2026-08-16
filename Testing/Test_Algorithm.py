import Test_ListOfWords
import math
'''
From this Algorithm, user can extract the following data:
—> Total information present in any word given in the list_of_words
—> Sorted dictionary of the words present in the list_of_words which contains the word and its information
—> The word list obtained from the previous level of searching by giving the conditions and the word list
'''

list_of_words = Test_ListOfWords.list_of_words
colours = ['Gray', 'Yellow', 'Green']
list_of_words_info = {}
updated_list = []

loading_count = 0
no_update = False


def dmn_factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact


def get_letter_freq(rep_letter, word):
    count = 1
    for letter in list(word):
        if letter == rep_letter:
            count += 1
    return count


def get_number_repeated(word):
    word_array = list(word)
    count = 0
    output = 0
    for letter in word_array:
        for letter2 in word_array:
            if letter2 == letter:
                count += 1
        if count > 1:
            output += 1
        count = 0
    if output > 0:
        return output
    elif output == 0:
        return 1


def consider_duplicates(word):
    repeated = False
    output = ''
    for index1, letter in enumerate(word):
        for index2, other_letter in enumerate(word):
            if letter == other_letter and index2 > index1:
                repeated = True
        if repeated is True:
            output += ' '
            repeated = False
        else:
            output += letter
    return output


def give_fav_outcomes(letters_correct_present, letters_wrong_position, letters_not_present, total_words):
    global no_update
    updated1 = []
    updated2 = []
    updated3 = []

    flag1 = False
    no_update = False

    for word in total_words:
        for letter in list(letters_correct_present.keys()):
            if word[letters_correct_present.get(letter)] != letter:
                flag1 = True
        if flag1 is False:
            updated1.append(word)
        else:
            flag1 = False
    for word in updated1:
        for letter in list(letters_wrong_position.keys()):
            if word.__contains__(letter) is False or word[letters_wrong_position[letter]] == letter:
                flag1 = True
        if flag1 is False:
            updated2.append(word)
        else:
            flag1 = False
    for word in updated2:
        for letter in list(letters_not_present.keys()):
            if word[letters_not_present[letter]] == letter:
                flag1 = True
            elif word.__contains__(letter) and letters_wrong_position.__contains__(letter) is False and letters_correct_present.__contains__(letter) is False:
                flag1 = True

        if flag1 is False:
            updated3.append(word)
            # updated_list.append(word)
        else:
            flag1 = False
    return updated3


def calculate_info(updated_array):
    probability = len(updated_array)/len(list_of_words)
    if probability != 0:
        E = probability * math.log((1/probability), 2)
        # E = 1 - probability
    else:
        E = 0
    return E


def get_word_info(word):
    word = consider_duplicates(word)
    letters_correct_present = {}
    letters_wrong_position = {}
    letters_not_present = {}
    information = 0
    permutation_number = 0
    for letter1 in colours:
        for letter2 in colours:
            for letter3 in colours:
                for letter4 in colours:
                    for letter5 in colours:
                        permutation_number += 1

                        if letter1 == 'Green':
                            letters_correct_present[word[0]] = 0
                        elif letter1 == 'Gray':
                            letters_not_present[word[0]] = 0
                        elif letter1 == 'Yellow':
                            letters_wrong_position[word[0]] = 0

                        if letter2 == 'Green':
                            letters_correct_present[word[1]] = 1
                        elif letter2 == 'Gray':
                            letters_not_present[word[1]] = 1
                        elif letter2 == 'Yellow':
                            letters_wrong_position[word[1]] = 1

                        if letter3 == 'Green':
                            letters_correct_present[word[2]] = 2
                        elif letter3 == 'Gray':
                            letters_not_present[word[2]] = 2
                        elif letter3 == 'Yellow':
                            letters_wrong_position[word[2]] = 2

                        if letter4 == 'Green':
                            letters_correct_present[word[3]] = 3
                        elif letter4 == 'Gray':
                            letters_not_present[word[3]] = 3
                        elif letter4 == 'Yellow':
                            letters_wrong_position[word[3]] = 3

                        if letter5 == 'Green':
                            letters_correct_present[word[4]] = 4
                        elif letter5 == 'Gray':
                            letters_not_present[word[4]] = 4
                        elif letter5 == 'Yellow':
                            letters_wrong_position[word[4]] = 4

                        information += calculate_info(give_fav_outcomes(letters_correct_present=letters_correct_present,
                                                        letters_wrong_position=letters_wrong_position,
                                                        letters_not_present=letters_not_present, total_words=list_of_words))
                        letters_not_present = {}
                        letters_wrong_position = {}
                        letters_correct_present = {}
    return information


def sort_the_info_dict(to_be_sorted):
    sorted_dict = {}
    sorted_numbers_tuples = sorted(to_be_sorted.items(), key=lambda kv: (kv[1], kv[0]))
    sorted_numbers_tuples.reverse()
    for sorted_tuple in sorted_numbers_tuples:
        sorted_dict[sorted_tuple[0]] = sorted_tuple[1]
    return sorted_dict


def get_everything():
    global list_of_words_info
    list_of_words_info = {}
    count = 0
    for word in list_of_words:
        count += 1
        list_of_words_info[word] = get_word_info(word)
        # print(word)

    list_of_words_info_sorted = sort_the_info_dict(list_of_words_info)
    return list_of_words_info_sorted


'''
{'VISIT': 6.577819531114783, 'WHICH': 4.5, 'WORRY': 4.389097655573916, 'WORST': 3.75, 'WHITE': 3.75, 'WHILE': 3.75, 'YOUTH': 3.625, 'WORTH': 3.625, 'WORSE': 3.625, 'VITAL': 3.2806390622295662, 'WOULD': 3.25, 'VALUE': 3.25, 'VIRUS': 3.0306390622295662, 'VIDEO': 2.8522170014624826, 'YOUNG': 2.6493974703476995, 'VOICE': 2.6084585933443494}
{'VISIT': 21.125, 'WORST': 13.0, 'WHITE': 13.0, 'WHILE': 13.0, 'WHICH': 12.5, 'YOUTH': 12.0, 'WORTH': 12.0, 'WORSE': 12.0, 'WORRY': 11.5, 'WOULD': 10.0, 'VITAL': 10.0, 'VALUE': 10.0, 'VIRUS': 8.0, 'VIDEO': 8.0, 'YOUNG': 7.0, 'VOICE': 7.0}
'''