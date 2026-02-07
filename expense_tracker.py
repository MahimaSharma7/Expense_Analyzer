num = int(input("Enter the number of entries for expenses to track:"))
new_list = []
sum_1 = 0

#taking user input and storing
for x in range(num):
    dic = {}
    date = input('Enter Date: ')
    category = input('Enter category: ')
    amount = int(input('Enter the amount: '))
    dic['Date'] = date
    dic['Category'] = category
    dic['Amount'] = amount
    new_list.append(dic)

#opening file and writing above reocrds in file
with open('expenses.txt','a') as file:
    for x in new_list:
        line = f'{x['Date']},{x['Category']},{x['Amount']}\n'
        file.write(line)

#reading file reocrds and storing
expense_list = []
with open('expenses.txt') as file:
    for line in file:
        d,c,a = line.rstrip().split(',')
        expense = {
            "date":d,"category":c,"amount":a
        }
        expense_list.append(expense)
#print('read done',expense_list)

#calculating sum as per category of expense
summary ={}
for d in expense_list:
    Cate = d['category']
    amt = int(d['amount'])

    if Cate in summary:
       summary[Cate] = int(summary[Cate]) + amt
    else:
       summary[Cate] = amt

#printing summary of expense
print('Category-wise summary expense:')
for t,h in summary.items():
    print(t,':',h)