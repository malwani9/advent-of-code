def main():
   checkpoint = 50
   password = 0

   with open('input2.md', 'r') as file:
       for line in file:
           letter, num = line.strip()[:1], line.strip()[1:]
           if letter == 'R':

               checkpoint = (checkpoint + int(num)) % 100

               if checkpoint == 0:
                 password += 1

           elif letter == 'L':
               
               checkpoint = (checkpoint - int(num) + 100) % 100
               
               if checkpoint == 0:
                  password += 1

    
   print(password)
        


if __name__ == '__main__':
    main()