#count length of the string

message='Hello kevin'
print(len(message))

password = "abc123Kevin"
if len(password) < 8:
    print("Password too short!")
else:
    print('thats pass our condition')
#converting to upper case and lower case
name = "Kevin"
print(name.lower()) 
print(name.upper())  

username_input = "KEVIN"
saved_username = "kevin"

if username_input.lower() == saved_username.lower():
    print("Login successful")

#remove extra spaces
messy = "   Python  "
print(messy.strip())  # "Python"

user_input = "   hello world   "
print("You typed:", user_input.strip())


text = "I like Java"
print(text.replace("Java", "Python"))

comment = "This movie is stupid"
print(comment.replace("stupid", "***"))

#split words into an array
sentence = "Python is fun"
words = sentence.split()
print(words)  

#join list to make a string 
words = ["Python", "is", "fun"]
joined = "-".join(words)
print(joined)  

data = "apple,banana,orange"
fruits = data.split(",")
print(fruits) 

story = "Once upon a time"
print(story.find("upon"))  # 5

email = "kgakio@cytonn.com"
if email.find("@") != -1:
    print("Valid email format")
else:
    print('Please enter a valid email')



filename = "report.pdf"
print(filename.endswith(".pdf"))  

url = "https://cytonn.com"
if url.startswith("https://"):
    print("Secure website ")

phrase = "banana"
print(phrase.count("a"))  


title = "welcome to python"
print(title.title())      
print(title.capitalize())


name = "Kevin"
age = 22
print(f"My name is {name} and I am {age} years old.")




   




