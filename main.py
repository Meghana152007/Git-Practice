import pyttsx3
name=input("Enter your name: ")
sub=input("Enter your subject: ")
totaltime=int(input("Enter total time for study in minutes for a day: "))
complete=int(input("Enter time completed for study in minutes for a day: "))
remaining=totaltime-complete    
message=("hello ",name,". you have completed ",complete,
         " minutes of study for ",sub,". you have "
         ,remaining," minutes remaining for study for today."
         " keep up the good work")
print(message)
obj=pyttsx3.init()
obj.say(message)
obj.runAndWait()