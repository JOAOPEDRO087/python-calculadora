n1=float(input('numero 1: '))
operaçao=input('DIgite a operaçao: ')
n2=float(input('Numero 2: '))
import math
if operaçao=='+':
    result=n1+n2
else:
    if operaçao=='-':
        result=n1-n2
    else:
        if operaçao=='*':
            result=n1*n2
        else:
            if operaçao=='/':
                result=n1/n2
print('{:.0f} {} {:.0f} = {:.0f}'.format(n1,operaçao,n2,result))
