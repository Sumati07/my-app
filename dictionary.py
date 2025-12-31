student ={'name': 'John', 'age':35, 'courses':['Maths', 'compscience']}
print(student['courses'])
student['phone'] = '6664-4433'
student['name'] ='Jane'

student.update({'name': 'Jane', 'age':29,'Phone':'6664-4433'})

del student['age']
print (student)
print(student.keys())
print(student.values())