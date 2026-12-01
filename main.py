from machine import Pin
from time import sleep

led = Pin(17, Pin.OUT)

while True:
    choice = input("Enter 1 to ON, 0 to OFF: ")

    if choice == '1':
        led.value(1)
        print("LED is ON")

    elif choice == '0':
        led.value(0)
        print("LED is OFF")

    else:
        print("Invalid input! Enter 1 or 0.")
