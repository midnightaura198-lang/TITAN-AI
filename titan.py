import os
from datetime import datetime

def speak(text):
    print("Titan:", text)
    os.system('termux-tts-speak "' + text + '"')

print("==========================")
print("        TITAN AI")
print("==========================")

name = input("Your name: ")

while True:
    command = input(name + ": ").lower()

    if command == "hello":
        speak("Hello!")

    elif command == "hi":
        speak("Hi!")

    elif command == "hey":
        speak("Hey! কেমন আছো?")

    elif command == "how are you":
        speak("আমি ভালো আছি। তুমি কেমন আছো?")

    elif command == "good morning":
        speak("Good Morning!")

    elif command == "good afternoon":
        speak("Good Afternoon!")

    elif command == "good evening":
        speak("Good Evening!")

    elif command == "good night":
        speak("Good Night! ভালো করে ঘুমিও।")

    elif command == "your name":
        speak("আমার নাম Titan AI.")

    elif command == "my name":
        speak("তোমার নাম " + name)

    elif command == "who are you":
        speak("আমি তোমার AI Assistant.")

    elif command == "who am i":
        speak("তুমি " + name)

    elif command == "time":
        now = datetime.now().strftime("%I:%M %p")
        speak("Current time is " + now)

    elif command == "date":
        today = datetime.now().strftime("%d-%m-%Y")
        speak("Today's date is " + today)

    elif command == "thank you":
        speak("Welcome!")

    elif command == "joke":
        speak("শিক্ষক বললেন পড়াশোনা করো। ছাত্র বলল, গুগল আছে না স্যার!")

    elif command == "python":
        speak("Python একটি জনপ্রিয় Programming Language।")

    elif command == "calculator":
        a = float(input("First number: "))
        op = input("Operator (+ - * /): ")
        b = float(input("Second number: "))

        if op == "+":
            speak("Result is " + str(a + b))
        elif op == "-":
            speak("Result is " + str(a - b))
        elif op == "*":
            speak("Result is " + str(a * b))
        elif op == "/":
            if b != 0:
                speak("Result is " + str(a / b))
            else:
                speak("Cannot divide by zero.")
        else:
            speak("Invalid operator.")

    elif command == "open youtube":
        os.system("termux-open-url https://www.youtube.com")
        speak("Opening YouTube.")

    elif command == "open google":
        os.system("termux-open-url https://www.google.com")
        speak("Opening Google.")

    elif command == "open chatgpt":
        os.system("termux-open-url https://chat.openai.com")
        speak("Opening ChatGPT.")

    elif command == "help":
        speak("Available commands are hello, hi, hey, time, date, calculator, joke, open youtube, open google, open chatgpt, exit.")

    elif command == "exit" or command == "bye":
        speak("Goodbye! Have a nice day.")
        break
   
   
     else:
        speak("Sorry, আমি এই কমান্ডটি বুঝতে পারিনি।")
        import os
os.system("monkey -p com.dts.freefireth -c android.intent.category.LAUNCHER 1")
    # WhatsApp
elif command == "open whatsapp":
    os.system("monkey -p com.whatsapp -c android.intent.category.LAUNCHER 1")

# Instagram
elif command == "open instagram":
    os.system("monkey -p com.instagram.android -c android.intent.category.LAUNCHER 1")

# Facebook
elif command == "open facebook":
    os.system("monkey -p com.facebook.katana -c android.intent.category.LAUNCHER 1")

# Messenger
elif command == "open messenger":
    os.system("monkey -p com.facebook.orca -c android.intent.category.LAUNCHER 1")

# Telegram
elif command == "open telegram":
    os.system("monkey -p org.telegram.messenger -c android.intent.category.LAUNCHER 1")

# X (Twitter)
elif command == "open x":
    os.system("monkey -p com.twitter.android -c android.intent.category.LAUNCHER 1")

# Spotify
elif command == "open spotify":
    os.system("monkey -p com.spotify.music -c android.intent.category.LAUNCHER 1")

# CapCut
elif command == "open capcut":
    os.system("monkey -p com.lemon.lvoverseas -c android.intent.category.LAUNCHER 1")

# Free Fire
elif command == "open free fire":
    os.system("monkey -p com.dts.freefireth -c android.intent.category.LAUNCHER 1")

# BGMI
elif command == "open bgmi":
    os.system("monkey -p com.pubg.imobile -c android.intent.category.LAUNCHER 1")

# Roblox
elif command == "open roblox":
    os.system("monkey -p com.roblox.client -c android.intent.category.LAUNCHER 1")

# Camera
elif command == "open camera":
    os.system("monkey -p com.android.camera -c android.intent.category.LAUNCHER 1")

# Gallery
elif command == "open gallery":
    os.system("monkey -p com.miui.gallery -c android.intent.category.LAUNCHER 1")

# Calculator
elif command == "open calculator":
    os.system("monkey -p com.google.android.calculator -c android.intent.category.LAUNCHER 1")

# Calendar
elif command == "open calendar":
    os.system("monkey -p com.google.android.calendar -c android.intent.category.LAUNCHER 1")

# Clock
elif command == "open clock":
    os.system("monkey -p com.google.android.deskclock -c android.intent.category.LAUNCHER 1")

# Settings
elif command == "open settings":
    os.system("monkey -p com.android.settings -c android.intent.category.LAUNCHER 1")

# Files
elif command == "open files":
    os.system("monkey -p com.google.android.documentsui -c android.intent.category.LAUNCHER 1")

# Play Store
elif command == "open play store":
    os.system("monkey -p com.android.vending -c android.intent.category.LAUNCHER 1")
