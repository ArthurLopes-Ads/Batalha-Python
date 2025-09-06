class Personagem:
    def __init__(self, nome=None, vida=None, forca=None, defesa=None):
        if nome is None:
            self.nome = input("Digite o nome do personagem: ")
            self.vida = int(input("Digite a vida do personagem: "))
            self.forca = int(input("Digite a força do personagem: "))
            self.defesa = int(input("Digite a defesa do personagem: "))
        else:
            self.nome = nome
            self.vida = vida
            self.forca = forca
            self.defesa = defesa

    def __str__(self):
        return f"{self.nome} [Vida: {self.vida}, Força: {self.forca}, Defesa: {self.defesa}]"

class NoDecisao:
    def __init__(self, condicao=None, acao=None, esquerda=None, direita=None):
        self.condicao = condicao
        self.acao = acao
        self.esquerda = esquerda
        self.direita = direita

class PilhaAcoes:
    def __init__(self):
        self.itens = []

    def empilhar(self, acao):
        self.itens.append(acao)

    def desempilhar(self):
        return self.itens.pop() if not self.vazia() else None

    def vazia(self):
        return len(self.itens) == 0

def decidir_acao(personagem, no):
    if no.acao:
        return no.acao
    if no.condicao(personagem):
        return decidir_acao(personagem, no.esquerda)
    else:
        return decidir_acao(personagem, no.direita)

def criar_arvore():
    return NoDecisao(
        condicao=lambda p: p.vida > 30,
        esquerda=NoDecisao(acao="Atacar"),
        direita=NoDecisao(
            condicao=lambda p: p.forca > 20,
            esquerda=NoDecisao(acao="Fugir"),
            direita=NoDecisao(acao="Defender")
        )
    )

def executar_acao(personagem, acao, inimigo):
    if acao == "Atacar":
        dano = max(0, personagem.forca - inimigo.defesa)
        inimigo.vida -= dano
        print(f"{personagem.nome} atacou {inimigo.nome} causando {dano} de dano.")
    elif acao == "Defender":
        personagem.defesa += 5
        print(f"{personagem.nome} defendeu e aumentou a defesa.")
    elif acao == "Fugir":
        print(f"{personagem.nome} tentou fugir da batalha.")

def desfazer_acao(acao, personagem, inimigo):
    if acao == "Atacar":
        cura = max(0, personagem.forca - inimigo.defesa)
        inimigo.vida += cura
        print(f" Dano desfeito. {inimigo.nome} recuperou {cura} de vida.")
    elif acao == "Defender":
        personagem.defesa -= 5
        print(f" Defesa de {personagem.nome} voltou ao normal.")

if __name__ == "__main__":
    print("=== Criando Personagem Jogador ===")
    jogador = Personagem()
    
    print("\n=== Criando Personagem Inimigo ===")
    inimigo = Personagem()
    
    arvore = criar_arvore()
    pilha_acoes = PilhaAcoes()

    print(f"\n Início da batalha:\n{jogador}\n{inimigo}\n")

    acao = decidir_acao(jogador, arvore)
    print(f"Ação decidida: {acao}")
    executar_acao(jogador, acao, inimigo)
    pilha_acoes.empilhar(acao)

    print(f"\n Estado após ação:\n{jogador}\n{inimigo}\n")

    print("Desfazendo última ação...")
    ultima_acao = pilha_acoes.desempilhar()
    if ultima_acao:
        desfazer_acao(ultima_acao, jogador, inimigo)
    else:
        print("Nenhuma ação para desfazer")

    print(f"\n Estado final:\n{jogador}\n{inimigo}")
    if inimigo.vida <= 0:
        print(f"{jogador.nome} venceu a batalha!")
    else:
        print(f"{inimigo.nome} ainda está de pé, tente novamente.")