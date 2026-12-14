
print('*' * 70)
print('STUDENT GRADE MANAGEMENT'.center(70))
print('*' * 70)

student = []
names = []
rolls = []
marks = []

n = int(input('Enter Total Number of Students: '))

# Student Data Entry
for i in range(n):

    print(f'\nEnter Student {i+1} Details')

    name = input('Enter Student Name: ')
    roll = input('Enter Roll Number: ')

    m1 = float(input('Enter Subject 1 Marks: '))
    m2 = float(input('Enter Subject 2 Marks: '))
    m3 = float(input('Enter Subject 3 Marks: '))
    m4 = float(input('Enter Subject 4 Marks: '))
    m5 = float(input('Enter Subject 5 Marks: '))

    mark = [m1, m2, m3, m4, m5]

    names.append(name)
    rolls.append(roll)
    marks.append(mark)

    total = sum(mark)
    average = total / 5
    percentage = (total / 500) * 100

    # Grade Calculation
    if percentage >= 90:
        grade = 'A+'
    elif percentage >= 80:
        grade = 'A'
    elif percentage >= 70:
        grade = 'B'
    elif percentage >= 60:
        grade = 'C'
    elif percentage >= 50:
        grade = 'D'
    elif percentage >= 40:
        grade = 'E'
    else:
        grade = 'F'

    # Pass or Fail
    status = 'Pass' if percentage >= 40 else 'Fail'

    # Student Dictionary
    student_details = {
        'name': name,
        'roll': roll,
        'marks': mark,
        'total': total,
        'average': average,
        'percentage': percentage,
        'grade': grade,
        'status': status
    }

    student.append(student_details)


# Individual Grade Report
print('\n' + '*' * 70)
print('GRADE REPORT'.center(70))
print('*' * 70)

for s in student:

    print('\nName:', s['name'])
    print('Roll Number:', s['roll'])
    print('Marks:', s['marks'])
    print('Total:', s['total'])
    print('Average:', s['average'])
    print('Percentage:', s['percentage'])
    print('Grade:', s['grade'])
    print('Status:', s['status'])
    print('-' * 70)


# Class Statistics
print('\n' + '=' * 70)
print('CLASS STATISTICS'.center(70))
print('=' * 70)

total_pass = 0
total_fail = 0
total_percentage = []

for s in student:

    if s['status'] == 'Pass':
        total_pass += 1
    else:
        total_fail += 1

    total_percentage.append(s['percentage'])

if n > 0:

    class_percentage = sum(total_percentage) / n
    highest_percentage = max(total_percentage)
    lowest_percentage = min(total_percentage)

    print('Total Students:', n)
    print('Passed:', total_pass)
    print('Failed:', total_fail)

    print('Class Average:', round(class_percentage, 2), '%')
    print('Highest Percentage:', highest_percentage, '%')
    print('Lowest Percentage:', lowest_percentage, '%')


# Top 3 Performers
print('\n' + '=' * 70)
print('TOP 3 PERFORMERS'.center(70))
print('=' * 70)

top_students = sorted(
    student,
    key=lambda x: x['percentage'],
    reverse=True
)

for i, s in enumerate(top_students[:3], start=1):

    print(i, '.', s['name'], '-', s['percentage'], '%')


# Subject Wise Analysis
print('\n' + '=' * 70)
print('SUBJECT WISE ANALYSIS'.center(70))
print('=' * 70)

for i in range(5):

    subject_total = 0

    for s in student:
        subject_total += s['marks'][i]

    if n > 0:
        subject_average = subject_total / n
        print(f'Subject {i+1}: Average = {subject_average:.2f}')


# Search Student
print('\n' + '=' * 70)

search = input('Search for a student? (y/n): ').lower()

if search == 'y':

    search_value = input('Enter Name or Roll Number: ')

    found = False

    for s in student:

        if (s['name'].lower() == search_value.lower()
                or s['roll'] == search_value):

            print('\nStudent Found!')
            print('Name:', s['name'])
            print('Roll Number:', s['roll'])
            print('Marks:', s['marks'])
            print('Percentage:', s['percentage'], '%')
            print('Grade:', s['grade'])
            print('Status:', s['status'])

            found = True
            break

    if not found:
        print('Student Not Found!')

print('\n' + '=' * 70)
print('THANK YOU FOR USING THE SYSTEM!'.center(70))
print('=' * 70)
