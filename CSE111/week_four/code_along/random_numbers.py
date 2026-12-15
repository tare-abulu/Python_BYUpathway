import random
def main():

    numbers = [1, 2, 3]

    words = ["Love", "Hope", "Trust", "Peace", "Happiness"]
    words_length = len(words)
     
    append_random_numbers(numbers)
    print(numbers)

    append_random_numbers(numbers, 42)
    print(numbers)

    append_random_words(words)
    print(words)
    append_random_words(words, 10)
    print(words)

def append_random_numbers(numbers_list, quantity=1):


    for i in range(quantity):
        random_number = random.uniform(1, 100)
        numbers_list.append(random_number)

def append_random_words(words_list, quantity= 1):

    for i in range(quantity):
        random_word_index = random.randint(0, len(words_list)-1 )
        random_word = words_list[random_word_index]
        words_list.append(random_word)


if __name__ == "__main__":
    main()