Dictionary ={"Bug":"An error that occur in the the code",
             "Function":"Where some sort of code is saved"}
print(Dictionary["Bug"])
print(Dictionary["Function"])   #Adding new thing in dictionary
Dictionary["Loop"]="Piece of code that repeat again and again"
print(Dictionary)
# Dictionary={}                 #Deleting the dictionary
print(Dictionary)
Dictionary["Bug"]="An error that occur in the the code and does not solve "   #Editing thing in dictionary




# loop through the Dictionary
for thing in Dictionary:
    print(Dictionary[thing])
    print(thing)



    # Nesting
    Capitals={"Pakistan":"Islamabad",
              "India":"New Delhi",
              "China":"Shangai",}                  #This is Dictionary

    Capitals={"Pakistan":["Islamabad","Lahore","Karachi"]}          #this is nesting


    Capitals={"Pakistan" :{"Visited Cities":["Vehari","Chichawatni","Sahiwal"]}}



