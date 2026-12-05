from itertools import product

nfile = open('data.txt', 'r')
datas = nfile.read().split(' ')

actions = []
waves = set()

# Store action
for data in datas:
    action = data.replace(']', '').replace('[', '')
    actions.append(action)

nbbuttons = 3
for i in range(nbbuttons + 1):
    allperm = list(product(actions, repeat=i))
    for perm in allperm:
        sub = 0
        for act in perm:
            if act.isnumeric():
                sub = int(str(sub) + act[0])
            elif act[0] == '*':
                sub *= int(act[1:])
            elif act[0] == '/':
                sub //= int(act[1:])
            elif '->' in act:
                rr = act.split('->') 
                sub = int(str(sub).replace(rr[0], rr[1]))
            elif act == 'oct':
                sub = int(format(sub, 'o'))
            elif act == 'bksp':
                if (len(str(sub)) <= 1):
                    sub = 0
                else:
                    sub = int(str(sub)[:-1])
        waves.add(sub)
    
print(sum(waves))