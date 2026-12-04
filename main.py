import random
import time


class Jogador:
    def __init__(self, nome, classe):
        self.nome = nome
        self.classe = classe
        self.nivel = 1
        self.xp = 0
        self.xp_prox_nivel = 50
        self.ouro = 30
        self.pocoes_vida = 2
        self.pocoes_mana = 1

        if classe == "Guerreiro":
            self.hp_max = 120
            self.mp_max = 30
            self.ataque = 16
            self.defesa = 6
            self.habilidade = "Golpe Brutal"
        elif classe == "Mago":
            self.hp_max = 80
            self.mp_max = 80
            self.ataque = 12
            self.defesa = 3
            self.habilidade = "Bola de Fogo"
        else:  # Ladino
            self.hp_max = 95
            self.mp_max = 50
            self.ataque = 18
            self.defesa = 4
            self.habilidade = "Ataque Furtivo"

        self.hp = self.hp_max
        self.mp = self.mp_max

    def esta_vivo(self):
        return self.hp > 0

    def ganhar_xp(self, quantidade):
        self.xp += quantidade
        print(f"✨ Você ganhou {quantidade} de XP!")
        while self.xp >= self.xp_prox_nivel:
            self.subir_nivel()

    def subir_nivel(self):
        self.nivel += 1
        self.xp -= self.xp_prox_nivel
        self.xp_prox_nivel = int(self.xp_prox_nivel * 1.5)
        self.hp_max += 20
        self.mp_max += 10
        self.ataque += 4
        self.defesa += 2
        self.hp = self.hp_max
        self.mp = self.mp_max
        print(f"\n🎉 SUBIU DE NÍVEL! Agora você é nível {self.nivel}!")
        print("Seus atributos aumentaram e sua vida/mana foram restauradas.\n")

    def mostrar_status(self):
        print("\n" + "=" * 40)
        print(f"🧙 {self.nome} | {self.classe} (Nível {self.nivel})")
        print(f"❤️  HP: {self.hp}/{self.hp_max}  |  💧 MP: {self.mp}/{self.mp_max}")
        print(f"⚔️  Ataque: {self.ataque} |  🛡️  Defesa: {self.defesa}")
        print(f"⭐ XP: {self.xp}/{self.xp_prox_nivel}")
        print(f"💰 Ouro: {self.ouro}")
        print(f"🧪 Poções -> Vida: {self.pocoes_vida} | Mana: {self.pocoes_mana}")
        print("=" * 40 + "\n")


class Inimigo:
    def __init__(self, nome, hp, ataque, defesa, xp_recompensa, ouro_recompensa):
        self.nome = nome
        self.hp = hp
        self.hp_max = hp
        self.ataque = ataque
        self.defesa = defesa
        self.xp_recompensa = xp_recompensa
        self.ouro_recompensa = ouro_recompensa

    def esta_vivo(self):
        return self.hp > 0


def gerar_inimigo(nivel_jogador):
    inimigos = [
        ("Goblin Saqueador", 45, 10, 2, 20, 15),
        ("Lobo Sombrio", 55, 13, 3, 25, 18),
        ("Esqueleto Guerreiro", 70, 15, 5, 35, 25),
        ("Orc Berserker", 95, 19, 6, 50, 40),
    ]
    limite = min(len(inimigos), nivel_jogador + 1)
    base = random.choice(inimigos[:limite])
    fator = 1 + (nivel_jogador - 1) * 0.15
    return Inimigo(
        nome=base[0],
        hp=int(base[1] * fator),
        ataque=int(base[2] * fator),
        defesa=int(base[3] * fator),
        xp_recompensa=int(base[4] * fator),
        ouro_recompensa=int(base[5] * fator),
    )


def combate(jogador, inimigo):
    print(f"\n⚔️  Um {inimigo.nome} apareceu! (HP: {inimigo.hp})\n")

    while jogador.esta_vivo() and inimigo.esta_vivo():
        print(f"Seu HP: {jogador.hp}/{jogador.hp_max} | MP: {jogador.mp}/{jogador.mp_max}")
        print(f"{inimigo.nome} HP: {inimigo.hp}/{inimigo.hp_max}")
        print("\n[1] Atacar  [2] " + jogador.habilidade + " (15 MP)  [3] Usar Poção  [4] Fugir")
        acao = input("Escolha sua ação: ").strip()

        if acao == "1":
            dano = max(1, jogador.ataque + random.randint(-3, 4) - inimigo.defesa)
            if random.random() < 0.15:
                dano = int(dano * 1.5)
                print("💥 ACERTO CRÍTICO!")
            inimigo.hp = max(0, inimigo.hp - dano)
            print(f"🗡️  Você causou {dano} de dano em {inimigo.nome}!")

        elif acao == "2":
            if jogador.mp >= 15:
                jogador.mp -= 15
                multiplicador = 2.2 if jogador.classe == "Mago" else 1.8
                dano = max(1, int(jogador.ataque * multiplicador) + random.randint(0, 5) - inimigo.defesa)
                inimigo.hp = max(0, inimigo.hp - dano)
                print(f"🔥 Você usou {jogador.habilidade} e causou {dano} de dano!")
            else:
                print("❌ Mana insuficiente! Você perdeu a vez tentando conjurar.")

        elif acao == "3":
            print(f"\n[1] Poção de Vida ({jogador.pocoes_vida})  [2] Poção de Mana ({jogador.pocoes_mana})  [3] Cancelar")
            tipo_pocao = input("Qual poção usar? ").strip()

            if tipo_pocao == "1":
                if jogador.pocoes_vida > 0:
                    jogador.pocoes_vida -= 1
                    cura = 45
                    jogador.hp = min(jogador.hp_max, jogador.hp + cura)
                    print(f"🧪 Você bebeu uma Poção de Vida e recuperou {cura} de HP!")
                else:
                    print("❌ Você não tem Poções de Vida!")
                    continue
            elif tipo_pocao == "2":
                if jogador.pocoes_mana > 0:
                    jogador.pocoes_mana -= 1
                    recupera_mp = 40
                    jogador.mp = min(jogador.mp_max, jogador.mp + recupera_mp)
                    print(f"💧 Você bebeu uma Poção de Mana e recuperou {recupera_mp} de MP!")
                else:
                    print("❌ Você não tem Poções de Mana!")
                    continue
            else:
                continue

        elif acao == "4":
            if random.random() < 0.5:
                print("🏃 Você conseguiu fugir da batalha!")
                return False
            else:
                print("❌ Você tropeçou e não conseguiu fugir!")
        else:
            print("Opção inválida.")
            continue

        # Turno do inimigo
        if inimigo.esta_vivo():
            time.sleep(0.5)
            dano_inimigo = max(1, inimigo.ataque + random.randint(-2, 3) - jogador.defesa)
            jogador.hp = max(0, jogador.hp - dano_inimigo)
            print(f"💢 {inimigo.nome} atacou você e causou {dano_inimigo} de dano!\n")
            time.sleep(0.5)

    if jogador.esta_vivo():
        print(f"\n🏆 Você derrotou {inimigo.nome}!")
        jogador.ouro += inimigo.ouro_recompensa
        print(f"💰 Você coletou {inimigo.ouro_recompensa} de ouro.")
        jogador.ganhar_xp(inimigo.xp_recompensa)
        return True
    else:
        print("\n💀 Você foi derrotado... Fim de jogo!")
        return False


def loja(jogador):
    while True:
        print(f"\n🏪 === LOJA DA VILA (Seu Ouro: {jogador.ouro}) ===")
        print("[1] Poção de Cura (+45 HP) - 20 ouro")
        print("[2] Poção de Mana (+40 MP) - 20 ouro")
        print("[3] Afiar Arma (+4 Ataque) - 50 ouro")
        print("[4] Reforçar Armadura (+3 Defesa) - 50 ouro")
        print("[5] Sair da loja")
        escolha = input("O que deseja comprar? ").strip()

        if escolha == "1":
            if jogador.ouro >= 20:
                jogador.ouro -= 20
                jogador.pocoes_vida += 1
                print("🧪 Poção de Cura comprada!")
            else:
                print("❌ Ouro insuficiente.")
        elif escolha == "2":
            if jogador.ouro >= 20:
                jogador.ouro -= 20
                jogador.pocoes_mana += 1
                print("💧 Poção de Mana comprada!")
            else:
                print("❌ Ouro insuficiente.")
        elif escolha == "3":
            if jogador.ouro >= 50:
                jogador.ouro -= 50
                jogador.ataque += 4
                print("⚔️  Seu ataque aumentou!")
            else:
                print("❌ Ouro insuficiente.")
        elif escolha == "4":
            if jogador.ouro >= 50:
                jogador.ouro -= 50
                jogador.defesa += 3
                print("🛡️  Sua defesa aumentou!")
            else:
                print("❌ Ouro insuficiente.")
        elif escolha == "5":
            break
        else:
            print("Opção inválida.")


def main():
    print("====================================")
    print("   🏰 CRÔNICAS DE PYTHONIA RPG 🐉   ")
    print("====================================")

    nome = input("Digite o nome do seu herói: ").strip() or "Aventureiro"

    classes = {"1": "Guerreiro", "2": "Mago", "3": "Ladino"}
    while True:
        print("\nEscolha sua classe:")
        print("[1] Guerreiro (Mais HP e Defesa)")
        print("[2] Mago      (Mais Mana e Habilidade forte)")
        print("[3] Ladino    (Mais Ataque base)")
        escolha_classe = input("Classe (1-3): ").strip()

        if escolha_classe in classes:
            classe = classes[escolha_classe]
            break
        print("❌ Opção inválida! Digite 1, 2 ou 3.")

    jogador = Jogador(nome, classe)
    print(f"\nBem-vindo, {jogador.nome}, o {jogador.classe}!")

    while jogador.esta_vivo():
        print("\n--- ACAMPAMENTO ---")
        print("[1] Explorar a Masmorra")
        print("[2] Ir à Loja")
        print("[3] Descansar na Estalagem (15 ouro - restaura HP/MP)")
        print("[4] Ver Status")
        print("[5] Enfrentar o Dragão Ancião (Chefão Final)")
        print("[6] Sair do Jogo")

        opcao = input("Escolha: ").strip()

        if opcao == "1":
            inimigo = gerar_inimigo(jogador.nivel)
            combate(jogador, inimigo)
        elif opcao == "2":
            loja(jogador)
        elif opcao == "3":
            if jogador.ouro >= 15:
                jogador.ouro -= 15
                jogador.hp = jogador.hp_max
                jogador.mp = jogador.mp_max
                print("🛏️  Você descansou e recuperou todo o HP e MP!")
            else:
                print("❌ Você precisa de 15 de ouro para descansar.")
        elif opcao == "4":
            jogador.mostrar_status()
        elif opcao == "5":
            print("\n⚠️  AVISO: O Dragão Ancião é extremamente poderoso (Nível recomendado: 4+).")
            if jogador.nivel < 4:
                print(f"Seu nível atual é {jogador.nivel}. Entrar agora pode ser fatal!")
            confirmar = input("Tem certeza que deseja entrar no covil? (s/n): ").strip().lower()

            if confirmar == "s":
                print("\n🐉 Você adentra o covil do Dragão Ancião...")
                chefao = Inimigo("Dragão Ancião", hp=260, ataque=32, defesa=10, xp_recompensa=500, ouro_recompensa=500)
                venceu = combate(jogador, chefao)
                if venceu:
                    print("\n👑 PARABÉNS! Você derrotou o Dragão Ancião e salvou o reino de Pythonia!")
                    break
            else:
                print("🛡️  Você decidiu se preparar melhor antes da batalha final.")
        elif opcao == "6":
            print("Até a próxima aventura!")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()