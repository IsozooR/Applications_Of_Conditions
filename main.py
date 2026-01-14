numbers_list = [numeral for numeral in range(1, 101) if numeral % 2 == 0]
final_value = sum(numbers_list)

second_list_number = [numeral for numeral in range(1,11) if numeral % 2 != 0]
square_list = [x**2 for x in second_list_number]

number = 1
list_of_numbers = []

try:
    while number >= 0:
        number = int(input('Enter a number: '))
        list_of_numbers.append(number)
    print ("Attepmts:", len(list_of_numbers))
except ValueError:
    print ('Mistake. Try again.')