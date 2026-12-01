#parent class1
class person:
    def person_info(Self,name,age):
        print('Inside person class')
        print('Name:',name,'Age:',age)

#parent class 2
class company:
    def company_info(self,company_name,location):
        print('Inside company class')
        print('Name:',company_name,'Location',location)

#child class
class employee(person,company):
    def employee_info(self,salary,skill):
        print('Inside employee class')
        print('salary:',salary,'skill:',skill)

emp=employee()
emp.person_info('Priya',20)
emp.company_info('Google','Mumbai')
emp.employee_info('50000','Python')