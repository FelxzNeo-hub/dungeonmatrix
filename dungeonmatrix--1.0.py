import time
import os
import random
mapa = [
    ["P", "0", "M", "0", "T"],
    ["0", "M", "0", "0", "0"],
    ["T", "0", "0", "M", "0"],
    ["0", "0", "M", "0", "T"],
    ["0", "T", "0", "0", "B"]
]

vida_player = 100
forca_player = 10
pocao_cura = []

linha = 0
coluna = 0

pvivo = True
jogando = True
while jogando:
    os.system('cls' if os.name == 'nt' else 'clear')
    for l in mapa:
        for c in l:
            print(f"[{c}]", end="")
        print()
    comando = input("> > > DUNGEONMATRIX - RPG < < <\n\n    [I] Ver Inventário\n    [W/A/S/D] Movimentos\n    [G] Sair do jogo    \nDigite a sua Acão:\n --> ").upper()
    match comando:
        case "W":
            if linha == 0:
                print("\nLimite do mapa! turno perdido.\n")
                time.sleep(1)
            else:
                mapa[linha][coluna] = "0"
                linha -= 1
                destino = mapa[linha][coluna]
                mapa[linha][coluna] = "P"
        case "S":
            if linha == 4:
                print("\nLimite do mapa! turno perdido.\n")
                time.sleep(1)
            else:
                mapa[linha][coluna] = "0"
                linha += 1
                destino = mapa[linha][coluna]
                mapa[linha][coluna] = "P"
        case "A":
            if coluna == 0:
                print("\nLimite do mapa! turno perdido.\n")
                time.sleep(1)
            else:
                mapa[linha][coluna] = "0"
                coluna -= 1
                destino = mapa[linha][coluna]
                mapa[linha][coluna] = "P"
        case "D":
            if coluna == 4:
                print("\nLimite do mapa! turno perdido.\n")
                time.sleep(1)
            else:
                mapa[linha][coluna] = "0"
                coluna += 1
                destino = mapa[linha][coluna]
                mapa[linha][coluna] = "P"
        case "I":
              print("\nVida: ", vida_player, "\nInventário: ", pocao_cura)
              time.sleep(3)
        case "G":
            ctz = input("tem certeza que deseja sair do jogo? (S/N)\n   --> ").upper()
            if ctz == "N":
                continue
            else:
                break
        case _:
              print("\n\nVocê digitou um comando inválido!\n") 
              time.sleep(1)
    plinha = linha
    pcoluna = coluna
    if destino == "T":
        print(f"\n\nParabéns, você encontrou um tesouro! Adicionado agora ao inventário! \n(I para inventário)\n\n")
        time.sleep(3)
        pocao_cura.append("Poção de Cura")
    elif destino == "M":
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Você encontrou um monstro! prepare-se para lutar")
        time.sleep(2)
        vida_monstro = 45
        ataque_monstro = 10
        while True:
            if vida_monstro <= 0:
                print("\n\nvocê derrotou o inimigo, agora pode seguir com sua jornada!")
                print("por derrotar um inimigo comum, sua força aumentou em 5. parabéns herói!")
                forca_player += 5
                time.sleep(3)
                break
            if vida_player <= 0:
                print("\n\nO herói foi derrotado, morreu em batalha com toda sua honra.")
                pvivo = False
                break
            os.system('cls' if os.name == 'nt' else 'clear')
            print("= " * 15)
            print(f"Seu HP (herói): {vida_player}\nSua força atual: {forca_player} damage")
            print(f"HP do inimigo (monstro comum): {vida_monstro}\nForça do Inimigo: {ataque_monstro} damage")
            print("- " * 8)
            time.sleep(1)
            print("O que você irá fazer diante do monstro?!\n\n1. Ataque com a Espada para matar!")
            print("2. Beber poção de cura!\n3. Defender o ataque dele")
            combate_ato = int(input("escolha: "))
            match combate_ato:
                case 1:
                    print("Você segura sua espada com força, habilidade, e...")
                    chance = random.randint(1, 100)
                    if chance <= 8:
                        time.sleep(1)
                        print("\n❌ Você tentou desferir o golpe, mas o monstro se esquivou! VOCÊ ERROU!!!!!")
                        time.sleep(2)
                        if vida_monstro >= 1:
                            print("- " * 10)
                            time.sleep(1)
                            print("turno inimigo!")
                            time.sleep(1)
                            print(f"ele desfere {ataque_monstro + 10} de dano em você (10 de dano extra)!")
                            vida_player = vida_player - (ataque_monstro + 10)
                            time.sleep(1)
                            print("- " * 10)
                            time.sleep(3)
                    elif chance >= 95:
                        time.sleep(1)
                        print("🔥 Você não apenas o acertou, mas perfurou direto em seu ponto fraco! ACERTO CRÍTICO!!")
                        print(f"Causou {forca_player + 15} de dano no monstro! (15 de dano extra)")
                        vida_monstro = vida_monstro - (forca_player + 15)
                        time.sleep(2)
                        if vida_monstro >= 1:
                            print("- " * 10)
                            time.sleep(1)
                            print("turno inimigo!")
                            time.sleep(1)
                            print(f"ele desfere {ataque_monstro - 10} de dano em você (10 de dano perdido por fraqueza)!")
                            vida_player = vida_player - (ataque_monstro - 10)
                            time.sleep(1)
                            print("- " * 10)
                            time.sleep(3)
                    else:
                        time.sleep(1)
                        print(f"🤺 Você ataca rapidamente, causando {forca_player} de dano no monstro!")
                        vida_monstro -= forca_player
                        time.sleep(2)
                        if vida_monstro >= 1:
                            print("- " * 10)
                            print("turno inimigo!")
                            time.sleep(1)
                            print(f"ele desfere {ataque_monstro} de dano em você!")
                            vida_player = vida_player - (ataque_monstro)
                            time.sleep(1)
                            print("- " * 10)
                            time.sleep(3)
                case 2:
                    if vida_player == 100:
                        print("VIDA CHEIA!")
                    elif len(pocao_cura) <= 0:
                        print("Você não tem nenhuma poção no Inventário!")
                    else:
                        vida_player += 25
                        pocao_cura.pop()
                        if vida_player > 100:
                            vida_player = 100
                        print("bebendo poção...")
                        time.sleep(0.5)
                        print(f"25 HP recuperado! vida atual: {vida_player}")
                    if vida_monstro >= 1:
                            print("- " * 10)
                            time.sleep(1)
                            print("turno inimigo!")
                            time.sleep(1)
                            print(f"ele desfere {ataque_monstro} de dano em você!")
                            vida_player = vida_player - (ataque_monstro)
                            time.sleep(1)
                            print("- " * 10)
                            time.sleep(3)
                case 3:
                    if chance > 30:               
                        print("- " * 10)
                        time.sleep(1)
                        print("turno inimigo!")
                        time.sleep(1)
                        print(f"ele desfere {ataque_monstro - 6} de dano em você!")
                        vida_player = vida_player - (ataque_monstro - 6)
                        time.sleep(1)
                        print("- " * 10)
                        time.sleep(3)
                        print("6 pontos de dano igorados pela defesa!")
                    elif chance >= 60:               
                        print("- " * 10)
                        time.sleep(1)
                        print("turno inimigo!")
                        time.sleep(1)
                        print(f"ele desfere {ataque_monstro - 7} de dano em você!")
                        vida_player = vida_player - (ataque_monstro - 7)
                        time.sleep(1)
                        print("- " * 10)
                        time.sleep(3)
                        print("7 pontos de dano igorados pela defesa!")
                    elif chance >= 90:               
                        print("- " * 10)
                        time.sleep(1)
                        print("turno inimigo!")
                        time.sleep(1)
                        print(f"ele desfere {ataque_monstro - 8} de dano em você!")
                        vida_player = vida_player - (ataque_monstro - 8)
                        time.sleep(1)
                        print("- " * 10)
                        time.sleep(3)
                        print("9 pontos de dano igorados pela defesa!")
                    else:
                        time.sleep(1)
                        print("turno inimigo!")
                        time.sleep(1)
                        print(f"Você esquiva do ataque inimigo, assim, não tomando dano!")
                        time.sleep(2)
                

    elif destino == "B":
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Você encontrou O GRANDE CHEFÃO! prepare-se para lutar")
        time.sleep(2)
        vida_monstro = 100
        ataque_monstro = 25
        while True:
            if vida_monstro <= 0:
                print("\n\nvocê derrotou o Grande Chefão, que nao era tão grande assim pelo visto...\n agora pode seguir com sua jornada...")
                continuar = input("Você quer continuar? (S/N)\n -->").upper()
                match continuar:
                    case "S":
                        print("continuando")
                    case "N":
                        pvivo = False
                        break
                    case _:
                        print("comando inválido, será levado como um 'desejo continuar'.")
                print("por derrotar O GRANDE CHEFÃO, sua força aumentou em 30. parabéns herói!")
                forca_player += 30
                time.sleep(3)
                break
            if vida_player <= 0:
                print("\n\nO herói foi derrotado, morreu em batalha com toda sua honra.")
                pvivo = False
                break
            os.system('cls' if os.name == 'nt' else 'clear')
            print("= " * 15)
            print(f"Seu HP (herói): {vida_player}\nSua força atual: {forca_player} damage")
            print(f"HP do inimigo (GRANDE CHEFÃO): {vida_monstro}\nForça do Inimigo: {ataque_monstro} damage")
            print("- " * 8)
            time.sleep(1)
            print("O que você irá fazer diante do chefão?!\n\n1. Ataque com a Espada para matar!")
            print("2. Beber poção de cura!\n3. Defender o ataque dele")
            combate_ato = int(input("escolha: "))
            match combate_ato:
                case 1:
                    print("Você segura sua espada com força, habilidade, e...")
                    chance = random.randint(1, 100)
                    if chance <= 8:
                        time.sleep(1)
                        print("\n❌ Você tentou desferir o golpe, mas o monstro se esquivou! VOCÊ ERROU!!!!!")
                        time.sleep(2)
                        if vida_monstro >= 1:
                            print("- " * 10)
                            time.sleep(1)
                            print("turno inimigo!")
                            time.sleep(1)
                            print("Deus perdoa, o GRANDE CHEFÃO não. sinta toda sua fúria como punição por errar!")
                            time.sleep(2)
                            print(f"ele desfere {ataque_monstro + 20} de dano em você (20 de dano extra)!")
                            vida_player = vida_player - (ataque_monstro + 20)
                            time.sleep(1)
                            print("- " * 10)
                            time.sleep(3)
                    elif chance >= 95:
                        time.sleep(1)
                        print("🔥 Você não apenas o acertou, mas perfurou direto em seu ponto fraco! ACERTO CRÍTICO!!")
                        print(f"Causou {forca_player + 15} de dano no monstro! (15 de dano extra)")
                        vida_monstro = vida_monstro - (forca_player + 15)
                        time.sleep(2)
                        if vida_monstro >= 1:
                            print("- " * 10)
                            time.sleep(1)
                            print("turno inimigo!")
                            time.sleep(1)
                            print(f"ele desfere {ataque_monstro - 10} de dano em você (10 de dano perdido por fraqueza)!")
                            vida_player = vida_player - (ataque_monstro - 10)
                            time.sleep(1)
                            print("- " * 10)
                            time.sleep(3)
                    else:
                        time.sleep(1)
                        print(f"🤺 Você ataca rapidamente, causando {forca_player} de dano no monstro!")
                        vida_monstro -= forca_player
                        time.sleep(2)
                        if vida_monstro >= 1:
                            print("- " * 10)
                            print("turno inimigo!")
                            time.sleep(1)
                            print(f"ele desfere {ataque_monstro} de dano em você!")
                            vida_player = vida_player - (ataque_monstro)
                            time.sleep(1)
                            print("- " * 10)
                            time.sleep(3)
                case 2:
                    if vida_player == 100:
                        print("VIDA CHEIA!")
                    elif len(pocao_cura) <= 0:
                        print("Você não tem nenhuma poção no Inventário!")
                    else:
                        vida_player += 40
                        pocao_cura.pop()
                        if vida_player > 100:
                            vida_player = 100
                        print("bebendo poção...")
                        time.sleep(0.5)
                        print(f"25 HP recuperado! vida atual: {vida_player}")
                    if vida_monstro >= 1:
                            print("- " * 10)
                            time.sleep(1)
                            print("turno inimigo!")
                            time.sleep(1)
                            print(f"ele desfere {ataque_monstro} de dano em você!")
                            vida_player = vida_player - (ataque_monstro)
                            time.sleep(1)
                            print("- " * 10)
                            time.sleep(3)
                case 3:
                    if chance > 30:               
                        print("- " * 10)
                        time.sleep(1)
                        print("turno inimigo!")
                        time.sleep(1)
                        print(f"ele desfere {ataque_monstro - 5} de dano em você!")
                        vida_player = vida_player - (ataque_monstro - 5)
                        time.sleep(1)
                        print("- " * 10)
                        time.sleep(3)
                        print("5 pontos de dano igorados pela defesa!")
                    elif chance >= 60:               
                        print("- " * 10)
                        time.sleep(1)
                        print("turno inimigo!")
                        time.sleep(1)
                        print(f"ele desfere {ataque_monstro - 10} de dano em você!")
                        vida_player = vida_player - (ataque_monstro - 10)
                        time.sleep(1)
                        print("- " * 10)
                        time.sleep(3)
                        print("10 pontos de dano igorados pela defesa!")
                    elif chance >= 90:               
                        print("- " * 10)
                        time.sleep(1)
                        print("turno inimigo!")
                        time.sleep(1)
                        print(f"ele desfere {ataque_monstro - 15} de dano em você!")
                        vida_player = vida_player - (ataque_monstro - 15)
                        time.sleep(1)
                        print("- " * 10)
                        time.sleep(3)
                        print("15 pontos de dano igorados pela defesa!")
                    else:
                        time.sleep(1)
                        print("turno inimigo!")
                        time.sleep(1)
                        print(f"Você esquiva do ataque inimigo, assim, não tomando dano!")
                        time.sleep(2)
                case 67:
                    print("você usa a habilidade secreca divina do seu clã, desferindo o ataque que custa 33 HP seu, mas da 99 de dano.")
                    time.sleep(2)
                    print("sua espada se move mais rapido que nunca e lança uma onda enorme de energia em forma de chamas roxas.")
                    vida_monstro -= 99
                    print("dano total: 99")
                    time.sleep(2)
                    if vida_monstro == 1:
                        print("- " * 10)
                        print("turno inimigo...")
                        time.sleep(1)
                        print(f"ele desfere... nenhum dano em você. ele esta acabado.\n finalize-o. acabe com seu sofrimento de uma vez.")
                        time.sleep(1)
                        print("- " * 10)
                        time.sleep(5)

                case _:
                    print("comando de combate inexistente! \n(apenas 1, 2 ou 3 são respostas válidas)")
                    time.sleep(2)

    if not pvivo:
        print("JOGO ENCERRADO.")
        break
