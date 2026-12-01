#Ideia dessa versão: adicionar o sistema de perícias e adicionar a evolução de ficha, com habilidades, rituais, itens e patentes, criar uma versão automatizada disso tudo. 
#TENTAR usar dicionários.

#Nome de Jogador e Personagem
nomeJogador = str(input("Digite o seu nome: "))
nomePersonagem = str(input("Digite o nome do seu personagem: "))

#Valores Atributos
atributosNomes = ["Agilidade", "Força", "Intelecto", "Presença", "Vigor"];
atributosTotais = [0, 0, 0, 0, 0];
pontosAtributosIniciais = 9;

#Valores Status
pontosVida = int;
pontosDeterminação = int;
nivelPersonagem = 0;

#Lista de Origens
listaOrigens = [
    {
        "codigo": 0,
        "Nome": "Acadêmico",
        "Descrição": "Você era um pesquisador ou professor universitário. Seus estudos acabaram envolvendo assuntos misteriosos e chamaram a atenção da Ordo Realitas.",
        "Pericia_1": "Ciências",
        "Pericia_2": "Investigação",
        "Habilidade": "Saber é Poder: Quando faz um teste usando Intelecto, pode gastar 2 PE para receber +5 no teste."
    },
    {
        "codigo": 1,
        "Nome": "Agente de Saúde",
        "Descrição": "Você era um profissional da saúde, como enfermeiro, farmacêutico, médico, psicólogo ou socorrista, treinado no atendimento e cuidado de pessoas.",
        "Pericia_1": "Intuição",
        "Pericia_2": "Medicina",
        "Habilidade": "Técnica Medicinal: Sempre que cura um personagem, adiciona seu Intelecto ao total de PV curados."
    },
    {
        "codigo": 2, 
        "Nome": "Amigo dos Animais",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 3,
        "Nome": "Amnésico",
        "Descrição": "Você perdeu a maior parte da memória. Sua amnésia pode ter sido causada por um trauma paranormal ou ritual. Atualmente, a Ordem é sua única família.",
        "Pericia_1": "",
        "Pericia_2": "",
        "Habilidade": "Vislumbres do Passado: Uma vez por sessão, pode fazer um teste de Intelecto (DT 10) para reconhecer pessoas ou lugares familiares. Se passar, recebe 1d4 PE temporários e pode obter uma informação útil, a critério do mestre."
    },
    {
        "codigo": 4,
        "Nome": "Artista",
        "Descrição": "Você era ator, músico, escritor, dançarino ou influenciador. Seu trabalho pode ter sido inspirado por experiências paranormais.",
        "Pericia_1": "Artes",
        "Pericia_2": "Enganação",
        "Habilidade": "Magnum Opus: Uma vez por missão, pode fazer um personagem envolvido em uma cena de interação reconhecer você. Recebe +5 em testes de Presença e perícias baseadas em Presença contra ele."
    },
    {
        "codigo": 5, 
        "Nome": "Astronauta",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 6,
        "Nome": "Atleta",
        "Descrição": "Você competia em um esporte individual ou coletivo. Seu desempenho pode ter relação com influências paranormais ou experiências durante competições.",
        "Pericia_1": "Acrobacia",
        "Pericia_2": "Atletismo",
        "Habilidade": "110%: Quando faz um teste de perícia usando Força ou Agilidade, exceto Luta e Pontaria, pode gastar 2 PE para receber +5."
    },
    {
        "codigo": 7,
        "Nome": "Chef",
        "Descrição": "Você era um cozinheiro amador ou profissional, trabalhando em restaurantes ou preparando refeições para familiares e amigos.",
        "Pericia_1": "Fortitude",
        "Pericia_2": "Profissão (cozinheiro)",
        "Habilidade": "Ingrediente Secreto: Em cenas de interlúdio, pode cozinhar um prato especial. Você e os membros do grupo que se alimentarem recebem os benefícios de dois pratos."
    },
    {
        "codigo": 8, 
        "Nome": "Chef do Outro Lado",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 9, 
        "Nome": "Cientista Forense",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 10, 
        "Nome": "Colegial",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 11, 
        "Nome": "Cosplayer",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 12,
        "Nome": "Criminoso",
        "Descrição": "Você vivia uma vida fora da lei, desde pequenos furtos até a participação em organizações criminosas. Seus talentos chamaram a atenção da Ordem.",
        "Pericia_1": "Crime",
        "Pericia_2": "Furtividade",
        "Habilidade": "O Crime Compensa: No final de uma missão, escolha um item encontrado nela. Na próxima missão, pode incluí-lo no inventário sem ocupar espaço no limite de itens por patente."
    },
    {
        "codigo": 13,
        "Nome": "Cultista Arrependido",
        "Descrição": "Você fez parte de um culto paranormal, mas algo abriu seus olhos. Agora luta contra o Outro Lado, embora ainda carregue marcas de seu passado.",
        "Pericia_1": "Ocultismo",
        "Pericia_2": "Religião",
        "Habilidade": "Traços do Outro Lado: Possui um poder paranormal à sua escolha, mas começa o jogo com metade da Sanidade normal para sua classe."
    },
    {
        "codigo": 14,
        "Nome": "Desgarrado",
        "Descrição": "Você vivia afastado das normas da sociedade, podendo ser um eremita, alguém em situação de rua ou uma pessoa que abandonou sua rotina após descobrir o paranormal.",
        "Pericia_1": "Fortitude",
        "Pericia_2": "Sobrevivência",
        "Habilidade": "Calejado: Recebe +1 PV para cada 5% de NEX."
    },
    {
        "codigo": 15, 
        "Nome": "Diplomata",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 16, 
        "Nome": "Dublê",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 17,
        "Nome": "Engenheiro",
        "Descrição": "Você trabalhava colocando teorias em prática, como engenheiro profissional ou inventor. Suas criações podem ter despertado o interesse da Ordem.",
        "Pericia_1": "Profissão",
        "Pericia_2": "Tecnologia",
        "Habilidade": "Ferramentas Favoritas: Um item à sua escolha, exceto armas, conta como uma categoria abaixo."
    },
    {"codigo": 18, "Nome": "Escritor"},
    {
        "codigo": 19,
        "Nome": "Executivo",
        "Descrição": "Você trabalhava em uma grande empresa, banco ou corporação, lidando com administração, advocacia, contabilidade ou burocracia. Sua vida mudou após descobrir algo que não deveria.",
        "Pericia_1": "Diplomacia",
        "Pericia_2": "Profissão",
        "Habilidade": "Processo Otimizado: Ao fazer um teste de perícia durante um teste estendido ou revisar documentos físicos ou digitais, pode gastar 2 PE para receber +5."
    },
    {
        "codigo": 20, 
        "Nome": "Explorador",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 21, 
        "Nome": "Experimento",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 22, 
        "Nome": "Fanático por Criaturas",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 23, 
        "Nome": "Fotógrafo",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 24, 
        "Nome": "Gaudério Abutre",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 25, 
        "Nome": "Ginasta",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 26,
        "Nome": "Investigador",
        "Descrição": "Você era investigador do governo ou particular, como perito forense, policial federal ou detetive. Suas habilidades de resolução de mistérios chamaram a atenção da Ordem.",
        "Pericia_1": "Investigação",
        "Pericia_2": "Percepção",
        "Habilidade": "Faro para Pistas: Uma vez por cena, quando fizer um teste para procurar pistas, pode gastar 1 PE para receber +5."
    },
    {
        "codigo": 27, 
        "Nome": "Inventor Paranormal",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 28, 
        "Nome": "Jornalista",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 29, 
        "Nome": "Jovem Místico",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 30, 
        "Nome": "Legista do Turno da Noite",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 31,
        "Nome": "Lutador",
        "Descrição": "Você praticava artes marciais, esportes de luta ou aprendeu a brigar nas ruas. Sua capacidade de combate chamou a atenção da Ordem.",
        "Pericia_1": "Luta",
        "Pericia_2": "Reflexos",
        "Habilidade": "Mão Pesada: Recebe +2 em rolagens de dano com ataques corpo a corpo."
    },
    {
        "codigo": 32,
        "Nome": "Magnata",
        "Descrição": "Você possui muito dinheiro ou patrimônio, seja por herança, negócios ou outras circunstâncias. Decidiu utilizar sua riqueza para uma causa maior.",
        "Pericia_1": "Diplomacia",
        "Pericia_2": "Pilotagem",
        "Habilidade": "Patrocinador da Ordem: Seu limite de crédito é sempre considerado um acima do atual."
    },
    {
        "codigo": 33, 
        "Nome": "Mateiro",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 34,
        "Nome": "Mercenário",
        "Descrição": "Você era um soldado de aluguel, trabalhando sozinho ou para organizações que oferecem serviços militares. Sua experiência acabou envolvendo você com o paranormal.",
        "Pericia_1": "Iniciativa",
        "Pericia_2": "Intimidação",
        "Habilidade": "Posição de Combate: No primeiro turno de cada cena de ação, pode gastar 2 PE para receber uma ação de movimento adicional."
    },
    {
        "codigo": 35, 
        "Nome": "Mergulhador",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 36,
        "Nome": "Militar",
        "Descrição": "Você serviu em uma força militar, como o exército ou a marinha, desenvolvendo experiência e treinamento com armas de fogo.",
        "Pericia_1": "Pontaria",
        "Pericia_2": "Tática",
        "Habilidade": "Para Bellum: Recebe +2 em rolagens de dano com armas de fogo."
    },
    {
        "codigo": 37, 
        "Nome": "Motorista",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 38, 
        "Nome": "Nerd Entusiasta",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 39,
        "Nome": "Operário",
        "Descrição": "Você trabalhava em atividades braçais, como construção, indústria ou operação de máquinas. Sua rotina foi confrontada pelo paranormal.",
        "Pericia_1": "Fortitude",
        "Pericia_2": "Profissão",
        "Habilidade": "Ferramenta de Trabalho: Escolha uma arma simples ou tática que poderia ser utilizada como ferramenta de sua profissão. Você sabe usá-la e recebe +1 em testes de ataque, rolagens de dano e margem de ameaça com ela."
    },
    {
        "codigo": 40,
        "Nome": "Policial",
        "Descrição": "Você fez parte de uma força de segurança pública, civil ou militar. Durante uma patrulha ou ocorrência, encontrou um caso paranormal e sobreviveu.",
        "Pericia_1": "Percepção",
        "Pericia_2": "Pontaria",
        "Habilidade": "Patrulha: Recebe +2 em Defesa."
    },
    {
        "codigo": 41, 
        "Nome": "Professor",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 42, 
        "Nome": "Profetizado",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 43, 
        "Nome": "Psicólogo",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 44,
        "Nome": "Religioso",
        "Descrição": "Você é devoto ou sacerdote de uma fé e dedica sua vida a auxiliar pessoas com problemas espirituais. Seu contato com o paranormal levou ao recrutamento pela Ordem.",
        "Pericia_1": "Religião",
        "Pericia_2": "Vontade",
        "Habilidade": "Acalentar: Recebe +5 em testes de Religião para acalmar. Quando acalma uma pessoa, ela recupera Sanidade igual a 1d6 + sua Presença."
    },
    {
        "codigo": 45, 
        "Nome": "Repórter Investigativo",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 46, 
        "Nome": "Revoltado",
        "Pericia_1" : "",
        "Pericia_2" : "",
        "Habilidade": ""
    },
    {
        "codigo": 47,
        "Nome": "Servidor Público",
        "Descrição": "Você trabalhava em um órgão governamental, lidando com burocracia e atendimento ao público. Sua rotina mudou após descobrir atividades paranormais envolvendo representantes do governo.",
        "Pericia_1": "Intuição",
        "Pericia_2": "Vontade",
        "Habilidade": "Espírito Cívico: Sempre que faz um teste para ajudar, pode gastar 1 PE para aumentar o bônus concedido em +2."
    },
    {
        "codigo": 48,
        "Nome": "T.I.",
        "Descrição": "Você era programador, engenheiro de software ou profissional de tecnologia da informação. Seu conhecimento sobre sistemas informatizados chamou a atenção da Ordem.",
        "Pericia_1": "Investigação",
        "Pericia_2": "Tecnologia",
        "Habilidade": "Motor de Busca: A critério do mestre, quando tiver acesso à internet, pode gastar 2 PE para substituir um teste de perícia qualquer por um teste de Tecnologia."
    },
    {
        "codigo": 49,
        "Nome": "Teórico da Conspiração",
        "Descrição": "Você investigava teorias conspiratórias e acreditava conhecer os segredos escondidos da humanidade. Suas pesquisas acabaram encontrando o paranormal.",
        "Pericia_1": "Investigação",
        "Pericia_2": "Ocultismo",
        "Habilidade": "Eu Já Sabia: Recebe resistência a dano mental igual ao seu Intelecto."
    },
    {
        "codigo": 50,
        "Nome": "Trabalhador Rural",
        "Descrição": "Você trabalhava no campo ou em áreas isoladas, como fazendeiro, pescador, biólogo ou veterinário. Desenvolveu familiaridade com a natureza e os animais.",
        "Pericia_1": "Adestramento",
        "Pericia_2": "Sobrevivência",
        "Habilidade": "Desbravador: Quando faz um teste de Adestramento ou Sobrevivência, pode gastar 2 PE para receber +5. Além disso, não sofre penalidade em deslocamento por terreno difícil."
    },
    {
        "codigo": 51,
        "Nome": "Trambiqueiro",
        "Descrição": "Você vivia de pequenos golpes, jogatina ilegal e falcatruas. Após enganar a pessoa errada, acabou trabalhando para a Ordem.",
        "Pericia_1": "Crime",
        "Pericia_2": "Enganação",
        "Habilidade": "Impostor: Uma vez por cena, pode gastar 2 PE para substituir um teste de perícia qualquer por um teste de Enganação."
    },
    {
        "codigo": 52,
        "Nome": "Universitário",
        "Descrição": "Você era estudante de faculdade e, durante sua rotina acadêmica, acabou descobrindo algo paranormal que levou ao seu recrutamento pela Ordem.",
        "Pericia_1": "Atualidades",
        "Pericia_2": "Investigação",
        "Habilidade": "Dedicação: Recebe +1 PE e mais 1 PE adicional a cada NEX ímpar. Seu limite de PE por turno também aumenta em 1."
    },
    {
        "codigo": 53,
        "Nome": "Vítima",
        "Descrição": "Você encontrou o paranormal em algum momento da vida e passou por uma experiência traumática. Em vez de desistir, decidiu lutar para impedir que outras pessoas sofram o mesmo.",
        "Pericia_1": "Reflexos",
        "Pericia_2": "Vontade",
        "Habilidade": "Cicatrizes Psicológicas: Recebe +1 de Sanidade para cada 5% de NEX."
    }
];
origem = int;

#Lista de Classes
listaClasses = ["Combatente", "Especialista", "Ocultista"];
classe = int;

#Lista de Perícias
#Lista de Perícias
pericias = [
    {"codigo": 0, "Nome": "Acrobacia", "Valor": 0},
    {"codigo": 1, "Nome": "Adestramento", "Valor": 0},
    {"codigo": 2, "Nome": "Artes", "Valor": 0},
    {"codigo": 3, "Nome": "Atletismo", "Valor": 0},
    {"codigo": 4, "Nome": "Atualidades", "Valor": 0},
    {"codigo": 5, "Nome": "Ciências", "Valor": 0},
    {"codigo": 6, "Nome": "Crime", "Valor": 0},
    {"codigo": 7, "Nome": "Diplomacia", "Valor": 0},
    {"codigo": 8, "Nome": "Enganação", "Valor": 0},
    {"codigo": 9, "Nome": "Fortitude", "Valor": 0},
    {"codigo": 10, "Nome": "Furtividade", "Valor": 0},
    {"codigo": 11, "Nome": "Iniciativa", "Valor": 0},
    {"codigo": 12, "Nome": "Intimidação", "Valor": 0},
    {"codigo": 13, "Nome": "Intuição", "Valor": 0},
    {"codigo": 14, "Nome": "Investigação", "Valor": 0},
    {"codigo": 15, "Nome": "Luta", "Valor": 0},
    {"codigo": 16, "Nome": "Medicina", "Valor": 0},
    {"codigo": 17, "Nome": "Ocultismo", "Valor": 0},
    {"codigo": 18, "Nome": "Percepção", "Valor": 0},
    {"codigo": 19, "Nome": "Pilotagem", "Valor": 0},
    {"codigo": 20, "Nome": "Pontaria", "Valor": 0},
    {"codigo": 21, "Nome": "Profissão", "Valor": 0},
    {"codigo": 22, "Nome": "Reflexos", "Valor": 0},
    {"codigo": 23, "Nome": "Religião", "Valor": 0},
    {"codigo": 24, "Nome": "Sobrevivência", "Valor": 0},
    {"codigo": 25, "Nome": "Tática", "Valor": 0},
    {"codigo": 26, "Nome": "Tecnologia", "Valor": 0},
    {"codigo": 27, "Nome": "Vontade", "Valor": 0}
];
pontosPericias = str;

while True:
    
    print("")
    for i, origem in enumerate(listaOrigens, start=1):
        print(f" {i} - {origem['Nome']} ");

    print("")
    origem = int(input("Digite o número da origem desejada: "))
    origemEscolhida = listaOrigens[origem - 1]

    if origem >= 1 and origem <= len(listaOrigens):
        print("")
        print("Origem selecionada: ", listaOrigens[origem - 1]["Nome"])
        print("")
        print(f"Descrição: {origemEscolhida['Descrição']}")

        print("")
        print("Perícias:")
        for i in range(1, 3):
            pericia = origemEscolhida[f"Pericia_{i}"]

            if pericia != "":
                print(f"- {pericia}")

        print("\nHabilidade:")
        print(origemEscolhida["Habilidade"])

        confirmacao = input("\nDeseja confirmar essa origem? (S/N): ").upper()

        if confirmacao == "S":
            print("Origem confirmada!")
            break;
        
        else:
            print("Selecione outra origem.")
            continue;
        

    else:
        origem = int(input("Origem não encontrada, digite novamente: "));

#Adição da pericia de origem a lista de pericias
for i in range(1, 3):
    nomePericia = origemEscolhida[f"Pericia_{i}"]

    if nomePericia != "":
        for pericia in pericias:
            if pericia["Nome"] == nomePericia:
                pericia["Valor"] = 5
                break
            

#Seleção de classes
print("");
for i, classes in enumerate (listaClasses, start=1):
    print(i, classes);

print("");
classe = int(input("Digite o número da classe desejada: "));

while True:
    if classe <= 3 and classe >= 1:
        print("")
        print("Classe selecionada: ", listaClasses[classe - 1])
        break;

    else:
        classe = int(input("Classe não encontrada, digite novamente: "));

#Distribuição de Atributos
while True:
    pontosAtributosIniciais = 9;
    print("");
    print("Pontos disponíveis: ", pontosAtributosIniciais);

    if pontosAtributosIniciais == 9:

        while True:
            print("")
            atributosTotais[0] = int(input("Digite o valor de Agilidade: "))
            if atributosTotais[0] > 3 or atributosTotais[0] < 0:
                print("Valor não aceito. O valor de atributo inicial só pode ser abaixo de 3.");

            else:
                print("")
                pontosAtributosIniciais = pontosAtributosIniciais - atributosTotais[0]
                print("Pontos Disponíveis: ", pontosAtributosIniciais)
                break;

        while True:
            print("")
            atributosTotais[1] = int(input("Digite o valor de Força: "))
            if atributosTotais[1] > 3 or atributosTotais[1] < 0:
                print("Valor não aceito. O valor de atributo inicial só pode ser abaixo de 3.");

            else:
                print("")
                pontosAtributosIniciais = pontosAtributosIniciais - atributosTotais[1]
                print("Pontos Disponíveis: ", pontosAtributosIniciais)
                break;

        while True:
            print("")
            atributosTotais[2] = int(input("Digite o valor de Intelecto: "))
            if atributosTotais[2] > 3 or atributosTotais[2] < 0:
                print("Valor não aceito. O valor de atributo inicial só pode ser abaixo de 3.");

            else:
                print("")
                pontosAtributosIniciais = pontosAtributosIniciais - atributosTotais[2]
                print("Pontos Disponíveis: ", pontosAtributosIniciais)
                break;

        while True:
            print("")
            atributosTotais[3] = int(input("Digite o valor de Presença: "))
            if atributosTotais[3] > 3 or atributosTotais[3] < 0:
                print("Valor não aceito. O valor de atributo inicial só pode ser abaixo de 3.");

            else:
                print("")
                pontosAtributosIniciais = pontosAtributosIniciais - atributosTotais[3]
                print("Pontos Disponíveis: ", pontosAtributosIniciais)
                break;

        while True:
            print("")
            atributosTotais[4] = int(input("Digite o valor de Vigor: "))
            if atributosTotais[4] > 3 or atributosTotais[4] < 0:
                print("Valor não aceito. O valor de atributo inicial só pode ser abaixo de 3.");

            else:
                print("")
                pontosAtributosIniciais = pontosAtributosIniciais - atributosTotais[4]
                print("Pontos Disponíveis: ", pontosAtributosIniciais)
                break;
        
        if pontosAtributosIniciais < 0 or pontosAtributosIniciais > 0:
            print("Pontos distribuidos de forma incorreta. Por favor, distribua-os novamente.");

        else:
            print("")
            print("Pontos distribuidos corretamente.")
            print("")
            break;

for i, atributo in enumerate(atributosNomes):
    print(atributo, atributosTotais[i]);

#Cálculo de Pontos de Vida e Pontos de Determinação
if classe == 1:
     pontosVida = 20 + atributosTotais[4]
     pontosDeterminação = 6 + atributosTotais[3];

if classe == 2:
     pontosVida = 16 + atributosTotais[4]
     pontosDeterminação = 8 + atributosTotais[3];

if classe == 3:
     pontosVida = 12 + atributosTotais[4]
     pontosDeterminação = 10 + atributosTotais[3];

print("");
print("Pontos de vida: ", pontosVida, "|", "Pontos de Determinação: ", pontosDeterminação);

#Determinação de nível (NEX) de personagem
print("");
print("NEX = Nível de Exposição Paranormal");
print("Nível de personagem Exemplo: Nível 0 = NEX 0%, Nível 1 = NEX 5%, Nível 2 = NEX 10%");
print("");

while True:
    nivelPersonagem = int(input("Digite o nível do seu personagem: "));

    if (type(nivelPersonagem) == int):
        print("Nível aceito.")
        print("")
        nexPersonagem = nivelPersonagem * 5
        break;

    else:
        continue;

if classe == 1:
     pontosVida = pontosVida + ((4 + atributosTotais[4]) * (nivelPersonagem - 1))
     pontosDeterminação = pontosDeterminação + ((3 + atributosTotais[3]) * (nivelPersonagem - 1));

if classe == 2:
     pontosVida = pontosVida + ((3 + atributosTotais[4]) * (nivelPersonagem - 1))
     pontosDeterminação = pontosDeterminação + ((4 + atributosTotais[3]) * (nivelPersonagem - 1));

if classe == 3:
     pontosVida = pontosVida + ((2 + atributosTotais[4]) * (nivelPersonagem - 1))
     pontosDeterminação = pontosDeterminação + ((5 + atributosTotais[3]) * (nivelPersonagem - 1));

#Sistema de perícias.

if classe == 1:
    pontosPericias = 1 + atributosTotais[2];

    print("Escolha uma perícia: [1] Luta ou [2] Pontaria")
    print("")
    escolha1 = int(input("Perícias escolhida: "))
    if escolha1 == 1:
        if pericias[15]["Valor"] == 5:
            pontosPericias += 1;

        else:
            pericias[15]["Valor"] = 5;

    elif escolha1 == 2: 
        if pericias[20]["Valor"] == 5:
            pontosPericias += 1;

        else:
            pericias[20]["Valor"] = 5;

    print("")
    print("Escolha uma perícias: [1] Fortitude ou [2] Reflexos")
    print("")
    escolha2 = int(input("Perícias escolhida: "))
    if escolha2 == 1:
        if pericias[9]["Valor"] == 5:
            pontosPericias += 1;

        else:
            pericias[9]["Valor"] = 5;

    elif escolha2 == 2: 
        if pericias[22]["Valor"] == 5:
            pontosPericias += 1;

        else:
            pericias[22]["Valor"] = 5;

if classe == 2:
    pontosPericias = 7 + atributosTotais[2];

if classe == 3:
    pontosPericias = 3 + atributosTotais[2]

    if pericias[17]["Valor"] == 5:
        pontosPericias += 1;

    else:
        pericias[17]["Valor"] = 5

    if pericias[27]["Valor"] == 5:
        pontosPericias += 1;

    else:
        pericias[27]["Valor"] = 5;

while pontosPericias > 0:
    print("")
    for i, pericia in enumerate(pericias, start=1):
        print(f"| {pericia["Nome"]:17} - {pericia["Valor"]:>3} |");

    print("");
    print("Pontos disponíveis: ", pontosPericias);
    print("");
    print("Digite o NOME das perícias que deseja: ");

    busca = input("Busca: ").lower();
    achados = [i for i in pericias if busca in i["Nome"].lower()];

    if len(achados) == 0:
        print("Perícia não encontrada")
        print("");

    for pericia in achados:
        pontosPericias -= 1
        pericia["Valor"] += 5
        print(pericia["Nome"], pericia["Valor"]);