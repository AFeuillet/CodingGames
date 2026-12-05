nfile = open('data.txt', 'r')
datas = nfile.read().split(' ')

actions = []
def convertmw(act, sub):
    subinit = sub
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
    if sub > 9999:
        return subinit
    return sub

for data in datas:
    action = data.replace(']', '').replace('[', '')
    actions.append(action)

waves = set()
stodo = [0]

while stodo:
    current = stodo.pop()
    for action in actions:
        sub = convertmw(action, current)
        if sub not in waves:
            waves.add(sub)
            stodo.append(sub)

print(sum(waves))