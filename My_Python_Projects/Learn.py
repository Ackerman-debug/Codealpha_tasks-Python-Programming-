def allowed_dating_age(my_age):
    girl_age = my_age / 2 + 7
    return girl_age


limit = allowed_dating_age(67)

print("Kenny can date", limit, "years old girl or older")


"""default values"""


def Gender(sex="Unknown"):
    if sex == "m":
        sex = "male"
    elif sex == "f":
        sex = "female"
    print(sex)


Gender("m")
Gender("f")
Gender()


"""Variable scope"""

a = 1234


def man():
    print(a)


def boy():
    print(a)


man()
boy()

'''Keyword Arguments'''


def Headline(Country="Nigeria", Verb="Won", Object="the world cup"):
    print(Country, Verb, Object)


Headline()
Headline("Argentina", "lost", "the world cup")
