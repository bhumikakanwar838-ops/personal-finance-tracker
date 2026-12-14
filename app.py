print('*'*50)
print('Student Grade Management'.center(50))
print('*'*50)


student = []
names = []
rolls = []
marks = []
n = int(input('Enter Total Number of Students :'))
for i in range(n):
    print(f'Enter Student {i+1}deatils')
    name = input('Enter a Student Name  :')
    roll = input('Enter a Roll Number   :')
    m1 = float(input('Enter Student 1 marks:'))
    m2 = float(input('Enter Student 2 marks:'))
    m3 = float(input('Enter Student 3 marks:'))
    m4 = float(input('Enter Student 4 marks:'))
    m5 = float(input('Enter Student 5 marks:'))

    mark= [m1,m2,m3,m4,m5]
    names.append(name)
    rolls.append(roll)
    marks.append(mark)

    total = sum(mark)
    percentage = (total/500) * 100


    grade = ''
    if percentage > 90:
        grade += 'A+'
    elif percentage > 80:
        grade += 'A'
    elif percentage > 70:
        grade += 'B'
    elif percentage > 60:
        grade += 'C'
    elif percentage > 50:
        grade += 'D'
    elif percentage > 40:
        grade += 'E'
    else:
        grade += 'F'

    status = 'pass' if percentage>40 else 'fail'

    student_details = {
            'name':name,
            'roll':roll,
            'marks':marks,
            'total_marks':total,          
            'percentage':percentage,
            'grade':grade,
            'status':status
    }
    student.append(student_details)
print(student)

print('*'*50)
print('Grade Report'.center(50))
print('*'*50)

for s in student:
    print('\nName :',s['names'])
    print('Roll Number :',s['roll'])
    print('marks:',s['marks'])
    print('total_marks :',s['total'], '|' 'percentage :',s['percentage'])
    print('grade  :',s['grade'] , '|' 'status :',s['status'])
    print('-'*50)


print('='*50)
print('Class Statistics'.center())
print('='*50)

total_pass = 0
total_fail = 0
total_percentage = []
for s in student:
    if s['Status'] == 'pass':
        total_pass += 1
    elif s['Status'] == 'fail':
        total_fail += 1
    total_percentage.append(s['percentage'])
class_percentage = sum(total_percentage) /len(total_percentage)
highest_percentage = max(total_percentage)
lowest_percentage = min(total_percentage)

print(f'total students:')
print('passed:')
print('failed:')