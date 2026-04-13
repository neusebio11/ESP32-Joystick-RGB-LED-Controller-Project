import mouse, sys
import time
import serial
#from mouse import drag

#mouse.FAILSAFE=False
rececao=serial.Serial("COM3", baudrate=9600, bytesize=8, stopbits=1, timeout=0.5)  #Specify the correct COM port
time.sleep(1)                             #delay of 1 second

while 1:
    data=str(rececao.readline(1))
    print(data)
    x=1
    y=-1
    if data=="b'0'":
      (X,Y)=mouse.get_position()        #read the cursor's current position

      mouse.move(X,Y+y)    #move cursor to desired position
      #mouse.drag(0,0,0,-y,absolute=False,duration=0)
    elif data=="b'1'":
        (X,Y)=mouse.get_position()        #read the cursor's current position

        mouse.move(X+x,Y+y)    #move cursor to desired position


    elif data=="b'2'":
        (X,Y)=mouse.get_position()        #read the cursor's current position

        mouse.move(X+x,Y)    #move cursor to desired position

    elif data=="b'3'":
        (X,Y)=mouse.get_position()        #read the cursor's current position

        mouse.move(X+x,Y-y)    #move cursor to desired position

    elif data=="b'4'":
        (X,Y)=mouse.get_position()        #read the cursor's current position

        mouse.move(X,Y-y)    #move cursor to desired position

    elif data=="b'5'":
        (X,Y)=mouse.get_position()        #read the cursor's current position

        mouse.move(X-x,Y-y)    #move cursor to desired position

    elif data=="b'6'":
        (X,Y)=mouse.get_position()        #read the cursor's current position

        mouse.move(X-x,Y)    #move cursor to desired position

    elif data=="b'7'":
        (X,Y)=mouse.get_position()        #read the cursor's current position

        mouse.move(X-x,Y+y)    #move cursor to desired position
