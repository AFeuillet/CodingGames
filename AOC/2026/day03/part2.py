nfile = open('data.txt', 'r')
datas = nfile.read().split('\n')


total = 0
forest = [data for data in datas]
Ha, La = len(forest), len(forest[0])
for i in range(Ha):
    for j in range(La):
        if forest[i][j] == '#':
            for bb in range(i, Ha):
                for k in range(j + 1, La):
                    if forest[bb][k] == '#':
                        chgHa = bb - i
                        chgLa = k - j
                        if bb + chgLa < Ha and k - chgHa >= 0 and forest[bb + chgLa][k - chgHa] == '#':
                            if i + chgLa < Ha and j - chgHa >= 0 and forest[i + chgLa][j - chgHa] == '#':
                                total += 1
                                print(f"Found square with corners: ({i},{j}), ({bb},{k}), ({i + chgLa},{j - chgHa}), ({bb + chgLa},{k - chgHa})")
print(total)    