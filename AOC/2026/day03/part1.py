nfile = open('data.txt', 'r')
datas = nfile.read().split('\n')

total = 0
forest = [data for data in datas]

for i in range(len(forest)):
    for j in range(len(forest[i])):
        if forest[i][j] == '#':
            for k in range(j + 1, len(forest[i])):
                if forest[i][k] == '#':
                    if i + (k - j) < len(forest) and forest[i + (k - j)][j] == '#' and forest[i + (k - j)][k] == '#':
                        total += 1
                        print(f"Found square with corners: ({i},{j}), ({i},{k}), ({i + (k - j)},{j}), ({i + (k - j)},{k})")
print(total)    