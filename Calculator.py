while True:
    sign = input('operation : ')
    if sign == '':
         print('Exiting calculator')
         break
    number1 = input('Num1 : ')
    number2 = input('Num2 : ')
    try:
        if sign == '%':
            result = int(number1) % int(number2)
            print(number1, '%', number2, '=', result)
        elif sign == '/':
             result = int(number1) / int(number2)
             print(number1, '/', number2, '=', result)
        elif sign == '*':
             result = int(number1) * int(number2)
             print(number1, '*', number2, '=', result)
        elif sign == '-':
             result = int(number1) - int(number2)
             print(number1, '-', number2, '=', result)
        elif sign == '+':
             result = int(number1) + int(number2)
             print(number1, '+', number2, '=', result)
        else:
             print('Sorry, unvailable sign')
    except ValueError:
         print('Invalid input: please enter valid numbers')
    except ZeroDivisionError:
         print('Error: division by 0 cannot be done')