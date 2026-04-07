def analyse_nums(nums):
    evens = []
    odds = []
    sum_even = 0
    largest_even = None
    smallest_even= None

    for i in nums:
        if i % 2 == 0:
            evens.append(i)
            sum_even += i
            if largest_even is None or i > largest_even:
                largest_even = i
            if smallest_even is None or i < smallest_even:
                smallest_even = i
        else:
            odds.append(i)
        
        even_count = len(evens)
        odd_count = len(odds)
        avg_even = sum_even / even_count if even_count > 0 else 0
   
    return {
        "evens" : evens,
        "odds" : odds,
        "sum_evens" : sum_even,
        "largest_even" : largest_even,
        "smallest_even": smallest_even,
        "even_count" : even_count,
        "odd_count" : odd_count,
        "average_even" : avg_even

}

while True:
    user_input = input("\nEnter numbers separated by commas (or 'q' to quit): ")
    
    if user_input.lower() == 'q':
        print("Goodbye!")
        break
    
    parts = user_input.split(",")

    numbers = []

    try:
      for i in parts:
        numbers.append(int(i.strip()))
    except ValueError:
        print("Invalid input! Please enter only numbers separated by commas. ")
        continue


    result = analyse_nums(numbers)
   
print("\n--- Analysis Result ---")
print(f"Evens: {result['evens']}")
print(f"Odds: {result['odds']}")
print(f"Sum of evens: {result['sum_evens']}")
print(f"Largest even: {result['largest_even']}")
print(f"Smallest even: {result['smallest_even']}")
print(f"Count of evens: {result['even_count']}")
print(f"Count of odds: {result['odd_count']}")
print(f"Average of evens: {result['average_even']:.2f}")
