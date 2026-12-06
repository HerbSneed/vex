#!/usr /bin/env python3
from menu import *
from ollama_client import chatV1
from chat_history import saveConvo, load_conversations, createNewConversation, loadPastChat
from util import VEX_COLOR, USER_COLOR, colorize

listening = True
userReq = ""
inProgress = False

conversations = load_conversations()

# GREEN: f"\033[32mSelect an option: \033[0m\n"))
# BLUE: "\033[34mUSER\033[0m"

while listening == True:
  userChoice = mainMenu()
  if userChoice == 1:
    conversation = createNewConversation(conversations)

    userReq = (input(f"\n\033[34mLet's get started! What would you like to know?\033[0m\n"))
    
    chatV1(userReq, conversation)
    inProgress = True
    while inProgress == True:
      subChoice = subMenu()
      if subChoice == 1:
        userReq = input(colorize("Enter text: ", USER_COLOR));
        chatV1(userReq, conversation)
      elif subChoice == 2:
        saveConvo(conversations)
        break
  elif userChoice == 2:
      pastChatChoice = pastChatsMenu()
      if pastChatChoice == -1:
        pass
      else:
        pastContent = loadPastChat(pastChatChoice, conversations)
        newUserReg = input("\033[34mEnter text: \033")
        chatV1(newUserReg, pastContent)
        inConvo = True
        while inConvo:
          subChoice = subMenu()
          if subChoice == 1:
            userReq = input("Enter text: ");
            chatV1(userReq, pastContent)
          elif subChoice == 2:
            saveConvo(conversations)
            inConvo = False
  elif userChoice == 3:
    listening = False
    print("Goodbye")
    break
  else:
    print("Invalid Entry, please try again")
      

  

