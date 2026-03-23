count= 0
def qosh():
    global count
    count += 1

qosh()
print(count)

qosh()
print(count)

# 2
summ = int(input("Sonkirit: "))
def qosh():
    global summ
    summ += summ

qosh()
print(summ)

# 3
text = ""
def qoshil():
    global text
    text += text

qoshil()
print(text)

# 4
max_val = 0
def katta(son):
    global max_val
    max_val = max(max_val, son)

katta(6)
print(max_val)

# 5
coun = 10
def count():
    global coun
    coun -= 2

count()
print(coun)

# 6
numbers = []
def qosh_son(son):
    global numbers
    numbers += son

qosh_son(4)
print(numbers)

# 7
activate = False
def ozgar():
    global activate
    activate = True

ozgar()
print(activate)

# 8
balance = 100
def sum_ballans(summ):
    global balance
    balance -= summ

sum_ballans(4)
print(balance)

# 9
ballans = 0
def qosh_pul(pul):
    global  ballans
    ballans += float(pul)

qosh_pul(78.000)
print(ballans)

# 10
user = []
def obunachgi(foydalanuvchi):
    global  user
    user.append(foydalanuvchi)

obunachgi(3)
print(user)

# 11
temperature = 20

def set_temperature(new_temp):
    global temperature
    temperature = new_temp

set_temperature(5)
print(temperature)

# 12
product_count = 0

def add_product():
    global product_count
    product_count += 1

add_product()
add_product()
print(product_count)

# 13
history = []

def add_history(action):
    global history
    history.append(action)

add_history("login")
add_history("logout")
print(history)

# 14
flag = False

def toggle_flag():
    global flag
    flag = not flag

toggle_flag()
print(flag)


# 15
score = 0

def add_score(points):
    global score
    score += points

add_score(10)
add_score(5)
print(score)

# 16
score = 100

def penalty(points):
    global score
    score -= points

penalty(20)
print(score)

# 17
items = ["apple", "banana"]

def remove_item(item):
    global items
    if item in items:
        items.remove(item)

remove_item("apple")
print(items)

# 18
visits = 0

def visit():
    global visits
    visits += 1

visit()
visit()
visit()
print(visits)

# 19
password = "1234"

def change_password(new_pass):
    global password
    password = new_pass

change_password("abcd")
print(password)

# 20
password = "1234"

def change_password(new_pass):
    global password
    password = new_pass

change_password("abcd")
print(password)

# 21
likes = 0

def like():
    global likes
    likes += 1

like()
like()
print(likes)

# 22
dislake = 0
def diskoke():
    global dislake
    dislake += 1

diskoke()
print(dislake)

# 23
cart = []

def add_to_cart(item):
    global cart
    cart.append(item)

add_to_cart("phone")
add_to_cart("laptop")
print(cart)

# 24
cart = []

def add_to_cart(item):
    global cart
    cart.append(item)

add_to_cart("phone")
add_to_cart("laptop")
print(cart)

# 25
online_users = 0

def user_in():
    global online_users
    online_users += 1

def user_out():
    global online_users
    online_users -= 1

user_in()
user_in()
user_out()
print(online_users)


# 26
level = 1

def level_up():
    global level
    level += 1

level_up()
level_up()
print(level)


# 27
energy = 100

def use_energy():
    global energy
    energy -= 10

use_energy()
use_energy()
print(energy)


# 28
messages = []

def add_message(msg):
    global messages
    messages.append(msg)

add_message("Hi")
add_message("Hello")
print(messages)


# 29
errors = 0

def add_error():
    global errors
    errors += 1

add_error()
add_error()
print(errors)


# 30
discount = 0

def set_discount(percent):
    global discount
    discount = percent

set_discount(15)
print(discount)
