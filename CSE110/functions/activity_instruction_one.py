def display_regular(text):
    new_text = input(text)
    return new_text

word = display_regular("Shoot! I write code now, do you? ")
print(word)

def display_uppercase(text):
    new_text = input(text)
    new_text = new_text.upper() 

    return new_text

request = input("Ask yourself a question: ") 
request_two = request + " "
word_two = display_uppercase(request_two) 
print(word_two)

def display_lower(text):
    new_text = input(text)
    new_text = new_text.lower()

    return new_text

word_three = display_lower("WRITE ANYTING IN UPPERCASE AND SEE THE TRANSFORMATION: ")
print(word_three)
