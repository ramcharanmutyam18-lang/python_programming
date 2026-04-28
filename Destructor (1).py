class person:
    def __init__ (self,id):
        self.id=id
        print("Student.Id is:",self.id)
    def __del__(self):
        print("The deleted student",self.id)
p=person(1)
del p

