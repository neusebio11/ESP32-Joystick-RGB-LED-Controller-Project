from machine import Pin, PWM, UART
from time import ticks_ms, sleep_ms

#uart = UART(1)                         # init with given baudrate
#uart.init("COM3",baudrate=9600, bits=8, parity=None, stop=1) # init with given parameters
uart = UART(1)
uart.init(baudrate=9600, bits=8, parity=None, stop=1, tx=1)

# Definir os LEDs com a funcionalidade PWM
# Podemos variar valor médio da tensão do sinal digital periódico nos LEDs
# de forma a alterar a cor do RGB
led_R = PWM(Pin(21))
led_G = PWM(Pin(22))
led_B = PWM(Pin(19))

# Frequência de PWM dos LEDs
freqPWM = 10000

# Definir a frequência de PWM nos LEDs
led_R.freq(freqPWM)
led_G.freq(freqPWM)
led_B.freq(freqPWM)

# Definir LEDs Vermelho, Amarelo, Verde
led_vermelho = Pin(23, Pin.OUT)
led_amarelo = Pin(4, Pin.OUT)
led_verde = Pin(2, Pin.OUT)

# Definir os botões do joystick
B_cima = Pin(33, Pin.IN, Pin.PULL_UP)
B_baixo = Pin(25, Pin.IN, Pin.PULL_UP)
B_direita = Pin(27, Pin.IN, Pin.PULL_UP)
B_esquerda = Pin(32, Pin.IN, Pin.PULL_UP)
B_pressionar = Pin(26, Pin.IN, Pin.PULL_UP)

# Definir os botões dos modos
botao_Coreografia = Pin(18, Pin.IN, Pin.PULL_UP)
botao_Controlar = Pin(5, Pin.IN, Pin.PULL_UP)

# Função que permite através do valor do duty alterar
# a intensidade dos LEDs, definindo assim a cor do RGB
def cores(r,g,b):
    led_R.duty(r)
    led_G.duty(g)
    led_B.duty(b)

def normal():
    led_vermelho.value(False)
    led_amarelo.value(False)
    led_verde.value(True)

coreografia = 0
modo = 0
t = 750
v = 1

last = ticks_ms()
while True:
    # Testar se os 3 LEDs do RGB estão a funcionar
    now = ticks_ms()
    if now - last<250:
        cores(0,1023,1023)
    if now - last>=250 and now-last<500:
        cores(1023,0,1023)
    if now - last>=500 and now-last<750:
        cores(1023,1023,0)

    if botao_Coreografia.value()==0:
        modo = 1
        #print("Coreografia de Cores")
        #print("coreografia nª {}".format(coreografia))
        sleep_ms(200)
    if botao_Controlar.value()==0:
        modo = 2
        #print("1 cor do RGB para 1 direção do joystick")
        sleep_ms(200)
    if B_pressionar.value()==0:
        modo = 3
        #print("Controlo do rato com joystick")
        sleep_ms(200)


    if modo == 0 and now-last>=750:
        cores(1023,1023,1023)

    if modo == 1:
        if B_direita.value() == 0 and B_cima.value() == 1 and B_baixo.value() == 1:
            coreografia +=1
            if coreografia == 7:
                coreografia = 0
                #print("coreografia nª {}".format(coreografia))
                sleep_ms(300)
            else:
                #print("coreografia nª {}".format(coreografia))
                sleep_ms(300)
        if B_esquerda.value() == 0 and B_cima.value() == 1 and B_baixo.value() == 1:
            coreografia -=1
            if coreografia == -1:
                coreografia = 6
                #print("coreografia nª {}".format(0))
                sleep_ms(300)
            else:
                #print("coreografia nª {}".format(coreografia))
                sleep_ms(300)

        if coreografia == 0:
            cores(1023,1023,1023)

        if coreografia == 1:

            last1 = ticks_ms()
            while True:
                now1 = ticks_ms()
                if now1 - last1<t:
                    cores(0,1023,1023)      #vermelho
                if now1 - last1>=t and now1 - last1<2*t and B_direita.value() == 1:
                    cores(0,850,1023)       #laranja
                if now1 - last1>=2*t and now1 - last1<3*t and B_direita.value() == 1:
                    cores(0,0,1023)         #amarelo
                if now1 - last1>=3*t and now1 - last1<4*t and B_direita.value() == 1:
                    cores(1023,0,1023)      #verde
                if now1 - last1>=4*t and now1 - last1<5*t and B_direita.value() == 1:
                    cores(1023,0,0)         #ciano
                if now1 - last1>=5*t and now1 - last1<6*t and B_direita.value() == 1:
                    cores(1023,1023,0)      #azul
                if now1 - last1>=6*t and now1 - last1<7*t and B_direita.value() == 1:
                    cores(512,1023,900)     #violeta
                if now1 - last1>=7*t and now1 - last1<8*t and B_direita.value() == 1:
                    cores(0,1023,0)         #magenta
                if now1 - last1>=8*t and B_direita.value() == 1:
                    last1 = now1
                if now1 - last1>500 and B_direita.value() == 0 and B_cima.value() == 1 and B_baixo.value() == 1:
                    coreografia = 2
                    #print("coreografia nª {}".format(coreografia))
                    cores(1023,1023,1023)
                    sleep_ms(300)
                    break
                if now1 - last1>500 and B_esquerda.value() == 0 and B_cima.value() == 1 and B_baixo.value() == 1:
                    coreografia = 0
                    cores(1023,1023,1023)
                    sleep_ms(300)
                    break
                if botao_Controlar.value()==0:
                    modo = 2
                    coreografia = 0
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(False)
                    v = 1
                    break
                if botao_Coreografia.value()==0:
                    modo = 1
                    coreografia = 0
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(False)
                    v = 1
                    break
                if B_pressionar.value()==0:
                    modo = 3
                    coreografia = 0
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(False)
                    v = 1
                    break
                if v>0.5 and v<1.5:
                    normal()
                if v==0.25 or v==1.75:
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(True)
                if v==0.50 or v==1.50:
                    led_verde(False)
                    led_amarelo(True)
                    led_vermelho(False)
                if B_baixo.value() == 0 and B_esquerda.value() == 1 and B_direita.value() == 1:
                    coreografia = 1
                    if v<=0.25:
                        #print("velocidade mínima atingida")
                        sleep_ms(500)
                        break
                    if v>0.25:
                        v -= 0.25
                        t = 750/v
                        #print("Velocidade={} \t tempo={}".format(v,t))
                        sleep_ms(300)
                        break

                if B_cima.value() == 0 and B_esquerda.value() == 1 and B_direita.value() == 1:
                    coreografia = 1
                    if v>=1.75:
                        #print("velocidade maxima atingida")
                        sleep_ms(300)
                        break
                    if v<1.75:
                        v += 0.25
                        t = 750/v
                        #print("Velocidade={} \t tempo={}".format(v,t))
                        sleep_ms(300)
                        break

        if coreografia == 2:

            last1 = ticks_ms()
            while True:
                now1 = ticks_ms()
                if now1 - last1<t:
                    cores(0,1023,1023)      #vermelho
                if now1 - last1>=t and now1 - last1<2*t and B_direita.value() == 1:
                    cores(0,850,1023)       #laranja
                if now1 - last1>=2*t and now1 - last1<3*t and B_direita.value() == 1:
                    cores(0,0,1023)         #amarelo
                if now1 - last1>=3*t and now1 - last1<4*t and B_direita.value() == 1:
                    cores(1023,0,1023)      #verde
                if now1 - last1>=4*t and now1 - last1<5*t and B_direita.value() == 1:
                    cores(1023,0,0)         #ciano
                if now1 - last1>=5*t and now1 - last1<6*t and B_direita.value() == 1:
                    cores(1023,1023,0)      #azul
                if now1 - last1>=6*t and now1 - last1<7*t and B_direita.value() == 1:
                    cores(512,1023,900)     #violeta
                if now1 - last1>=7*t and now1 - last1<8*t and B_direita.value() == 1:
                    cores(0,1023,0)         #magenta
                if now1 - last1>=8*t and now1 - last1<9*t and B_direita.value() == 1:
                    cores(0,1023,0)         #magenta
                if now1 - last1>=9*t and now1 - last1<10*t and B_direita.value() == 1:
                    cores(512,1023,900)     #violeta
                if now1 - last1>=10*t and now1 - last1<11*t and B_direita.value() == 1:
                    cores(1023,1023,0)      #azul
                if now1 - last1>=11*t and now1 - last1<12*t and B_direita.value() == 1:
                    cores(1023,0,0)         #ciano
                if now1 - last1>=12*t and now1 - last1<13*t and B_direita.value() == 1:
                    cores(1023,0,1023)      #verde
                if now1 - last1>=13*t and now1 - last1<14*t and B_direita.value() == 1:
                    cores(0,0,1023)         #amarelo
                if now1 - last1>=14*t and now1 - last1<15*t and B_direita.value() == 1:
                    cores(0,850,1023)       #laranja
                if now1 - last1>=15*t and now1 - last1<16*t and B_direita.value() == 1:
                    cores(0,1023,1023)      #vermelho
                if now1 - last1>=16*t and B_direita.value() == 1:
                    last1 = now1
                if now1 - last1>500 and B_direita.value() == 0 and B_cima.value() == 1 and B_baixo.value() == 1:
                    coreografia = 3
                    #print("coreografia nª {}".format(coreografia))
                    sleep_ms(300)
                    cores(1023,1023,1023)
                    break
                if now1 - last1>500 and B_esquerda.value() == 0 and B_cima.value() == 1 and B_baixo.value() == 1:
                    coreografia = 1
                    #print("coreografia nª {}".format(coreografia))
                    sleep_ms(300)
                    cores(1023,1023,1023)
                    break
                if botao_Controlar.value()==0:
                    modo = 2
                    coreografia = 0
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(False)
                    v = 1
                    break
                if botao_Coreografia.value()==0:
                    modo = 1
                    coreografia = 0
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(False)
                    v = 1
                    break
                if B_pressionar.value()==0:
                    modo = 3
                    coreografia = 0
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(False)
                    v = 1
                    break
                if v>0.5 and v<1.5:
                    normal()
                if v==0.25 or v==1.75:
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(True)
                if v==0.50 or v==1.50:
                    led_verde(False)
                    led_amarelo(True)
                    led_vermelho(False)
                if B_baixo.value() == 0 and B_esquerda.value() == 1 and B_direita.value() == 1:
                    coreografia = 2
                    if v<=0.25:
                        #print("velocidade mínima atingida")
                        sleep_ms(300)
                        break
                    if v>0.25:
                        v -= 0.25
                        t = 750/v
                        #print("Velocidade={} \t tempo={}".format(v,t))
                        sleep_ms(300)
                        break
                if B_cima.value() == 0 and B_esquerda.value() == 1 and B_direita.value() == 1:
                    coreografia = 2
                    if v>=1.75:
                        #print("velocidade maxima atingida")
                        sleep_ms(300)
                        break
                    if v<1.75:
                        v += 0.25
                        t = 750/v
                        #print("Velocidade={} \t tempo={}".format(v,t))
                        sleep_ms(300)
                        break
        if coreografia == 3:
            last1 = ticks_ms()
            while True:
                now1 = ticks_ms()
                if now1 - last1<t:
                    cores(0,1023,1023)      #vermelho
                if now1 - last1>=t and now1 - last1<2*t and B_direita.value() == 1:
                    cores(0,0,1023)         #amarelo
                if now1 - last1>=2*t and now1 - last1<3*t and B_direita.value() == 1:
                    cores(1023,0,1023)      #verde
                if now1 - last1>=3*t and B_direita.value() == 1:
                    last1 = now1
                if now1 - last1>500 and B_direita.value() == 0 and B_cima.value() == 1 and B_baixo.value() == 1:
                    coreografia = 4
                    #print("coreografia nª {}".format(coreografia))
                    cores(1023,1023,1023)
                    sleep_ms(300)
                    break
                if now1 - last1>500 and B_esquerda.value() == 0 and B_cima.value() == 1 and B_baixo.value() == 1:
                    coreografia = 2
                    #print("coreografia nª {}".format(coreografia))
                    cores(1023,1023,1023)
                    sleep_ms(300)
                    break
                if botao_Controlar.value()==0:
                    modo = 2
                    coreografia = 0
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(False)
                    v = 1
                    break
                if botao_Coreografia.value()==0:
                    modo = 1
                    coreografia = 0
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(False)
                    v = 1
                    break
                if B_pressionar.value()==0:
                    modo = 3
                    coreografia = 0
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(False)
                    v = 1
                    break
                if v>0.5 and v<1.5:
                    normal()
                if v==0.25 or v==1.75:
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(True)
                if v==0.50 or v==1.50:
                    led_verde(False)
                    led_amarelo(True)
                    led_vermelho(False)
                if B_baixo.value() == 0 and B_esquerda.value() == 1 and B_direita.value() == 1:
                    coreografia = 3
                    if v<=0.25:
                        #print("velocidade mínima atingida")
                        sleep_ms(300)
                        break
                    if v>0.25:
                        v -= 0.25
                        t = 750/v
                        #print("Velocidade={} \t tempo={}".format(v,t))
                        sleep_ms(300)
                        break
                if B_cima.value() == 0 and B_esquerda.value() == 1 and B_direita.value() == 1:
                    coreografia = 3
                    if v>=1.75:
                        #print("velocidade maxima atingida")
                        sleep_ms(300)
                        break
                    if v<1.75:
                        v += 0.25
                        t = 750/v
                        #print("Velocidade={} \t tempo={}".format(v,t))
                        sleep_ms(300)
                        break
        if coreografia == 4:
            last1 = ticks_ms()
            while True:
                now1 = ticks_ms()
                if now1 - last1<t/2:
                    cores(0,1023,1023)      #vermelho
                if now1 - last1>=t/2 and now1 - last1<2*t/2 and B_direita.value() == 1:
                    cores(1023,1023,1023)   #apaga
                if now1 - last1>=2*t/2 and now1 - last1<3*t/2 and B_direita.value() == 1:
                    cores(0,850,1023)       #laranja
                if now1 - last1>=3*t/2 and now1 - last1<4*t/2 and B_direita.value() == 1:
                    cores(1023,1023,1023)   #apaga
                if now1 - last1>=4*t/2 and now1 - last1<5*t/2 and B_direita.value() == 1:
                    cores(0,0,1023)         #amarelo
                if now1 - last1>=5*t/2 and now1 - last1<6*t/2 and B_direita.value() == 1:
                    cores(1023,1023,1023)   #apaga
                if now1 - last1>=6*t/2 and now1 - last1<7*t/2 and B_direita.value() == 1:
                    cores(1023,0,1023)      #verde
                if now1 - last1>=7*t/2 and now1 - last1<8*t/2 and B_direita.value() == 1:
                    cores(1023,1023,1023)   #apaga
                if now1 - last1>=8*t/2 and now1 - last1<9*t/2 and B_direita.value() == 1:
                    cores(1023,0,0)         #ciano
                if now1 - last1>=9*t/2 and now1 - last1<10*t/2 and B_direita.value() == 1:
                    cores(1023,1023,1023)   #apaga
                if now1 - last1>=10*t/2 and now1 - last1<11*t/2 and B_direita.value() == 1:
                    cores(1023,1023,0)      #azul
                if now1 - last1>=11*t/2 and now1 - last1<12*t/2 and B_direita.value() == 1:
                    cores(1023,1023,1023)   #apaga
                if now1 - last1>=12*t/2 and now1 - last1<13*t/2 and B_direita.value() == 1:
                    cores(512,1023,900)     #violeta
                if now1 - last1>=13*t/2 and now1 - last1<14*t/2 and B_direita.value() == 1:
                    cores(1023,1023,1023)   #apaga
                if now1 - last1>=14*t/2 and now1 - last1<15*t/2 and B_direita.value() == 1:
                    cores(0,1023,0)         #magenta
                if now1 - last1>=15*t/2 and now1 - last1<16*t/2 and B_direita.value() == 1:
                    cores(1023,1023,1023)   #apaga
                if now1 - last1>=16*t/2 and B_direita.value() == 1:
                    last1 = now1
                if now1 - last1>500 and B_direita.value() == 0 and B_cima.value() == 1 and B_baixo.value() == 1:
                    coreografia = 5
                    #print("coreografia nª {}".format(coreografia))
                    cores(1023,1023,1023)
                    sleep_ms(300)
                    break
                if now1 - last1>500 and B_esquerda.value() == 0 and B_cima.value() == 1 and B_baixo.value() == 1:
                    coreografia = 3
                    #print("coreografia nª {}".format(coreografia))
                    cores(1023,1023,1023)
                    sleep_ms(300)
                    break
                if botao_Controlar.value()==0:
                    modo = 2
                    coreografia = 0
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(False)
                    v = 1
                    break
                if botao_Coreografia.value()==0:
                    modo = 1
                    coreografia = 0
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(False)
                    v = 1
                    break
                if B_pressionar.value()==0:
                    modo = 3
                    coreografia = 0
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(False)
                    v = 1
                    break
                if v>0.5 and v<1.5:
                    normal()
                if v==0.25 or v==1.75:
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(True)
                if v==0.50 or v==1.50:
                    led_verde(False)
                    led_amarelo(True)
                    led_vermelho(False)
                if B_baixo.value() == 0 and B_esquerda.value() == 1 and B_direita.value() == 1:
                    coreografia = 4
                    if v<=0.25:
                        #print("velocidade mínima atingida")
                        sleep_ms(300)
                        break
                    if v>0.25:
                        v -= 0.25
                        t = 750/v
                        #print("Velocidade={} \t tempo={}".format(v,t))
                        sleep_ms(300)
                        break
                if B_cima.value() == 0 and B_esquerda.value() == 1 and B_direita.value() == 1:
                    coreografia = 4
                    if v>=1.75:
                        #print("velocidade maxima atingida")
                        sleep_ms(300)
                        break
                    if v<1.75:
                        v += 0.25
                        t = 750/v
                        #print("Velocidade={} \t tempo={}".format(v,t))
                        sleep_ms(300)
                        break
        if coreografia == 5:
            last1 = ticks_ms()
            while True:
                now1 = ticks_ms()
                if now1 - last1<t/2:
                    cores(0,1023,1023)      #vermelho
                if now1 - last1>=t/2 and now1 - last1<2*t/2 and B_direita.value() == 1:
                    cores(1023,1023,1023)   #apaga
                if now1 - last1>=2*t/2 and now1 - last1<3*t/2 and B_direita.value() == 1:
                    cores(1023,0,0)         #ciano
                if now1 - last1>=3*t/2 and now1 - last1<4*t/2 and B_direita.value() == 1:
                    cores(1023,1023,1023)   #apaga
                if now1 - last1>=4*t/2 and now1 - last1<5*t/2 and B_direita.value() == 1:
                    cores(1023,0,0)         #ciano
                if now1 - last1>=5*t/2 and now1 - last1<6*t/2 and B_direita.value() == 1:
                    cores(1023,1023,1023)   #apaga
                if now1 - last1>=6*t/2 and now1 - last1<7*t/2 and B_direita.value() == 1:
                    cores(1023,0,0)         #ciano
                if now1 - last1>=7*t/2 and now1 - last1<8*t/2 and B_direita.value() == 1:
                    cores(1023,1023,1023)   #apaga
                if now1 - last1>=8*t/2 and now1 - last1<9*t/2 and B_direita.value() == 1:
                    cores(512,1023,900)     #violeta
                if now1 - last1>=9*t/2 and now1 - last1<10*t/2 and B_direita.value() == 1:
                    cores(1023,1023,1023)   #apaga
                if now1 - last1>=10*t/2 and B_direita.value() == 1:
                    last1 = now1
                if now1 - last1>500 and B_direita.value() == 0 and B_cima.value() == 1 and B_baixo.value() == 1:
                    coreografia = 6
                    #print("coreografia nª {}".format(coreografia))
                    cores(1023,1023,1023)
                    sleep_ms(300)
                    break
                if now1 - last1>500 and B_esquerda.value() == 0 and B_cima.value() == 1 and B_baixo.value() == 1:
                    coreografia = 4
                    #print("coreografia nª {}".format(coreografia))
                    cores(1023,1023,1023)
                    sleep_ms(300)
                    break
                if botao_Controlar.value()==0:
                    modo = 2
                    coreografia = 0
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(False)
                    v = 1
                    break
                if botao_Coreografia.value()==0:
                    modo = 1
                    coreografia = 0
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(False)
                    v = 1
                    break
                if B_pressionar.value()==0:
                    modo = 3
                    coreografia = 0
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(False)
                    v = 1
                    break
                if v>0.5 and v<1.5:
                    normal()
                if v==0.25 or v==1.75:
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(True)
                if v==0.50 or v==1.50:
                    led_verde(False)
                    led_amarelo(True)
                    led_vermelho(False)
                if B_baixo.value() == 0 and B_esquerda.value() == 1 and B_direita.value() == 1:
                    coreografia = 5
                    if v<=0.25:
                        #print("velocidade mínima atingida")
                        sleep_ms(300)
                        break
                    if v>0.25:
                        v -= 0.25
                        t = 750/v
                        #print("Velocidade={} \t tempo={}".format(v,t))
                        sleep_ms(300)
                        break
                if B_cima.value() == 0 and B_esquerda.value() == 1 and B_direita.value() == 1:
                    coreografia = 5
                    if v>=1.75:
                        #print("velocidade maxima atingida")
                        sleep_ms(300)
                        break
                    if v<1.75:
                        v += 0.25
                        t = 750/v
                        #print("Velocidade={} \t tempo={}".format(v,t))
                        sleep_ms(300)
                        break
        if coreografia == 6:
            last1 = ticks_ms()
            while True:
                now1 = ticks_ms()
                if now1 - last1<t:
                    cores(512,1023,900)     #violeta
                if now1 - last1>=2*t/2 and now1 - last1<3*t/2 and B_direita.value() == 1:
                    cores(0,0,1023)         #amarelo
                if now1 - last1>=3*t/2 and now1 - last1<4*t/2 and B_direita.value() == 1:
                    cores(1023,1023,1023)   #apaga
                if now1 - last1>=2*t and now1 - last1<3*t and B_direita.value() == 1:
                    cores(512,1023,900)     #violeta
                if now1 - last1>=6*t/2 and now1 - last1<7*t/2 and B_direita.value() == 1:
                    cores(0,850,1023)       #laranja
                if now1 - last1>=7*t/2 and now1 - last1<8*t/2 and B_direita.value() == 1:
                    cores(1023,1023,1023)   #apaga
                if now1 - last1>=8*t/2 and B_direita.value() == 1:
                    last1 = now1
                if now1 - last1>500 and B_direita.value() == 0 and B_cima.value() == 1 and B_baixo.value() == 1:
                    coreografia = 0
                    #print("coreografia nª {}".format(coreografia))
                    cores(1023,1023,1023)
                    sleep_ms(300)
                    break
                if now1 - last1>500 and B_esquerda.value() == 0 and B_cima.value() == 1 and B_baixo.value() == 1:
                    coreografia = 5
                    #print("coreografia nª {}".format(coreografia))
                    cores(1023,1023,1023)
                    sleep_ms(300)
                    break
                if botao_Controlar.value()==0:
                    modo = 2
                    coreografia = 0
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(False)
                    v = 1
                    break
                if botao_Coreografia.value()==0:
                    modo = 1
                    coreografia = 0
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(False)
                    v = 1
                    break
                if B_pressionar.value()==0:
                    modo = 3
                    coreografia = 0
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(False)
                    v = 1
                    break
                if v>0.5 and v<1.5:
                    normal()
                if v==0.25 or v==1.75:
                    led_verde(False)
                    led_amarelo(False)
                    led_vermelho(True)
                if v==0.50 or v==1.50:
                    led_verde(False)
                    led_amarelo(True)
                    led_vermelho(False)
                if B_baixo.value() == 0 and B_esquerda.value() == 1 and B_direita.value() == 1:
                    coreografia = 6
                    if v<=0.25:
                        #print("velocidade mínima atingida")
                        sleep_ms(300)
                        break
                    if v>0.25:
                        v -= 0.25
                        t = 750/v
                        #print("Velocidade={} \t tempo={}".format(v,t))
                        sleep_ms(300)
                        break
                if B_cima.value() == 0 and B_esquerda.value() == 1 and B_direita.value() == 1:
                    coreografia = 6
                    if v>=1.75:
                        #print("velocidade maxima atingida")
                        sleep_ms(300)
                        break
                    if v<1.75:
                        v += 0.25
                        t = 750/v
                        #print("Velocidade={} \t tempo={}".format(v,t))
                        sleep_ms(300)
                        break
    if modo == 2:
        # Definir a cor do RGB para as diferentes posições do joystick
        # Como os LEDs são ativados em High então o valor máximo da tensão nos LEDs ocorre
        # para o valor do duty 0 e o valor nulo da tensão ocorre para o valor do duty 1023
        if B_cima.value() == 0 and B_direita.value() == 1 and B_esquerda.value() == 1:
            cores(0,1023,1023)      #vermelho

        if B_cima.value() == 0 and B_direita.value() == 0:
            cores(0,850,1023)       #laranja

        if B_direita.value() == 0 and B_baixo.value() == 1 and B_cima.value() == 1:
            cores(0,0,1023)         #amarelo

        if B_direita.value() == 0 and B_baixo.value() == 0:
            cores(1023,0,1023)      #verde

        if B_baixo.value() == 0 and B_direita.value() == 1 and B_esquerda.value() == 1:
            cores(1023,0,0)         #ciano

        if B_baixo.value() == 0 and B_esquerda.value() == 0:
            cores(1023,1023,0)      #azul

        if B_esquerda.value() == 0 and B_baixo.value() == 1 and B_cima.value() == 1:
            cores(512,1023,900)     #violeta

        if B_esquerda.value() == 0 and B_cima.value() == 0:
            cores(0,1023,0)         #magenta

        # na posição central do joystick o LED RGB apaga
        if B_cima.value()+B_baixo.value()+B_esquerda.value()+B_direita.value() == 4 and now-last>=750:
            cores(1023,1023,1023)
    if modo == 3:
        if B_cima.value() == 0 and B_direita.value() == 1 and B_esquerda.value() == 1:
            cores(0,1023,1023)      #vermelho
            uart.write("0")
        if B_cima.value() == 0 and B_direita.value() == 0:
            cores(0,850,1023)       #laranja
            uart.write("1")
        if B_direita.value() == 0 and B_baixo.value() == 1 and B_cima.value() == 1:
            cores(0,0,1023)         #amarelo
            uart.write("2")
        if B_direita.value() == 0 and B_baixo.value() == 0:
            cores(1023,0,1023)      #verde
            uart.write("3")
        if B_baixo.value() == 0 and B_direita.value() == 1 and B_esquerda.value() == 1:
            cores(1023,0,0)         #ciano
            uart.write("4")
        if B_baixo.value() == 0 and B_esquerda.value() == 0:
            cores(1023,1023,0)      #azul
            uart.write("5")
        if B_esquerda.value() == 0 and B_baixo.value() == 1 and B_cima.value() == 1:
            cores(512,1023,900)     #violeta
            uart.write("6")
        if B_esquerda.value() == 0 and B_cima.value() == 0:
            cores(0,1023,0)         #magenta
            uart.write("7")
