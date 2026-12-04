nfile = open('data.txt', 'r')
datas = nfile.read().split('\n')

total = 0
def min_period(word):
    for period in range(1, len(word) + 1):
        letters = {}
        for index, char in enumerate(word):
            if char == '?':
                continue
            slot = index % period
            if slot in letters and letters[slot] != char:
                break
            letters[slot] = char
        else:
            return period

for data in datas:
    r = min_period(data)
    print('Le mot:', data, r)
    total += r
print(total)    