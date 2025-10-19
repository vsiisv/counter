def get_number():
    while True:
        try:
            number = int(input("Введите целое число: "))
            if number >= 0:
                return number
            print("Необходимо ввести положительное число. Попробуйте еще раз.")
        except ValueError:
            print("Необходимо ввести целое число. Попробуйте еще раз.")

def counter(number):
    while number >= 0:
        print(number)
        number -= 1

def main():
    number = get_number()
    counter(number)

main()