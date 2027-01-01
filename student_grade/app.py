
print('='*50)
print('Student Grade System Management'.center(50))
print('='*50)

student = []
names = []
rolls = []
marks = []

n = int(input('Enter total number of students: '))

for i in range(n):

    print(f'\nEnter Student {i+1} Details')

    student_name = input('Enter a Student Name : ')
    roll = input('Enter a Student Roll Number : ')

    m1 = float(input('Enter Subject 1 Marks : '))
    m2 = float(input('Enter Subject 2 Marks : '))
    m3 = float(input('Enter Subject 3 Marks : '))
    m4 = float(input('Enter Subject 4 Marks : '))
    m5 = float(input('Enter Subject 5 Marks : '))

    mark = [m1, m2, m3, m4, m5]

    names.append(student_name)
    rolls.append(roll)
    marks.append(mark)

    total = sum(mark)
    percentage = (total/500)*100

    grade = ''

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

    status = 'Pass' if percentage >= 40 else 'Fail'

    Student_data = {
        "Name": student_name,
        "RollNo": roll,
        "Marks": mark,
        "Total_Marks": total,
        "Percentage": percentage,
        "Grade": grade,
        "Status": status
    }

    student.append(Student_data)


print('='*50)
print('Grade Report'.center(50))
print('='*50)

for s in student:

    print('Name:', s['Name'])
    print('Roll No:', s['RollNo'])
    print('Marks:', s['Marks'])
    print('Total Marks:', s['Total_Marks'], '|' 'Percentage:', s['Percentage'])
    print('Grade:', s['Grade'], '|' 'Status:', s['Status'])
    print('-'*50)


print('='*50)
print('Class Statistics'.center(50))
print('='*50)

total_pass = 0
total_fail = 0
total_percentages = []

for s in student:

    if s['Status'] == 'Pass':
        total_pass += 1

    elif s['Status'] == 'Fail':
        total_fail += 1

    total_percentages.append(s['Percentage'])
    class_percentage = sum(total_percentages)/len(total_percentages)
    highest_percentage = max(total_percentages)
    lowest_percentage = min(total_percentages)

    print('Total Students:', n)
    print('Total Pass:', total_pass)
    print('Total Fail:', total_fail)
   
    print('Class Percentage:', class_percentage)
    print('Highest Percentage:', highest_percentage)
    print('Lowest Percentage:', lowest_percentage)

   

print('='*50)
print('TOP 3 PERFORMERS'.center(50))
print('='*50)

top_students = student.copy()

for i in range(len(top_students)):

    for j in range(i+1, len(top_students)):

        if top_students[i]['Percentage'] < top_students[j]['Percentage']:

            temp = top_students[i]
            top_students[i] = top_students[j]
            top_students[j] = temp

for i in range(min(3, len(top_students))):

    print(i+1, '.', top_students[i]['Name'],
          '-', top_students[i]['Percentage'], '%')


print('='*50)
print('SUBJECT WISE ANALYSIS'.center(50))
print('='*50)

if n > 0:

    for i in range(5):

        subject_total = 0

        for s in student:

            subject_total += s['Marks'][i]

        subject_average = subject_total / n

        print('Subject', i+1, ': Average =', subject_average)

        

print('='*50)
print('Thank you for using the system!'.center(50))
print('='*50)
    