nfile = open('data.txt', 'r')
datas = nfile.read().split('\n')

datasunic = set(datas)
datasinc = []

for data in datasunic:
    datasinc.append({'value': int(data), 'count': datas.count(data)})
datasinc.sort(key=lambda x: x['count'], reverse=True)

print("Three highest multiplyed:", datasinc[0]['value'] * datasinc[1]['value'] * datasinc[2]['value'])
print("Three least multiplyed:", datasinc[-1]['value'] * datasinc[-2]['value'] * datasinc[-3]['value'])