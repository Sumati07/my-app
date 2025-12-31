cs_courses ={'History', 'Maths', 'Physics', 'computer'}
Art_courses ={'History', 'Maths', 'Art', 'chemistry'}
print(cs_courses)
print('Maths' in cs_courses)
print(cs_courses.intersection(Art_courses))
print(cs_courses.difference(Art_courses))
print(cs_courses.union(Art_courses))