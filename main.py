# These are Python libraries that give our program extra features.
import secrets  # This is used for generating cryptographically strong random numbers.
import string   # This gives us access to strings of characters, like all the letters of the alphabet.
import base64   # This is used for encoding and decoding data. We'll use it to "hide" the password.
import os       # This lets us interact with the operating system, like deleting or renaming files.


def generatePw(length):
    """
    Generates a secure, random password with a given length.
    It includes letters, numbers, and punctuation.
    """
    # Create a string containing all possible characters for the password.
    characters = string.ascii_letters + string.digits + string.punctuation

    # Use the 'secrets' library to pick random characters from our list.
    # This is more secure than using the standard 'random' library.
    secureRandomString = ''.join(secrets.choice(characters) for _ in range(length))
    return secureRandomString

def encrypt(pword):
    """
    "Encrypts" a password using base64 encoding.
    NOTE: Base64 is not true encryption. It's an encoding that is easily reversible.
    This is used for demonstration purposes, not for real security.
    """
    # We need to convert the password string into bytes before we can encode it.
    pwordBytes = bytes(pword, 'ascii')
    # This is where the encoding happens.
    encoded = base64.b64encode(pwordBytes)
    return encoded


def decrypt(b64string):
    """
    "Decrypts" a password that was encoded with base64.
    """
    # This reverses the encoding process to get the original password back.
    decodedBytes = base64.b64decode(b64string)
    # We convert the bytes back into a readable string.
    decodedString = bytes.decode(decodedBytes, 'ascii')
    return decodedString

def gatherInput(crud):
    """
    Gathers input from the user based on the action they want to perform (create, read, update, delete).
    """
    creds = []
    gettingInput = True
    while gettingInput:
        # The 'match' statement is like a series of 'if' statements.
        # It checks what the user wants to do.
        match crud:
            case "create":
                # Gathers the name of the app or website.
                creds.append(input("Website or app name: "))
                # Gathers the username for the account.
                creds.append(input("Username: "))
                # Generate a new 15-character password, encrypt it, and add it to our list.
                creds.append(encrypt(generatePw(15)))
                
                print("Your new password is: ", decrypt(creds[2]))

            case "update":
                # Gathers the name of the app or website to update.
                creds.append(input("Which website or app do you want to update? "))

            case "delete":
                # Gathers the name of the app or website to delete.
                creds.append(input("Which website or app do you want to delete? "))

            case "read":
                # Gathers the name of the app or website to read.
                creds.append(input("Which website or app are you looking for? "))

            case _:
                # Returns an error if the input is not one of the options.
                return "No valid input"
        #Skips checking if creds exist if creating new credentials
        if crud != "create":   
            # After getting input, try to read the credentials to see if they exist.          
            if readCreds(creds):
                # Prints the password if the credentials exist.
                print("Your password is: ", readCreds(creds))
            else:
                # Prints an error if the credentials do not exist.
                print("No credentials found")
                exit()
        gettingInput = False
    
    return creds

def newCreds(creds):
    """
    Saves a new set of credentials to the 'creds.txt' file.
    """
    # We open the file in 'append' mode ('a'), which adds new lines without deleting existing ones.
    file = open("creds.txt", "a")
    for line in creds:
        # Checks if the line is the last line in the list.
        if line == creds[len(creds) - 1]:
            # Writes the last line to the file with a new line character.
            file.write(str(line) + "\n")
        else:
            # Writes the line to the file with a comma.
            file.write(line + ",")
    
    file.close()

def readCreds(creds):

    try:
        # Opens the file in read mode.
        file = open("creds.txt", "r")

        for line in file:
            # Checks if the app or website name is in the line.
            if creds[0] in line:
                # Splits the line into a list.
                line = line.split(",")
                # Removes the 'b' and strips the whitespace from the password.
                b64pw = line[2].strip().strip("b")
                # Decrypts the password.
                decodedPw = decrypt(bytes(b64pw, 'ascii'))
                return decodedPw
            
        file.close()
        return ""
    except FileNotFoundError:
        return ""


def modifyCreds(lineToSearch, lineToModify):
    # Opens the original file in read mode.
    ogFile = open("creds.txt", "r")
    # Opens a temporary file in write mode.
    tempFile = open("temp.txt", "w")
    for line in ogFile:
        # Checks if the line is the line to be modified.
        if line != lineToSearch:
            # Writes the line to the temporary file.
            tempFile.write(line)
    
    #Checks if lineToModify is Truthy/Exist
    if lineToModify:
        # Writes the modified line to the temporary file.
        tempFile.write(lineToModify)
    tempFile.close()
    # Removes the original file.
    os.remove("creds.txt")
    # Renames the temporary file to the original file name.
    os.rename("temp.txt", "creds.txt")
    return


def updateCreds(creds):

    try:
        # Opens the file in read mode.
        file = open("creds.txt", "r")
        updating = True
        while updating:

            for line in file:
                # Checks if the app or website name is in the line.
                if creds[0] in line:
                    # Generates a new password.
                    newPass = generatePw(15)
                    print(f"Your new password for {creds[0]} is: ", newPass)
                    # Splits the line into a list.
                    lineList = line.split(",")
                    # Encrypts the new password and adds it to the list.
                    lineList[2] = str(encrypt(newPass)) + "\n"
                    # Joins the list into a string.
                    updatedLine = ','.join(lineList)
                    # Modifies the credentials in the file.
                    modifyCreds(line, updatedLine)

                updating = False
        print(f"{creds[0]}'s credentials updated")
        file.close()
        return
    
    except FileNotFoundError:
        print("No credentials found")


def deleteCreds(creds):
    try:
        # Opens the file in read mode.
        file = open("creds.txt", "r")
        deleting = True
        while deleting:
            for line in file:
                # Checks if the app or website name is in the line.
                if creds[0] in line:
                    # Deletes the line from the file.
                    modifyCreds(line, "")
            deleting = False
        deleting = False
        file.close()
        print(f"{creds[0]}'s credentials deleted")
    except FileNotFoundError:
        print("No credentials found")




def main():
    # This is the main function of the program.
    print("*** Super Secure Password Manager ***")
    running = True
    while running:
        # Gathers the action from the user.
        action = input("Do you want to create, read, update, delete a password, or quit? ")
        match action:
            case "create":
                # Creates new credentials.
                newCreds(gatherInput(action))
            case "read":
                # Reads existing credentials.
                readCreds(gatherInput(action))
            case "update":
                # Updates existing credentials.
                updateCreds(gatherInput(action))
            case "delete":
                # Deletes existing credentials.
                deleteCreds(gatherInput(action))
            case "quit":
                # Quits the program.
                print("Goodbye!")
            case _:
                # Returns an error if the input is not one of the options.
                print("Invalid input. Please try again.")
        running = False
    print("Goodbye!")
# Calls the main function to run the program.
main()