
class Course_info:
    collegeName = "Sarswati"
    def __init__(self,course_name,number):
        self.course_name=course_name
        self.number=number

    
    def showInfo(self):
        
        print(f"My course is {self.course_name} of duration {self.number} years at {self.collegeName}")

c = Course_info("be",4)
c1=Course_info("TE",4)
c.showInfo()
c1.showInfo()
