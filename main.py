import sys
sys.path.append("utils/func")
sys.path.append("utils/tools")

from funcoes import Jogo, Placar
from errors import NumeroForaIntervaloError


import pygame
pygame.init()

def desenhar_botao(tela, rect, cor_hover, texto, fonte, mouse_pos):

    borda = pygame.Rect(rect.x - 4, rect.y - 4, rect.width + 8, rect.height + 8)
    pygame.draw.rect(tela, (100, 50, 10), borda, border_radius=6)

    dourado = pygame.Rect(rect.x - 2, rect.y - 2, rect.width + 4, rect.height + 4)
    pygame.draw.rect(tela, (200, 150, 30), dourado, border_radius=5)

    cor = cor_hover if rect.collidepoint(mouse_pos) else (210, 110, 30)
    pygame.draw.rect(tela, cor, rect, border_radius=4)

    surface = fonte.render(texto, True, (30, 25, 20))
    surface_rect = surface.get_rect(center=rect.center)
    tela.blit(surface, surface_rect)

tela = pygame.display.set_mode((400, 600))

background = pygame.image.load("background.png")
background = pygame.transform.scale(background, (400, 600))


clock = pygame.time.Clock()

fonte_titulo = pygame.font.Font("VCR_OSD_MONO_1.001.ttf", 40)
fonte_dif    = pygame.font.Font("VCR_OSD_MONO_1.001.ttf", 23)
fonte_opc    = pygame.font.Font("VCR_OSD_MONO_1.001.ttf", 20)
fonte_dicas = pygame.font.Font("VCR_OSD_MONO_1.001.ttf", 13)

rect_botao_voltar = pygame.Rect(35, 30, 30, 30)

rect_botao_jogar = pygame.Rect(0, 0, 110, 44)
rect_botao_jogar.center = (tela.get_width() // 2, 260)

rect_botao_sair = pygame.Rect(0, 0, 110, 44)
rect_botao_sair.center = (tela.get_width() // 2, 330)

rect_botao_facil = pygame.Rect(0, 0, 110, 44)
rect_botao_facil.center = (tela.get_width() // 2, 260)

rect_botao_medio = pygame.Rect(0, 0, 110, 44)
rect_botao_medio.center = (tela.get_width() // 2, 330)

rect_botao_dificil = pygame.Rect(0, 0, 110, 44)
rect_botao_dificil.center = (tela.get_width() // 2, 410)

COR_NORMAL = (210, 110, 30)   
COR_HOVER  = (230, 140, 50)   

BRANCO = (255, 255, 255)
PRETO  = (0, 0, 0)
AZUL   = (40, 70, 200)
ESCURO = (15, 15, 20) 

telas = 1

jogo = None
placar = Placar()
dificuldade = 0
rodando = True
input_jogador = ""
mensagem = ""
game_over = False

while rodando:
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            rodando = False

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                telas -= 1
                if telas < 1:
                    rodando = False

            if telas == 3:
                if evento.key == pygame.K_RETURN:
                    if input_jogador != "":
                        palpite = int(input_jogador)
                        input_jogador = ""

                        if palpite < 1 or palpite > jogo.limite:
                            mensagem = f"Digite entre 1 e {jogo.limite}!"

                        elif palpite == jogo.numero_sec:
                            jogo.registrarpalpite(palpite)
                            placar.atualizar(dificuldade, jogo.tentativas)
                            mensagem = f"Acertou em {jogo.tentativas} tentativa(s)!"
                            game_over = True
                            telas = 4

                        elif jogo.tentativas >= jogo.tentativas_max - 1:
                            jogo.registrarpalpite(palpite)
                            mensagem = "Sem tentativas restantes!"
                            game_over = True
                            telas = 5

                        else:
                            jogo.registrarpalpite(palpite)
                            mensagem = jogo.dicas(palpite)

                elif evento.key == pygame.K_BACKSPACE:
                    input_jogador = input_jogador[:-1]

                elif evento.unicode.isdigit():
                    input_jogador += evento.unicode

        if evento.type == pygame.MOUSEBUTTONDOWN:

            if telas == 1:
                if rect_botao_jogar.collidepoint(evento.pos):
                    telas = 2
                if rect_botao_sair.collidepoint(evento.pos):
                    rodando = False

            elif telas == 2:
                if rect_botao_voltar.collidepoint(evento.pos):
                    telas -= 1
                if rect_botao_facil.collidepoint(evento.pos):
                    jogo = Jogo(50, 5)
                    dificuldade = 1
                    telas = 3
                if rect_botao_medio.collidepoint(evento.pos):
                    jogo = Jogo(100, 10)
                    dificuldade = 2
                    telas = 3
                if rect_botao_dificil.collidepoint(evento.pos):
                    jogo = Jogo(200, 15)
                    dificuldade = 3
                    telas = 3

            elif telas == 3:
                if rect_botao_voltar.collidepoint(evento.pos):
                    telas -= 1
                    mensagem = ""
                    input_jogador = ""

            elif telas == 4 or telas == 5:
                if rect_botao_jogar.collidepoint(evento.pos):
                    telas = 2
                    mensagem = ""
                    input_jogador = ""
                    game_over = False
                if rect_botao_sair.collidepoint(evento.pos):
                    rodando = False

    mouse_pos = pygame.mouse.get_pos()

    if rect_botao_jogar.collidepoint(mouse_pos):
        cor_jogar = COR_HOVER
    else:
        cor_jogar = COR_NORMAL

    if rect_botao_sair.collidepoint(mouse_pos):
        cor_sair = COR_HOVER
    else:
        cor_sair = COR_NORMAL

    if rect_botao_voltar.collidepoint(mouse_pos):
        cor_voltar = COR_HOVER
    else:
        cor_voltar = COR_NORMAL

    if telas == 1:
        tela.blit(background, (0, 0))


        titulo = fonte_titulo.render("Numbering!", True, BRANCO)
        rect_titulo = titulo.get_rect(center=(tela.get_width() // 2, 150))
        tela.blit(titulo, rect_titulo)

        desenhar_botao(tela, rect_botao_jogar, COR_HOVER, "Jogar", fonte_opc, mouse_pos)
        desenhar_botao(tela, rect_botao_sair,  COR_HOVER, "Sair",  fonte_opc, mouse_pos)

    elif telas == 2:
        tela.blit(background, (0, 0))

        titulo = fonte_dif.render("Escolha a dificuldade:", True, BRANCO)
        rect_titulo = titulo.get_rect(center=(tela.get_width() // 2, 150))
        tela.blit(titulo, rect_titulo)

        desenhar_botao(tela, rect_botao_voltar, COR_HOVER, "<", fonte_opc, mouse_pos)
        desenhar_botao(tela, rect_botao_facil, COR_HOVER, "Fácil", fonte_opc, mouse_pos)
        desenhar_botao(tela, rect_botao_medio, COR_HOVER, "Médio", fonte_opc, mouse_pos)
        desenhar_botao(tela, rect_botao_dificil, COR_HOVER, "Difícil", fonte_opc, mouse_pos)

    elif telas == 3:
        tela.blit(background, (0, 0))

        nomes = {1: "Fácil", 2: "Médio", 3: "Difícil"}
        titulo = fonte_dif.render(nomes[dificuldade], True, BRANCO)
        tela.blit(titulo, titulo.get_rect(center=(tela.get_width() // 2, 80)))

        restantes = jogo.tentativas_max - jogo.tentativas
        info = fonte_opc.render(f"Tentativas: {restantes}", True, BRANCO)
        tela.blit(info, info.get_rect(center=(tela.get_width() // 2, 140)))

        hist = fonte_opc.render(str(jogo.historico), True, BRANCO)
        tela.blit(hist, hist.get_rect(center=(tela.get_width() // 2, 200)))

        partes = mensagem.split(" | ")
        if len(partes) == 2:
            linha1 = fonte_dicas.render(partes[0], True, BRANCO)
            linha2 = fonte_dicas.render(partes[1], True, BRANCO)
            tela.blit(linha1, linha1.get_rect(center=(tela.get_width() // 2, 350)))
            tela.blit(linha2, linha2.get_rect(center=(tela.get_width() // 2, 380)))
        else:
            dica = fonte_dicas.render(mensagem, True, BRANCO)
            tela.blit(dica, dica.get_rect(center=(tela.get_width() // 2, 360)))

        # campo de input
        campo = fonte_opc.render(f"> {input_jogador}_", True, BRANCO)
        tela.blit(campo, campo.get_rect(center=(tela.get_width() // 2, 300)))

        # botão voltar
        desenhar_botao(tela, rect_botao_voltar, COR_HOVER, "<", fonte_opc, mouse_pos)

    elif telas == 4:
        tela.blit(background, (0, 0))

        titulo = fonte_titulo.render("Vitória!", True, BRANCO)
        tela.blit(titulo, titulo.get_rect(center=(tela.get_width() // 2, 150)))

        info = fonte_opc.render(mensagem, True, BRANCO)
        tela.blit(info, info.get_rect(center=(tela.get_width() // 2, 200)))

        desenhar_botao(tela, rect_botao_jogar, COR_HOVER, "Jogar dnv", fonte_opc, mouse_pos)
        desenhar_botao(tela, rect_botao_sair, COR_HOVER, "Sair", fonte_opc, mouse_pos)

    elif telas == 5:
        tela.blit(background, (0, 0))

        titulo = fonte_titulo.render("Derrota!", True, BRANCO)
        tela.blit(titulo, titulo.get_rect(center=(tela.get_width() // 2, 150)))

        info = fonte_opc.render(mensagem, True, BRANCO)
        tela.blit(info, info.get_rect(center=(tela.get_width() // 2, 200)))

        segredo = fonte_opc.render(f"Era: {jogo.numero_sec}", True, BRANCO)
        tela.blit(segredo, segredo.get_rect(center=(tela.get_width() // 2, 310)))

        desenhar_botao(tela, rect_botao_jogar, COR_HOVER, "Jogar dnv", fonte_opc, mouse_pos)
        desenhar_botao(tela, rect_botao_sair, COR_HOVER, "Sair", fonte_opc, mouse_pos)
        
    
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()