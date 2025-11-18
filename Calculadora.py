
num1=int(input("Digite o primeiro número: "))
num2=int(input("Digite o segundo número: "))
sinal=input("Digite a operação: ")

if sinal=="+":
    print(num1+num2)

elif sinal=="-":
    print(num1-num2)

elif sinal=="*":
    print(num1*num2)

elif sinal=="/":
    if num2==0:
        print("ERRO, divisão por zero!!")
    else:
        print(num1/num2)

else:
    print("Operação inválida!!")
