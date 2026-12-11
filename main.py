import random
import time


def escrever_lento(texto, atraso=0.02):
    for letra in texto:
        print(letra, end="", flush=True)
        time.sleep(atraso)
    print()


class Jogador:
    def __init__(self, nome, classe):
        self.nome = nome
        self.classe = classe
        self.nivel = 1
        self.xp = 0
        self.xp_prox_nivel = 50
        self.ouro = 35
        self.pocoes_vida = 2
        self.pocoes_mana = 1
        self.sangrando = 0

        if classe == "Guerreiro":
            self.hp_max = 130
            self.mp_max = 35
            self.vigor_max = 100
            self.ataque = 16
            self.defesa = 7
            self.critico = 0.15
            self.habilidade = "Golpe Sísmico (Atordoa)"
        elif classe == "Mago":
            self.hp_max = 85
            self.mp_max = 90
            self.vigor_max = 70
            self.ataque = 11
            self.defesa = 3
            self.critico = 0.12
            self.habilidade = "Chama Infernal (Queima)"
        else:  # Ladino
            self.hp_max = 100
            self.mp_max = 55
            self.vigor_max = 110
            self.ataque = 18
            self.defesa = 4
            self.critico = 0.32
            self.habilidade = "Corte Arterial (Sangra)"

        self.hp = self.hp_max
        self.mp = self.mp_max
        self.vigor = self.vigor_max

    def esta_vivo(self):
        return self.hp > 0

    def ganhar_xp(self, quantidade):
        self.xp += quantidade
        print(f"✨ Você absorveu {quantidade} de XP!")
        while self.xp >= self.xp_prox_nivel:
            self.subir_nivel()

    def subir_nivel(self):
        self.nivel += 1
        self.xp -= self.xp_prox_nivel
        self.xp_prox_nivel = int(self.xp_prox_nivel * 1.5)
        self.hp_max += 22
        self.mp_max += 12
        self.vigor_max += 10
        self.ataque += 4
        self.defesa += 2
        self.hp = self.hp_max
        self.mp = self.mp_max
        self.vigor = self.vigor_max
        print(f"\n🔥 NÍVEL {self.nivel} ALCANÇADO! Seus sentidos estão mais aguçados.")
        print("Vida, Mana e Vigor completamente restaurados!\n")

    def mostrar_status(self):
        print("\n" + "═" * 46)
        print(f"🧙 {self.nome} | {self.classe} (Nível {self.nivel})")
        print(f"❤️  HP: {self.hp}/{self.hp_max}  |  💧 MP: {self.mp}/{self.mp_max}  |  ⚡ Vigor: {self.vigor}/{self.vigor_max}")
        print(f"⚔️  Ataque: {self.ataque} |  🛡️  Defesa: {self.defesa} | 🎯 Crítico: {int(self.critico * 100)}%")
        print(f"⭐ XP: {self.xp}/{self.xp_prox_nivel} | 💰 Ouro: {self.ouro}")
        print(f"🧪 Poções -> Vida: {self.pocoes_vida} | Mana: {self.pocoes_mana}")
        print("═" * 46 + "\n")


class Inimigo:
    def __init__(self, nome, descricao, hp, ataque, defesa, xp_recompensa, ouro_recompensa):
        self.nome = nome
        self.descricao = descricao
        self.hp = hp
        self.hp_max = hp
        self.ataque = ataque
        self.defesa = defesa
        self.xp_recompensa = xp_recompensa
        self.ouro_recompensa = ouro_recompensa
        self.carregando_golpe = False
        self.atordoado = False
        self.queimando = 0
        self.sangrando = 0

    def esta_vivo(self):
        return self.hp > 0


def gerar_inimigo(nivel_jogador):
    inimigos = [
        ("Goblin Carniceiro", "Um criatura ágil com adagas enferrujadas e olhar faminto.", 50, 11, 2, 22, 16),
        ("Lobo das Sombras", "Seus olhos amarelos brilham na escuridão enquanto rosna baixo.", 62, 14, 3, 28, 20),
        ("Cavaleiro Esqueleto", "Veste uma armadura partida e arrasta uma espada pesada.", 80, 16, 6, 38, 28),
        ("Orc Berserker", "Coberto de cicatrizes de guerra, respira com fúria incontrolável.", 105, 21, 6, 55, 45),
    ]
    limite = min(len(inimigos), nivel_jogador + 1)
    base = random.choice(inimigos[:limite])
    fator = 1 + (nivel_jogador - 1) * 0.16
    return Inimigo(
        nome=base[0],
        descricao=base[1],
        hp=int(base[2] * fator),
        ataque=int(base[3] * fator),
        defesa=int(base[4] * fator),
        xp_recompensa=int(base[5] * fator),
        ouro_recompensa=int(base[6] * fator),
    )


def combate(jogador, inimigo):
    jogador.vigor = jogador.vigor_max
    jogador.sangrando = 0

    print("\n" + "─" * 46)
    escrever_lento(f"⚠️  PERIGO! Um {inimigo.nome} bloqueia seu caminho!")
    print(f"📖 {inimigo.descricao}")
    print("─" * 46)

    while jogador.esta_vivo() and inimigo.esta_vivo():
        if jogador.sangrando > 0:
            dano_sangue = max(3, int(jogador.hp_max * 0.05))
            jogador.hp = max(0, jogador.hp - dano_sangue)
            jogador.sangrando -= 1
            print(f"🩸 Seu ferimento sangra! Você perdeu {dano_sangue} de HP.")
            if not jogador.esta_vivo():
                break

        if inimigo.queimando > 0:
            dano_fogo = 8 + jogador.nivel * 2
            inimigo.hp = max(0, inimigo.hp - dano_fogo)
            inimigo.queimando -= 1
            print(f"🔥 As chamas queimam {inimigo.nome} causando {dano_fogo} de dano!")

        if inimigo.sangrando > 0:
            dano_corte = 6 + jogador.nivel * 2
            inimigo.hp = max(0, inimigo.hp - dano_corte)
            inimigo.sangrando -= 1
            print(f"🩸 {inimigo.nome} perde {dano_corte} de HP por hemorragia!")

        if not inimigo.esta_vivo():
            break

        if inimigo.carregando_golpe:
            print(f"\n🚨 ALERTA: {inimigo.nome} está concentrando força para um GOLPE DEVASTADOR!")

        print(f"\n❤️ HP: {jogador.hp}/{jogador.hp_max} | 💧 MP: {jogador.mp}/{jogador.mp_max} | ⚡ Vigor: {jogador.vigor}/{jogador.vigor_max}")
        print(f"👹 {inimigo.nome}: {inimigo.hp}/{inimigo.hp_max} HP")
        print(f"\n[1] Atacar (15 Vigor)  [2] {jogador.habilidade} (15 MP)")
        print("[3] Defender (+30 Vigor, -50% dano)  [4] Poção  [5] Fugir")

        acao = input("Sua decisão: ").strip()
        defendendo = False

        if acao == "1":
            if jogador.vigor < 15:
                print("😮‍💨 Você está exausto demais para atacar! Precisa defender para recuperar fôlego.")
                continue
            jogador.vigor -= 15
            dano = max(2, jogador.ataque + random.randint(-3, 4) - inimigo.defesa)
            if random.random() < jogador.critico:
                dano = int(dano * 1.7)
                print("💥 ACERTO CRÍTICO NO PONTO FRACO!")
            inimigo.hp = max(0, inimigo.hp - dano)
            print(f"🗡️  Você golpeia {inimigo.nome} e causa {dano} de dano!")

        elif acao == "2":
            if jogador.mp < 15:
                print("❌ Mana insuficiente! Você hesita e perde a abertura.")
            else:
                jogador.mp -= 15
                if jogador.classe == "Guerreiro":
                    dano = max(3, int(jogador.ataque * 1.6) - inimigo.defesa)
                    inimigo.hp = max(0, inimigo.hp - dano)
                    inimigo.atordoado = True
                    inimigo.carregando_golpe = False
                    print(f"🔨 Você desfere um Golpe Sísmico ({dano} dano) e ATORDOA {inimigo.nome}!")
                elif jogador.classe == "Mago":
                    dano = max(4, int(jogador.ataque * 2.1) - (inimigo.defesa // 2))
                    inimigo.hp = max(0, inimigo.hp - dano)
                    inimigo.queimando = 2
                    print(f"🔥 Você conjura Chama Infernal ({dano} dano) e incendeia o inimigo por 2 turnos!")
                else:  # Ladino
                    dano = max(3, int(jogador.ataque * 1.7) - inimigo.defesa)
                    inimigo.hp = max(0, inimigo.hp - dano)
                    inimigo.sangrando = 3
                    print(f"🗡️  Você aplica um Corte Arterial ({dano} dano) causando sangramento por 3 turnos!")

        elif acao == "3":
            defendendo = True
            jogador.vigor = min(jogador.vigor_max, jogador.vigor + 30)
            if jogador.classe == "Mago":
                jogador.mp = min(jogador.mp_max, jogador.mp + 10)
                print("🛡️  Você ergue uma barreira arcana, recupera 30 de Vigor e 10 de MP!")
            else:
                print("🛡️  Você assume postura defensiva, recupera 30 de Vigor e prepara o escudo!")

        elif acao == "4":
            print(f"\n[1] Poção de Vida ({jogador.pocoes_vida})  [2] Poção de Mana ({jogador.pocoes_mana})  [3] Voltar")
            tipo = input("Escolha: ").strip()
            if tipo == "1" and jogador.pocoes_vida > 0:
                jogador.pocoes_vida -= 1
                cura = 50
                jogador.hp = min(jogador.hp_max, jogador.hp + cura)
                jogador.sangrando = 0
                print(f"🧪 Você bebe a poção: +{cura} HP e sangramento estancado!")
            elif tipo == "2" and jogador.pocoes_mana > 0:
                jogador.pocoes_mana -= 1
                jogador.mp = min(jogador.mp_max, jogador.mp + 45)
                print("💧 Você bebe a poção de mana: +45 MP!")
            else:
                print("❌ Item indisponível.")
                continue

        elif acao == "5":
            chance_fuga = 0.75 if jogador.classe == "Ladino" else 0.45
            if random.random() < chance_fuga:
                print("🏃 Você lança poeira nos olhos do inimigo e escapa nas sombras!")
                return False
            else:
                print("❌ Você tenta recuar, mas o inimigo bloqueia sua saída!")
        else:
            print("Comando inválido.")
            continue

        if inimigo.esta_vivo():
            time.sleep(0.6)
            if inimigo.atordoado:
                print(f"💫 {inimigo.nome} está atordoado e perde o turno tentando se recuperar!\n")
                inimigo.atordoado = False
                continue

            if inimigo.carregando_golpe:
                dano_bruto = int(inimigo.ataque * 1.9) + random.randint(0, 4)
                inimigo.carregando_golpe = False
                tipo_ataque = "GOLPE DEVASTADOR"
            else:
                if random.random() < 0.25 and inimigo.hp > inimigo.hp_max * 0.25:
                    inimigo.carregando_golpe = True
                    print(f"⚠️  {inimigo.nome} recua um passo e prepara um ataque brutal!\n")
                    continue
                dano_bruto = inimigo.ataque + random.randint(-2, 3)
                tipo_ataque = "ataque"

            dano_final = max(1, dano_bruto - jogador.defesa)
            if defendendo:
                dano_final = max(1, dano_final // 2)
                print("🛡️  Sua defesa absorveu metade do impacto!")

            jogador.hp = max(0, jogador.hp - dano_final)
            print(f"💢 {inimigo.nome} acerta um {tipo_ataque} e causa {dano_final} de dano!")

            if not defendendo and random.random() < 0.20 and jogador.sangrando == 0:
                jogador.sangrando = 2
                print("🩸 O golpe abriu um corte profundo! Você está sangrando.")
            print()
            time.sleep(0.5)

    if jogador.esta_vivo():
        print(f"🏆 VITÓRIA! {inimigo.nome} cai sem forças no chão.")
        jogador.ouro += inimigo.ouro_recompensa
        print(f"💰 Você saqueou {inimigo.ouro_recompensa} moedas de ouro.")
        jogador.ganhar_xp(inimigo.xp_recompensa)
        return True
    else:
        escrever_lento("\n💀 Sua visão escurece enquanto você cai de joelhos... Fim da jornada.")
        return False


def explorar_masmorra(jogador):
    climas = [
        "Uma névoa gelada cobre o chão de pedra.",
        "Tochas antigas crepitam nas paredes úmidas.",
        "O som de gotas d'água ecoa no corredor escuro.",
        "Um vento cortante uiva pelas frestas da masmorra.",
    ]
    print(f"\n🕯️  {random.choice(climas)}")
    time.sleep(0.6)

    evento = random.choices(
        ["combate", "bau", "armadilha", "fonte"],
        weights=[68, 14, 10, 8],
        k=1,
    )[0]

    if evento == "combate":
        inimigo = gerar_inimigo(jogador.nivel)
        combate(jogador, inimigo)
    elif evento == "bau":
        ouro_achado = random.randint(18, 40)
        jogador.ouro += ouro_achado
        print(f"📦 Você encontrou um baú escondido atrás de escombros! (+{ouro_achado} ouro)")
        if random.random() < 0.4:
            jogador.pocoes_vida += 1
            print("🧪 Havia também uma Poção de Vida intacta dentro dele!")
    elif evento == "armadilha":
        print("⚠️  CLICK! Você pisou em uma placa de pressão!")
        if jogador.classe == "Ladino" and random.random() < 0.7:
            print("🤸 Seus reflexos de Ladino permitiram saltar para longe das flechas!")
        else:
            dano = random.randint(10, 18)
            jogador.hp = max(1, jogador.hp - dano)
            print(f"🏹 Dardos envenenados atingem seu ombro! (-{dano} HP)")
    elif evento == "fonte":
        print("⛲ Você encontra uma fonte luminosa esquecida pelos antigos.")
        jogador.hp = min(jogador.hp_max, jogador.hp + 30)
        jogador.mp = min(jogador.mp_max, jogador.mp + 30)
        print("✨ Suas feridas se fecham parcialmente (+30 HP, +30 MP).")


def loja(jogador):
    while True:
        print(f"\n🏪 === FERREIRO & ALQUIMISTA (Ouro: {jogador.ouro}) ===")
        print("[1] Poção de Vida (+50 HP, cura sangramento) - 20 ouro")
        print("[2] Poção de Mana (+45 MP) - 20 ouro")
        print("[3] Forjar Lâmina (+4 Ataque) - 50 ouro")
        print("[4] Temperar Armadura (+3 Defesa) - 50 ouro")
        print("[5] Voltar ao Acampamento")
        escolha = input("O que deseja? ").strip()

        if escolha == "1" and jogador.ouro >= 20:
            jogador.ouro -= 20
            jogador.pocoes_vida += 1
            print("🧪 Poção de Vida guardada na bolsa!")
        elif escolha == "2" and jogador.ouro >= 20:
            jogador.ouro -= 20
            jogador.pocoes_mana += 1
            print("💧 Poção de Mana guardada na bolsa!")
        elif escolha == "3" and jogador.ouro >= 50:
            jogador.ouro -= 50
            jogador.ataque += 4
            print("⚔️  O ferreiro afia sua arma em brasa. (+4 Ataque)")
        elif escolha == "4" and jogador.ouro >= 50:
            jogador.ouro -= 50
            jogador.defesa += 3
            print("🛡️  Placas reforçadas foram ajustadas ao seu corpo. (+3 Defesa)")
        elif escolha == "5":
            break
        else:
            print("❌ Ouro insuficiente ou opção inválida.")


def main():
    print("═" * 44)
    print("      🏰 CRÔNICAS DE PYTHONIA RPG 🐉      ")
    print("═" * 44)

    nome = input("Nome do seu herói: ").strip() or "Aventureiro"

    classes = {"1": "Guerreiro", "2": "Mago", "3": "Ladino"}
    while True:
        print("\nEscolha sua vocação:")
        print("[1] Guerreiro — Resistente, atordoa inimigos com Golpe Sísmico")
        print("[2] Mago      — Alto dano mágico, incendeia inimigos")
        print("[3] Ladino    — Críticos letais, causa sangramento e foge fácil")
        escolha_classe = input("Classe (1-3): ").strip()
        if escolha_classe in classes:
            classe = classes[escolha_classe]
            break
        print("❌ Escolha 1, 2 ou 3.")

    jogador = Jogador(nome, classe)
    escrever_lento(f"\nBem-vindo às terras sombrias de Pythonia, {jogador.nome}!")

    while jogador.esta_vivo():
        print("\n--- 🔥 FOGUEIRA DO ACAMPAMENTO ---")
        print("[1] Adentrar a Masmorra")
        print("[2] Visitar Ferreiro & Alquimista")
        print("[3] Descansar na Estalagem (15 ouro)")
        print("[4] Ficha do Personagem")
        print("[5] Desafiar o Dragão Ancião (Chefão Final)")
        print("[6] Sair")

        opcao = input("Escolha: ").strip()

        if opcao == "1":
            explorar_masmorra(jogador)
        elif opcao == "2":
            loja(jogador)
        elif opcao == "3":
            if jogador.ouro >= 15:
                jogador.ouro -= 15
                jogador.hp = jogador.hp_max
                jogador.mp = jogador.mp_max
                jogador.vigor = jogador.vigor_max
                print("🛏️  Uma noite tranquila restaura completamente suas forças!")
            else:
                print("❌ Você precisa de 15 moedas de ouro.")
        elif opcao == "4":
            jogador.mostrar_status()
        elif opcao == "5":
            print("\n⚠️  O covil do Dragão Ancião exala calor sufocante (Nível recomendado: 4+).")
            if jogador.nivel < 4:
                print(f"Você está apenas no nível {jogador.nivel}. As chances de sobreviver são mínimas.")
            if input("Entrar no covil mesmo assim? (s/n): ").strip().lower() == "s":
                escrever_lento("\n🐉 O chão treme. As asas colossais do Dragão Ancião bloqueiam a saída!")
                chefao = Inimigo(
                    "Ignis, o Dragão Ancião",
                    "Escamas negras como obsidiana e olhos que ardem como fornalhas.",
                    hp=280,
                    ataque=34,
                    defesa=11,
                    xp_recompensa=600,
                    ouro_recompensa=600,
                )
                if combate(jogador, chefao):
                    escrever_lento("\n👑 LENDA VIVA! O rugido final do dragão ecoa pelas montanhas. Pythonia está salva!")
                    break
        elif opcao == "6":
            print("Até a próxima jornada, herói.")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()