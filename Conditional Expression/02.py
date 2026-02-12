sub1_mark = int(input("Enter the mark of subject 1: "))
sub2_mark = int(input("Enter the mark of subject 2: "))
sub3_mark = int(input("Enter the mark of subject 3: "))

total_mark = sub1_mark + sub2_mark + sub3_mark
percentage_mark = (total_mark / 300) * 100

if(percentage_mark >= 40 and sub1_mark >= 33 and sub2_mark >= 33 and sub3_mark >= 33):
    print("Passed")
else:
    print("Failed")    