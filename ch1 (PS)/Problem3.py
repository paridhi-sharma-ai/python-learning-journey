# Ques= Install an external module and use it to perform an operation of your interest.
import pyttsx3
engine = pyttsx3.init()
# For Mac, if you face error related to "pyobjc" when running the init() method
# install 9.0.1 version of pyobjc : "pip install pyobjc>=9.0.1"
engine.say("Hey You can do it You can do everything which you want in your life")
engine.runAndWait()