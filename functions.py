def factorial(n):
    """
    Обчислює факторіал числа n.
    
    Параметри:
        n (int): Невід'ємне ціле число
    
    Повертає:
        int: Факторіал числа n
    """
    if n < 0:
        raise ValueError("Факторіал не визначений для від'ємних чисел")
    if n == 0 or n == 1:
        return 1
    
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def sum_even_numbers(numbers):
    """
    Обчислює суму всіх парних чисел у списку.
    
    Параметри:
        numbers (list): Список чисел
    
    Повертає:
        int/float: Сума всіх парних чисел
    """
    total = 0
    for num in numbers:
        if num % 2 == 0:
            total += num
    return total


# Приклади використання
if __name__ == "__main__":
    # Тест функції factorial
    print("=== Тест функції factorial ===")
    print(f"factorial(0) = {factorial(0)}")
    print(f"factorial(1) = {factorial(1)}")
    print(f"factorial(5) = {factorial(5)}")
    print(f"factorial(10) = {factorial(10)}")
    
    # Тест функції sum_even_numbers
    print("\n=== Тест функції sum_even_numbers ===")
    test_list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(f"sum_even_numbers({test_list1}) = {sum_even_numbers(test_list1)}")
    
    test_list2 = [10, 15, 20, 25, 30]
    print(f"sum_even_numbers({test_list2}) = {sum_even_numbers(test_list2)}")
    
    test_list3 = [1, 3, 5, 7, 9]
    print(f"sum_even_numbers({test_list3}) = {sum_even_numbers(test_list3)}")
    
    test_list4 = []
    print(f"sum_even_numbers({test_list4}) = {sum_even_numbers(test_list4)}")

