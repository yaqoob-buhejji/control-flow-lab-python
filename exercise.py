

def print_greeting():
    # Your code goes here. Remember to indent!
    python_is_fun = True
    if python_is_fun:
        print("Python is fun!")

# Call the function
print_greeting()


def check_letter():
    # Your control flow logic goes here
    letter = input ("Enter a letter")
    if letter in "aeiou":
        print(f"the {letter} is a vowel")
    else:
        print(f"The {letter} is a consonant.")
# Call the function
check_letter()



def check_voting_eligibility():
    # Your control flow logic goes here
    legal  = input("please enter your age:")
    age = int(legal)
    if age >= 21:
        print("You can vote") 
    else : 
        print("You can't vote")

# Call the function
check_voting_eligibility()

def calculate_dog_years():
    # Your control flow logic goes here
    dog_user = input("Input a dog's age: ")
    user_age =int(dog_user)
    if user_age < 2 or user_age == 2:
        dog_age = user_age*10
    elif user_age > 2:
        dog_age = ((user_age-2)*7)+20
    print(f'The dogs age in dog years is {dog_age}')
# Call the function
calculate_dog_years()


def weather_advice():
    # Your control flow logic goes here
    isCold = input("is it cold outside (yes/no): ")
    isRaining = input("is it raining outside (yes/no): ")
    if(isCold=="yes"):
        isCold=True
    else:
        isCold=False
    if isRaining=="yes":
        isRaining=True
    else:
        isRaining=False
    if(isCold and isRaining):
        print("Wear a waterproof coat.")
    elif(isCold and not isRaining):
        print("Wear a warm coat.")
    elif(not isCold and isRaining):
        print("Carry an umbrella.")
    else:
        print("Wear light clothing.")

# Call the function
weather_advice()
# yousif and hasan helped me with the question

def fizz_buzz():
    # Your loop and condition logic goes here
    for i in range(1,50):
        if i%3 and i%5:
            print("FizzBuzz")
        elif i % 5:
            print("Buzz")
        elif i % 3:
            print("Fizz")
        else:
            print(i)
# Call the function
fizz_buzz()











