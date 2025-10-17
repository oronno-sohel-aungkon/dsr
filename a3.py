
class India():
    def capital(self):
        print("New Delhi - India.")
 
    def language(self):
        print("Hindi - India.")
 
# Class 2
class USA():
    def capital(self):
        print("Washington, D.C. - USA.")
 
    def language(self):
        print("English - USA.")
 
# Object Creation
obj_ind = India()
obj_usa = USA()

# Common Interface
for c in (obj_ind, obj_usa):
    c.capital()
    c.language()