x = "password123^@"
has_symbol = False
for i in range(len(x)):
    if x[i].isdigit() == False and x[i].isalpha() == False:
        print("got em")
