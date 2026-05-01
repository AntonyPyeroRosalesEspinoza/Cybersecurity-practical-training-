import hashlib

#dictionary-based hash cracking
hash_file = "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08"

dic_file = input("Enter the dictionary address: ")

with open(dic_file, 'r') as file:

    #It goes through each line, line.strip helps remove spaces
    dictionary = [line.strip() for line in file]

    for password in dictionary:

        #Verify and find the hash
        hash_calculated = hashlib.sha256(password.encode()).hexdigest()

        if hash_file == hash_calculated:

            print("The original password is: " + password)
            break
        else:
            print("The password is not in the dictionary")



