

passwords = ["password","password123","Password123", "P@ssword123","sss@"]
def password_checker(n):
   for i in range(len(passwords)):
       score = 0
       current_password = passwords[i]
       
       for j in range(len(current_password)):
         if current_password[j].isalpha() == False and current_password[j].isdigit() == False : 
            score += 1
            break   
   
       for j in range(len(current_password)):
        if current_password[j].isupper() == True:
         score +=1
         break  
      
       for j in range(len(current_password)):
        if current_password[j].isdigit() == True:
         score += 1
         break   
      
       if len(current_password) > 10:
        score += 2
       elif len(current_password) > 7:
        score += 1
       else:
        score += 0
   
       print("the password: ", current_password,"gets a score of ", f"{score}/5")
 

password_checker(passwords)







  
    