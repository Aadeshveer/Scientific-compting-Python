def arithmetic_arranger(problems, show_answers=False):

    # checking for number of problems
    print(len(problems))
    if(len(problems)>5):
        return 'Error: Too many problems.'

    divided = []
    first = ""
    second = ""
    third = ""
    fourth = ""
    for n,problem in enumerate(problems):
        if problem.find('+')!=-1:
            operation = '+'
        elif problem.find('-')!=-1:
            operation = '-'
        else:
            return "Error: Operator must be '+' or '-'."
        
        lst = problem.split(operation)
        i,j = lst
        i = i.replace(' ','')
        j = j.replace(' ','')

        # checking if numbers are too long
        if(len(i)>4 or len(j)>4):
            return 'Error: Numbers cannot be more than four digits.'

        # checking if numbers are valid
        if not i.isnumeric() or not j.isnumeric():
            return 'Error: Numbers must only contain digits.'

        res = str(int(i)+int(j) if operation=='+' else int(i)-int(j))

        l = max(len(i),len(j))
        
        b = "    " # end spacing
        f4="  "
        if len(res)>l :
            f4 = " "
        if(n == len(problems)-1): b = ""
        first += '  '+(l-len(i))*" "+i+b
        second += operation+' '+(l-len(j))*" "+j+b
        third += '-'*(l+2)+b
        fourth += f4 +str(res)+ b
        print(first+"\n"+second+"\n"+third+"\n"+fourth)
    if(show_answers):
        return first+"\n"+second+"\n"+third+"\n"+fourth
    return first+"\n"+second+"\n"+third

print(f'\n{arithmetic_arranger(arithmetic_arranger(["3 + 855", "988 + 40"], False))}')