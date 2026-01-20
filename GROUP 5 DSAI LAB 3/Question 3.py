def students_info(name,age):
    print(f'Students info is name: {name} and age of:  {age} years')
students_info('John',20)

def students_info(name,age):
    print(f'the students info is name: {name} and the age is: {age}years')
students_info(age = 34, name='kevin')    

def students_info(*X):
    print(f' age of {X}')
students_info(20)

def students_info(*name,**age):
    print(f"students info is {name} and {age}")
students_info('David', 45)