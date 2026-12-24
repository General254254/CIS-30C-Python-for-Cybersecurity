user = {
    'username': 'admin',
    'password': 'p@ssword1',
    'email': 'marshall@gmail.com',
    'Department': 'IT'
}
#print(user)

user.update({'title' : 'Tech 1'})
#print(user)

for key,value in user.items():
    print(key,value)