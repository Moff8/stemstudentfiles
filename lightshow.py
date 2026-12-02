from gpiozero import LED, MCP3008
from time import sleep
red1 = LED(5)
red2 = LED(6)
amber1 = LED(13)
amber2 = LED(19)
green1 = LED(26)
green2 = LED(18)
pot = MCP3008(channel=0)

beat=(pot.value*0.5)

def startbeat():
    red1.off()
    sleep(beat)
    red1.on()
    sleep(beat)
    red1.off()
    

def redsflash():
    red1.off()
    red2.off()
    sleep(beat)
    red1.on()
    red2.on()
    sleep(beat)
    red1.off()
    red2.off()

def amberflash():
    amber1.off()
    amber2.off()
    sleep(beat)
    amber1.on()
    amber2.on()
    sleep(beat)
    amber1.off()
    amber2.off()
    
def greenflash():
    green1.off()
    green2.off()
    sleep(beat)
    green1.on()
    green2.on()
    sleep(beat)
    green1.off()
    green2.off()

def firstflash():
    red1.off()
    amber1.off()
    green1.off()
    sleep(beat)
    red1.on()
    amber1.on()
    green1.on()
    sleep(beat)
    red1.off()
    amber1.off()
    green1.off()

    
def allflash():
    for x in range(4):
        red1.off()
        amber1.off()
        green1.off()
        red2.off()
        amber2.off()
        green2.off()
        sleep(beat)
        red1.on()
        amber1.on()
        green1.on()
        red2.on()
        amber2.on()
        green2.on()
        sleep(beat)
        red1.off()
        amber1.off()
        green1.off()
        red2.off()
        amber2.off()
        green2.off()
def boing():
    
    red1.off()
    amber1.off()
    green1.off()
    red2.off()
    amber2.off()
    green2.off()
    sleep(beat)
    red1.on()
    sleep(0.1)
    red2.on()
    sleep(0.1)
    amber1.on()
    sleep(0.1)
    red1.off()
    sleep(0.1)
    amber2.on()
    sleep(0.1)
    red2.off()
    sleep(0.1)
    green1.on()
    sleep(0.1)
    amber1.off()
    sleep(0.1)
    green2.on()
    sleep(0.1)
    amber2.off()
    

try:
    for x in range(5):
        startbeat()
        boing()
    while True:
        beat=pot.value
        print(f"Beat: {int(pot.value*200)}")
        lightshow = redsflash(),redsflash(),amberflash(),firstflash(),amberflash(),allflash(),
        for x in range(3):
            greenflash(),
        boing()
        lightshow

except(KeyboardInterrupt):
    red1.off()
    amber1.off()
    green1.off()
    red2.off()
    amber2.off()
    green2.off()
    