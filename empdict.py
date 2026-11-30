emp_dic={
    "emp_id":101,
    "emp_name":"Priya",
    "emp_Dept":"HR",
    "emp_salary":70000,
    "emp_exp":5
}
print(emp_dic)

#add new key value pair emp_joindt:2025
emp_dic["emp_joinDt"]=2025
print(emp_dic)

#print dept_name
print(emp_dic["emp_Dept"])

#print all keys/one by one
allkeys=emp_dic.keys()
print(allkeys)

#print all values/one by one
allvalues=emp_dic.keys()
print(allvalues)