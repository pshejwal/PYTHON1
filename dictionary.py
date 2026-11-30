'''
student_dic={
    "roll_no":12,
    "name" : "ram",
    "std":9,
    "marks":90
}
student_dic["marks"]=100

print(student_dic)

roll=student_dic["roll_no"]
print("Roll no=",roll)

roll_get=student_dic.get("roll_no")
print("by using get functio roll no=",roll_get)

#add new key value pair
student_dic["school"]="saraswati"
print(student_dic)

#getting all keys
allkeys=student_dic.keys()
print(allkeys)

#getting all values
allvalues=student_dic.values()
print(allvalues)



for student_key in student_dic.keys():
    print(student_key)

for student_value in student_dic.values():
    print(student_value)
    '''

