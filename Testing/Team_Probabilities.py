teams = {
    'KKR': 16,
    'RR': 16,
    'SRH': 14,
    'CSK': 12,
    'DC': 12,
    'LSG': 12,
    'RCB': 10,
    'MI': 8,
    'PBKS': 8,
    'GT': 8
}
teams2 = {
    'KKR': 16,
    'RR': 16,
    'SRH': 14,
    'CSK': 12,
    'DC': 12,
    'LSG': 12,
    'RCB': 10,
    'MI': 8,
    'PBKS': 8,
    'GT': 8
}


games = ['CSK', 'GT', 'KKR', 'MI', 'CSK', 'RR', 'RCB', 'DC', 'GT', 'KKR', 'DC', 'LSG', 'RR', 'PBKS', 'SRH', 'GT', 'MI', 'LSG', 'RCB', 'CSK', 'SRH', 'PBKS', 'RR', 'KKR']

# print(teams)

num = [[0, 1], [1, 0]]
keys = []
teams_results = []


for num1 in num:
    for num2 in num:
        for num3 in num:
            for num4 in num:
                for num5 in num:
                    for num6 in num:
                        for num7 in num:
                            for num8 in num:
                                for num9 in num:
                                    for num10 in num:
                                        for num11 in num:
                                            for num12 in num:
                                                keys.append(num1 + num2 + num3 + num4 + num5 + num6 + num7 + num8 + num9 + num10 + num11 + num12)
                                                for i, element in enumerate(keys[len(keys)-1]):
                                                    if element == 1:
                                                        teams[games[i]] = teams[games[i]] + 2
                                                for i, element in enumerate(teams2.keys()):
                                                    teams_results.append({
                                                        element: teams[element]
                                                    })
                                                    teams[element] = list(teams2.values())[i]


teams_result_sorted = {}
teams_final_sort = []
for i, teams_result in enumerate(teams_results):
    teams_result_sorted[str(list(teams_result.keys())[0])] = teams_result[str(list(teams_result.keys())[0])]
    if (i+1)%10 == 0:
        teams_final_sort.append(teams_result_sorted)
        teams_result_sorted = {}


def arrange_dict_descending(test_dict):
    res = {key: val for key, val in sorted(test_dict.items(), key = lambda ele: ele[1], reverse = True)}
    return res


def Repeat(x):
    _size = len(x)
    repeated = []
    for i in range(_size):
        k = i + 1
        for j in range(k, _size):
            if x[i] == x[j] and x[i] not in repeated:
                repeated.append(x[i])
    return repeated


for i, item in enumerate(teams_final_sort):
    teams_final_sort[i] = arrange_dict_descending(item)


def calculate_probability(senario):
    duplicates = Repeat(list(senario.values()))
    multiples = {}
    probability = 1

    for element in duplicates:
        multiples[element] = 0

    for value in list(senario.values()):
        if duplicates.__contains__(value):
            multiples[value] += 1
    if multiples.get(14) != None:
        probability = 1/multiples.get(14)

    return probability

count = 0
for senario in teams_final_sort:
    if senario['RCB'] == 14 and (list(senario.values())[2] == 14 or list(senario.values())[3] == 14):
        print(senario)
        count += 1
print(count)
print(len(teams_final_sort))