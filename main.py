
class password:
  def __init__(self, string):
    self.string = string
    self.length = len(string)
    self.score = 0
  

  @classmethod
  def from_string(cls, raw_string):
    return cls(raw_string)
  
  @staticmethod
  def meets_minimum(raw):
    score = 0
    for j in range(len(raw)):
      if raw[j].isalpha() == False and raw[j].isdigit() == False : 
        score += 1
        break  
    
    for j in range(len(raw)):
      if raw[j].isupper() == True:
         score +=1
         break  
    
    for j in range(len(raw)):
      if raw[j].isdigit() == True:
         score += 1
         break 
    
    if len(raw) > 12:
      score += 2
    elif len(raw) > 9:
      score += 1
    else:
      score += 0
    
    if score >= 4:
      return True 
    else: 
      return False

  def get_rating(self):
    self.score = 0
    for j in range(self.length):
      if self.string[j].isalpha() == False and self.string[j].isdigit() == False : 
        self.score += 1
        break  
    
    for j in range(self.length):
      if self.string[j].isupper() == True:
         self.score +=1
         break  
    
    for j in range(self.length):
      if self.string[j].isdigit() == True:
         self.score += 1
         break 
    
    if self.length > 12:
      self.score += 2
    elif self.length > 9:
      self.score += 1
    else:
      self.score += 0
    return self.score 
  
  def analyse(self):
    has_symbol = False
    has_upper = False
    has_number = False
   
    for j in range(self.length):
      if self.string[j].isalpha() == False and self.string[j].isdigit() == False : 
        print("positive: your password contains a symbol")
        has_symbol = True
        break  


    for j in range(self.length):
      if self.string[j].isupper() == True:
         print("positive: your password contains an uppercase letter")
         has_upper = True
         break 
    
    for j in range(self.length):
      if self.string[j].isdigit() == True:
         print("positive: your password contains a number")
         has_number = True
         break 
    
    if self.length >= 12:
      print("positive: your password's length is optimal")
    elif self.length > 9:
      print("positive: your passwords length is good but could improve, try adding",(12- self.length),"letters extra")
    else:
      print("your password isn't long enough add more characters")
    
    if has_symbol == False:
      print("negative: you must add a symbol to bolster your password's strength")
    if has_number == False:
      print("negative: you must add a number to bolster your password's strength")
    if has_upper == False:
      print("negative: you must add an uppercase letter to bolster your password's strength")
    
    print("")
    






pass2 = password("password")
pass3 = password("password1")
pass4 = password("p@assword")
pass5 = password("p@ssword123456")
pass1 = password.from_string("pass")
passwords = [pass1, pass2, pass3, pass4, pass5]

for i in range (len(passwords)):
  passwords[i].get_rating()
  print("the rating for the password: ",passwords[i].string,"is",passwords[i].score)

pass5.analyse()
pass1.analyse()

print(password.meets_minimum("p@sswo"))
    