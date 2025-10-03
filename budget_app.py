class Category:

    def __init__(self,cat):
        self.ledger = []
        self.name = cat

    def __str__(self):
        string = ""
        string+= self.name.center(30,'*')+"\n"
        sum = 0
        for i in self.ledger:
            string+=i['description'][:23].ljust(23)
            string+="{:.2f}".format(i['amount']).rjust(7) + "\n"
            sum+=i['amount']
        string+="Total: "+str(sum)
        return string

    def deposit(self,amount,description=""):
        self.ledger.append({'amount':amount, 'description':description})

    def withdraw(self,amount,description=""):
        if not self.check_funds(amount):
            return False
        self.ledger.append({'amount':-amount, 'description':description})
        return True

    def get_balance(self):
        return sum([i['amount'] for i in self.ledger])

    def transfer(self,amount,cat2):
        if(self.check_funds(amount)):
            self.withdraw(amount,f'Transfer to {cat2.name}')
            cat2.deposit(amount,f'Transfer from {self.name}')
            return True
        return False

    def check_funds(self,amount):
        return self.get_balance()>=amount

def create_spend_chart(categories):
    spendings = [sum([-j['amount'] if j['amount']<0 else 0 for j in i.ledger]) for i in categories]
    lengths = [len(i.name) for i in categories]
    add = 0
    string = "Percentage spent by category\n"
    for spending in spendings: add+=spending
    rounded = [((i/add*100)//10)*10 for i in spendings]
    for i in range(100,-1,-10):
        string+=str(i).rjust(3)+'|'
        for j in rounded:
            if j>=i:
                string+=" o "
            else:
                string+="   "
        string+=" \n"
    string+="    "+'-'*(len(categories)*3+1)+"\n"

    for i in range(max(lengths)):
        string+="    "
        for j in categories:
            if len(j.name)>i:
                string+=" "+j.name[i]+" "
            else:
                string+="   "
        if i!= max(lengths)-1: string+=" \n"
        else: string+=" "
    return string

food = Category('Food')
food.deposit(1000, 'deposit')
clothing = Category('Clothing')
auto = Category('Auto')
food.transfer(200, clothing)
food.transfer(300, auto)
print(food)

s = create_spend_chart([food,clothing,auto])
# print(s)