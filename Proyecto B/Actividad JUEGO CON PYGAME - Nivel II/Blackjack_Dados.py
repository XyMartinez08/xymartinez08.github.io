import pygame
import random
import gif_pygame


# Dimensiones
ANCHO = 640
ALTO = 480

# Colores
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
VERDE = (0, 200, 0)
ROJO = (200, 0, 0)
GRIS_OSCURO = (128, 128, 128)
fondo = pygame.image.load(f"imagenes/fondo.jfif")
fondo = pygame.transform.scale(fondo, (ANCHO, ALTO))
dado_gif = gif_pygame.load("imagenes/dado-animado.gif")

#RGB es el modelo de color más usado en pantallas (monitores, celulares, televisores).
#Se basa en la combinación de rojo, verde y azul en distintas intensidades para formar todos los demás colores.
#RGB(255, 0, 0) → rojo puro
#RGB(0, 255, 0) → verde puro
#RGB(0, 0, 255) → azul puro
#RGB(255, 255, 255) → blanco



# Inicialización de Pygame
pygame.init()
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Blackjack Dados")
reloj = pygame.time.Clock()
fuente = pygame.font.SysFont(None, 36)
icono = pygame.image.load("imagenes/dados/bj.png")
pygame.display.set_icon(icono)

# Carga de imágenes de dados (ajusta la ruta si es necesario)
imagenes_dados = [pygame.image.load(f"imagenes/dados/dado{i}.png") for i in range(1, 7)]


# Variables del juego
jugador_dados = []
cpu_dados = []
jugador_suma = 0
cpu_suma = 0
turno = "jugador"
resultado = ""

dado_animando = False
tiempo_animacion = 0
dado_random = 1
mostrando_resultado = False

cpu_animando = False
tiempo_cpu_animacion = 0

def reiniciar_juego():
    global jugador_dados, cpu_dados, jugador_suma, cpu_suma, turno, resultado, dado_animando, tiempo_animacion, cpu_animando, tiempo_cpu_animacion, dado_random
    jugador_dados = []
    cpu_dados = []
    jugador_suma = 0
    cpu_suma = 0
    turno = "jugador"
    resultado = ""

    dado_animando = False
    tiempo_animacion = 0
    mostrando_resultado = False

    cpu_animando = False
    tiempo_cpu_animacion = 0
    dado_random = 1

#COMPLETAR ESTA FUNCIÓN, DEBE DEVOLVER LA TIRADA DE UN DADO. LUEGO BORRAR LA PALABRA PASS-Completo
def tirar_dado():
    return random.randint(1, 6)


def turno_jugador():
    global jugador_suma, turno, dado_animando, tiempo_animacion, dado_random, jugador_dados
    if jugador_suma < 10 and not dado_animando:
        dado_random = tirar_dado()  # Guardamos el valor pero no lo sumamos todavía
        dado_animando = True
        tiempo_animacion = pygame.time.get_ticks()

    if jugador_suma >= 10:
        turno = "cpu"

def turno_cpu():
    global cpu_suma, turno, cpu_animando, tiempo_cpu_animacion, dado_random, cpu_dados
    if not cpu_animando:
        if cpu_suma < 10:
            debe_tirar = False
            if cpu_suma < 6:
                debe_tirar = True
            elif cpu_suma < 9 and jugador_suma > cpu_suma:
                debe_tirar = random.choice([True, False])

            if debe_tirar:
                dado_random = random.randint(1, 6)
                cpu_animando = True
                tiempo_cpu_animacion = pygame.time.get_ticks()
            else:
                evaluar_ronda()
        else:
            evaluar_ronda()
    else:
        tiempo_actual = pygame.time.get_ticks()
        if tiempo_actual - tiempo_cpu_animacion >= 800:
            cpu_dados.append(dado_random)
            cpu_suma += dado_random
            cpu_animando = False

            if cpu_suma >= 10 or len(cpu_dados) >= 10:
                evaluar_ronda()

#COMPLETAR ESTA FUNCIÓN
def evaluar_ronda():
    global resultado, turno

    
    if jugador_suma > 10 and cpu_suma > 10:
        resultado = "¡Ambos se pasaron! Empate"
    
    elif jugador_suma > 10:
        resultado = "¡Te pasaste de 10! Gana la CPU"
  
    elif cpu_suma > 10:
        resultado = "¡La CPU se pasó! ¡Ganaste!"
   
    elif jugador_suma == cpu_suma:
        resultado = "¡Empate!"
   
    elif jugador_suma > cpu_suma:
        resultado = "¡Felicitaciones, ganaste!"
   
    else:
        resultado = "¡Gana la CPU!"

    #Acá determinar si hubo empate, si alguien ganó quién fue, y si alguien se pasó quién fue.
    #Guardar esta informaciópn en la variable resultado en forma de texto.-completo

    turno = "fin"

def dibujar_dado(x, y, valor, tamaño=60):
    imagen = pygame.transform.scale(imagenes_dados[valor - 1], (tamaño, tamaño))
    pantalla.blit(imagen, (x, y))

def dibujar_juego():

    pantalla.blit(fondo, (0, 0))

    # Dados jugador
    for i, valor in enumerate(jugador_dados):
        dibujar_dado(50 + i*70, 100, valor)

    # Dados CPU
    for i, valor in enumerate(cpu_dados):
        dibujar_dado(50 + i*70, 300, valor)

    # Mostrar animación actual si corresponde
    if turno == "jugador" and dado_animando:

        #Muestra el GIF animado
        dado_gif.render(pantalla, (433, 123))

    elif mostrando_resultado:
        dibujar_dado(433, 123, dado_random, 80)
        
    elif turno == "cpu" and cpu_animando:
        dibujar_dado(ANCHO//2 - 40, 320, dado_random, 80)

    # Mostrar suma
    texto_j = fuente.render(f"Jugador: {jugador_suma}", True, BLANCO)
    texto_c = fuente.render(f"CPU: {cpu_suma}", True, BLANCO)
    pantalla.blit(texto_j, (50, 50))
    pantalla.blit(texto_c, (50, 250))

    # Botones

    # Determinar si el jugador puede interactuar en este exacto momento
    turno_activo = (turno == "jugador" and jugador_suma < 10 and not dado_animando and not mostrando_resultado)

    # Definir colores según si está activo o deshabilitado (gris)
    color_tirar = VERDE if turno_activo else GRIS_OSCURO
    color_plantarse = ROJO if turno_activo else GRIS_OSCURO

    # Botón TIRAR DADO 
    pygame.draw.rect(pantalla, color_tirar, (400, 250, 170, 50), border_radius=15)
    texto = fuente.render("TIRAR DADO", True, BLANCO)
    pantalla.blit(texto, (410, 260))

    # Botón PLANTARSE 
    pygame.draw.rect(pantalla, color_plantarse, (400, 320, 170, 50), border_radius=15)
    texto2 = fuente.render("PLANTARSE", True, BLANCO)
    pantalla.blit(texto2, (410, 330))

    # Resultado final
    if turno == "fin":
        texto_r = fuente.render(resultado, True, BLANCO)
        pantalla.blit(texto_r, (ANCHO//2 - texto_r.get_width()//2, 400))

def manejar_eventos():
    global turno
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            return False
        if evento.type == pygame.MOUSEBUTTONDOWN:
            x, y = evento.pos
            #print(f"Coordenadas - X: {x}, Y: {y}")
            
            # Verificamos si es el turno activo para permitir clics en los botones
            turno_activo = (turno == "jugador" and jugador_suma < 10 and not dado_animando and not mostrando_resultado)
            
            if turno_activo:

                if 400 <= x <= 570 and 250 <= y <= 300:
                    turno_jugador()
                elif 400 <= x <= 570 and 320 <= y <= 370:
                    turno = "cpu"
                    
            if turno == "fin":
                reiniciar_juego()
    return True

def actualizar():
    global dado_animando, tiempo_animacion, turno, jugador_dados, jugador_suma, mostrando_resultado
    tiempo_actual = pygame.time.get_ticks()
    
    if dado_animando:
        # Si pasaron los 2 segundos del GIF
        if tiempo_actual - tiempo_animacion >= 2000:
            dado_animando = False
            mostrando_resultado = True
            tiempo_animacion = pygame.time.get_ticks() # Reiniciamos el timer para el dado quieto
            
    elif mostrando_resultado:
        # Mostramos el dado quieto en el centro durante 800 milisegundos antes de sumarlo arriba
        if tiempo_actual - tiempo_animacion >= 800:
            mostrando_resultado = False
            jugador_dados.append(dado_random)
            jugador_suma += dado_random
            if jugador_suma >= 10:
                turno = "cpu"
                
    elif turno == "cpu":
        turno_cpu()

# Bucle principal del juego
corriendo = True
while corriendo:
    corriendo = manejar_eventos()
    actualizar()
    dibujar_juego()
    pygame.display.flip()
    reloj.tick(30)

pygame.quit()
