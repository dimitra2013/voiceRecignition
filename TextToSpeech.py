import pyttsx3

def speak(text,speed,voiceIndex):

    engine = pyttsx3.init()


    rate = engine.getProperty('rate')
    engine.setProperty('rate', speed)

    engine.setProperty('volume', 1)

    fones = engine.getProperty('voices')
    if 0 <= voiceIndex <= len(fones):
        engine.setProperty('voice', fones[voiceIndex].id)

    engine.say(text)
    engine.runAndWait()

enginetemp = pyttsx3.init()
fones = enginetemp.getProperty('voices')

print("Available voices: ")
for i,v in enumerate(fones):
    print(i, "-", v.name)


speed = int(input("Tell me your dream speed (-500 , 500)"))
usertext = input("Tell me what to say")
voicechoice = int(input("Tell me your dream voice (0 , 1)"))
speak(usertext,speed,voicechoice)



