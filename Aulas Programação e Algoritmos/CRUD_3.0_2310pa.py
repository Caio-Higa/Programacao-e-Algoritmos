#Ideia dessa versão: adicionar o sistema de perícias e adicionar a evolução de ficha, com habilidades, rituais, itens e patentes, criar uma versão automatizada disso tudo. 
#TENTAR usar dicionários.

#Módulo de escrita.
import textwrap

#Nome de Jogador e Personagem
nomeJogador = str(input("Digite o seu nome: "))
nomePersonagem = str(input("Digite o nome do seu personagem: "))

#Valores Atributos
atributosNomes = ["Agilidade", "Força", "Intelecto", "Presença", "Vigor"];
atributosTotais = [0, 0, 0, 0, 0];
pontosAtributosIniciais = 9;

#Valores Status
pontosVida = int;
pontosEsforço = int;
pontosSanidade = int;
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
        "Descrição": "Você possui uma ligação especial com animais e aprendeu a compreender melhor seus comportamentos e sentimentos.",
        "Pericia_1": "Adestramento",
        "Pericia_2": "Percepção",
        "Habilidade": "Companheiro Animal: Você compreende as intenções e sentimentos dos animais e pode usar Adestramento para mudar suas atitudes. Possui um animal companheiro que funciona como aliado, concedendo +2 em uma perícia escolhida com aprovação do mestre. Em NEX 35%, ele também concede o bônus de um tipo de aliado; em NEX 70%, concede sua habilidade. Se o companheiro morrer, você perde 10 pontos permanentes de Sanidade e fica perturbado até o fim da cena."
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
        "Descrição": "Você participou de atividades relacionadas à exploração espacial e aprendeu a lidar com situações extremas e com a responsabilidade pela segurança de outras pessoas.",
        "Pericia_1": "Ciências",
        "Pericia_2": "Fortitude",
        "Habilidade": "Acostumado ao Extremo: Quando sofre dano de fogo, frio ou dano mental, pode gastar 1 PE para reduzir o dano em 5. Cada utilização adicional na mesma cena aumenta o custo em 1 PE."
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
        "Descrição": "Você descobriu um talento culinário incomum: preparar pratos utilizando ingredientes provenientes de criaturas do Outro Lado.",
        "Pericia_1": "Ocultismo",
        "Pericia_2": "Profissão (cozinheiro)",
        "Habilidade": "Fome do Outro Lado: Pode utilizar partes de criaturas paranormais como ingredientes. No início de cada missão, pode solicitar ingredientes como itens de Categoria I que ocupam 0,5 espaço; também pode obtê-los de criaturas derrotadas, sendo que cada criatura Pequena ou maior fornece um ingrediente. Durante um interlúdio, pode gastar uma ação e um ingrediente para preparar um prato, fazendo um teste de Profissão (cozinheiro), com DT 15 mais um modificador determinado pelo mestre. Se passar, o prato concede RD 10 contra o tipo de dano do elemento da criatura utilizada. Se falhar, causa vulnerabilidade a esse tipo de dano. O efeito dura até o fim da próxima cena. Quem consumir o prato perde 1 ponto permanente de Sanidade."
    },
    {
        "codigo": 9,
        "Nome": "Cientista Forense",
        "Descrição": "Você trabalhava na coleta e análise de provas para investigações criminais, utilizando conhecimentos científicos ou médicos. Suas habilidades técnicas chamaram a atenção da Ordem.",
        "Pericia_1": "Ciências",
        "Pericia_2": "Investigação",
        "Habilidade": "Investigação Científica: Uma vez por cena de investigação, pode gastar uma ação livre para procurar pistas utilizando Ciências no lugar da perícia normalmente exigida."
    },
    {
        "codigo": 10,
        "Nome": "Colegial",
        "Descrição": "Você era estudante do ensino médio e levava uma vida marcada pelos estudos, amizades e experiências da juventude, até encontrar o paranormal.",
        "Pericia_1": "Atualidades",
        "Pericia_2": "Tecnologia",
        "Habilidade": "Poder da Amizade: Escolha um personagem para ser seu melhor amigo. Enquanto estiverem em alcance médio, puderem trocar olhares e seu amigo estiver vivo, você recebe +2 em todos os testes de perícia. Se ele morrer, seu total de PE é reduzido em 1 para cada 5% de NEX até o fim da missão. No início da próxima missão, pode escolher outro personagem como melhor amigo."
    },
    {
        "codigo": 11,
        "Nome": "Cosplayer",
        "Descrição": "Você é apaixonado por cosplay e dedica seu tempo à criação de fantasias, utilizando sua criatividade e habilidade artística para enfrentar desafios.",
        "Pericia_1": "Artes",
        "Pericia_2": "Vontade",
        "Habilidade": "Não É Fantasia, É Cosplay!: Pode realizar testes de disfarce usando Artes no lugar de Enganação. Além disso, quando utiliza um cosplay relacionado à perícia testada, recebe +2 no teste."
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
        "Descrição": "Você trabalhava em uma área que exigia habilidades sociais e políticas, desenvolvendo contatos que agora utiliza para combater o paranormal.",
        "Pericia_1": "Atualidades",
        "Pericia_2": "Diplomacia",
        "Habilidade": "Conexões: Recebe +2 em Diplomacia. Se puder entrar em contato com um NPC que tenha conhecimentos úteis, pode gastar 10 minutos e 2 PE para substituir, até o fim da cena, um teste de perícia relacionado ao conhecimento desse NPC por um teste de Diplomacia."
    },
    {
        "codigo": 16,
        "Nome": "Dublê",
        "Descrição": "Você trabalhava como dublê, realizando manobras arriscadas e atividades que exigiam coragem, habilidade e domínio do próprio corpo. Agora utiliza essas capacidades nas missões da Ordem.",
        "Pericia_1": "Pilotagem",
        "Pericia_2": "Reflexos",
        "Habilidade": "Destemido: Recebe +5 em testes de perícia cuja falha tenha como consequência direta sofrer dano ou receber uma condição negativa."
    },
    {
        "codigo": 17,
        "Nome": "Engenheiro",
        "Descrição": "Você trabalhava colocando teorias em prática, como engenheiro profissional ou inventor. Suas criações podem ter despertado o interesse da Ordem.",
        "Pericia_1": "Profissão",
        "Pericia_2": "Tecnologia",
        "Habilidade": "Ferramentas Favoritas: Um item à sua escolha, exceto armas, conta como uma categoria abaixo."
    },
    {
        "codigo": 18,
        "Nome": "Escritor",
        "Descrição": "Você ganhava a vida criando histórias e mundos fictícios. Seu trabalho acabou se relacionando com o paranormal, levando ao seu recrutamento pela Ordem.",
        "Pericia_1": "Artes",
        "Pericia_2": "Atualidades",
        "Habilidade": "Bagagem de Leitura: Uma vez por cena, pode gastar 2 PE para se tornar treinado em uma perícia à sua escolha até o fim da cena."
    },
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
        "Descrição": "Você gosta de história, geografia e exploração, tendo adquirido resistência física e experiência em situações adversas durante suas jornadas.",
        "Pericia_1": "Fortitude",
        "Pericia_2": "Sobrevivência",
        "Habilidade": "Manual do Sobrevivente: Quando faz um teste para resistir a armadilhas, clima, doenças, fome, sede, fumaça, sono, sufocamento ou veneno, inclusive de fontes paranormais, pode gastar 2 PE para receber +5. Além disso, em cenas de interlúdio, considera condições de sono precárias como normais."
    },
    {
        "codigo": 21,
        "Nome": "Experimento",
        "Descrição": "Você foi submetido a um experimento físico, voluntariamente ou não, que provocou alterações permanentes em seu corpo e concedeu capacidades extraordinárias.",
        "Pericia_1": "Atletismo",
        "Pericia_2": "Fortitude",
        "Habilidade": "Mutação: Recebe resistência a dano 2 e +2 em uma perícia originalmente baseada em Força, Agilidade ou Vigor, à sua escolha. Entretanto, sofre -2 em Diplomacia."
    },
    {
        "codigo": 22,
        "Nome": "Fanático por Criaturas",
        "Descrição": "Você se dedica a pesquisar criaturas misteriosas, investigando rumores, registros e possíveis evidências de sua existência.",
        "Pericia_1": "Investigação",
        "Pericia_2": "Ocultismo",
        "Habilidade": "Conhecimento Oculto: Pode realizar testes de Ocultismo para identificar criaturas a partir de imagens, rastros ou outras pistas. Se passar, descobre suas características, mas não sua identidade ou tipo específico. Além disso, quando passa em um teste de Ocultismo para identificar uma criatura, recebe +2 em todos os testes contra ela até o fim da missão."
    },
    {
        "codigo": 23,
        "Nome": "Fotógrafo",
        "Descrição": "Você é um artista visual que utiliza câmeras para registrar momentos, observar o mundo e contar histórias por meio de imagens.",
        "Pericia_1": "Artes",
        "Pericia_2": "Percepção",
        "Habilidade": "Através da Lente: Quando faz um teste de Investigação ou Percepção para adquirir pistas utilizando uma câmera ou analisando fotografias, pode gastar 2 PE para receber +5 no teste. Enquanto se desloca olhando através de uma lente, seu deslocamento é reduzido à metade."
    },
    {
        "codigo": 24,
        "Nome": "Gaudério Abutre",
        "Descrição": "Você fez parte do motoclube Gaudérios Abutres e continua seguindo seu lema de lealdade e proteção aos companheiros, mesmo após se afastar do grupo.",
        "Pericia_1": "Luta",
        "Pericia_2": "Pilotagem",
        "Habilidade": "Fraternidade Gaudéria: Uma vez por rodada, quando um aliado adjacente for alvo de um ataque ou efeito, pode gastar 1 PE para trocar de lugar com ele e receber o efeito. No próximo turno, recebe +2 em testes de ataque contra o agressor."
    },
    {
        "codigo": 25,
        "Nome": "Ginasta",
        "Descrição": "Você dedicou grande parte da vida à ginástica e ao treinamento de acrobacias, desenvolvendo disciplina, técnica e domínio corporal para enfrentar situações perigosas.",
        "Pericia_1": "Acrobacia",
        "Pericia_2": "Reflexos",
        "Habilidade": "Mobilidade Acrobática: Recebe +2 na Defesa e aumenta seu deslocamento em 3 metros."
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
        "Descrição": "Você é uma pessoa criativa e curiosa que utiliza conhecimentos científicos e fenômenos paranormais para desenvolver invenções incomuns.",
        "Pericia_1": "Profissão (engenheiro)",
        "Pericia_2": "Vontade",
        "Habilidade": "Invenção Paranormal: Escolha um ritual de 1º círculo. Você possui um invento paranormal, um item de Categoria 0 que ocupa 1 espaço e permite executar esse ritual. Para ativá-lo, gaste uma ação e faça um teste de Profissão (engenheiro) com DT 15 +5 para cada ativação na mesma cena. Se passar, o invento executa o ritual em sua forma básica sem gastar PE. Se falhar, ele enguiça. Pode consertá-lo gastando uma ação de interlúdio."
    },
    {
        "codigo": 28,
        "Nome": "Jornalista",
        "Descrição": "Você investigava notícias e acontecimentos para jornais, televisão ou plataformas digitais. Sua busca pela verdade acabou levando você a descobrir o paranormal e se juntar à Ordem.",
        "Pericia_1": "Atualidades",
        "Pericia_2": "Investigação",
        "Habilidade": "Fontes Confiáveis: Uma vez por sessão, pode gastar 1 PE para contatar suas fontes. Pode repetir um teste realizado para encontrar uma pista, recebendo +5 no novo teste, ou obter outra informação relevante, a critério do mestre."
    },
    {
        "codigo": 29,
        "Nome": "Jovem Místico",
        "Descrição": "Você possui uma conexão profunda com sua espiritualidade, suas crenças ou o universo, o que tornou sua percepção do mundo diferente e favoreceu seu contato com o paranormal.",
        "Pericia_1": "Ocultismo",
        "Pericia_2": "Religião",
        "Habilidade": "A Culpa é das Estrelas: Escolha um número da sorte entre 1 e 6. No início de cada cena, pode gastar 1 PE e rolar 1d6. Se o resultado corresponder ao número escolhido, recebe +2 em testes de perícia até o fim da cena. Caso contrário, na próxima utilização, pode escolher mais um número da sorte. Quando obtém um resultado correspondente a um dos números escolhidos, volta a ter apenas um número da sorte."
    },
    {
        "codigo": 30,
        "Nome": "Legista do Turno da Noite",
        "Descrição": "Você trabalhava em um necrotério e, durante suas atividades noturnas, percebeu acontecimentos que revelaram que a morte nem sempre representa o fim.",
        "Pericia_1": "Ciências",
        "Pericia_2": "Medicina",
        "Habilidade": "Luto Habitual: Sofre apenas metade do dano mental ao presenciar situações relacionadas à rotina de um legista, a critério do mestre. Além disso, quando faz um teste de Medicina para primeiros socorros ou necropsia, pode gastar 2 PE para receber +5."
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
        "Descrição": "Você conhece regiões rurais e selvagens, seja por trabalhar como guia, biólogo de campo ou por ter grande interesse pela vida selvagem.",
        "Pericia_1": "Percepção",
        "Pericia_2": "Sobrevivência",
        "Habilidade": "Mapa Celeste: Desde que consiga enxergar o céu, sabe identificar os pontos cardeais e consegue retornar a qualquer lugar que já tenha visitado. Quando faz um teste de Sobrevivência, pode gastar 2 PE para rolar novamente e escolher o melhor resultado. Além disso, em cenas de interlúdio, considera condições de sono precárias como normais."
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
        "Descrição": "Você é um aventureiro subaquático, profissional ou amador, acostumado a explorar ambientes e mistérios nas profundezas.",
        "Pericia_1": "Atletismo",
        "Pericia_2": "Fortitude",
        "Habilidade": "Fôlego de Nadador: Recebe +5 PV e consegue prender a respiração por um número de rodadas igual ao dobro de seu Vigor. Além disso, quando passa em um teste de Atletismo para natação, avança seu deslocamento normal em vez de apenas metade."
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
        "Descrição": "Você trabalhava transportando pessoas ou cargas, seja como caminhoneiro, motorista de aplicativo, piloto ou outro profissional da direção.",
        "Pericia_1": "Pilotagem",
        "Pericia_2": "Reflexos",
        "Habilidade": "Mãos no Volante: Não sofre penalidades em testes de ataque por estar em um veículo em movimento. Quando está dirigindo e precisa fazer um teste de Pilotagem ou de resistência, pode gastar 2 PE para receber +5."
    },
    {
        "codigo": 38,
        "Nome": "Nerd Entusiasta",
        "Descrição": "Você dedica grande parte de seu tempo a assuntos como videogames, RPG de mesa, ficção científica e outros temas de interesse pessoal.",
        "Pericia_1": "Ciências",
        "Pericia_2": "Tecnologia",
        "Habilidade": "O Inteligentão: O bônus recebido ao utilizar a ação de interlúdio aumenta em um dado, passando de +1d6 para +2d6."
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
        "Descrição": "Você lecionava em uma escola ou universidade, compartilhando conhecimentos e ensinando diferentes disciplinas. Seu contato com pessoas e áreas do conhecimento acabou aproximando você do paranormal.",
        "Pericia_1": "Ciências",
        "Pericia_2": "Intuição",
        "Habilidade": "Aula de Campo: Uma vez por cena, pode gastar uma ação padrão e 2 PE para conceder +1 em um atributo de outro personagem em alcance curto até o fim da cena."
    },
    {
        "codigo": 42,
        "Nome": "Profetizado",
        "Descrição": "Você possui uma premonição sobre como será sua própria morte, recebida por meio de sonhos, pensamentos ou visões. Essa previsão influencia sua forma de enfrentar o perigo.",
        "Pericia_1": "Vontade",
        "Pericia_2": "Uma perícia relacionada à premonição",
        "Habilidade": "Luta ou Fuga: Recebe +2 em Vontade. Quando surge uma referência relacionada à sua premonição, recebe uma descarga de adrenalina e ganha +2 PE temporários, que duram até o fim da cena."
    },
    {
        "codigo": 43,
        "Nome": "Psicólogo",
        "Descrição": "Você estudou e trabalhou com a saúde mental humana, descobrindo que algumas aflições possuem origens relacionadas ao paranormal.",
        "Pericia_1": "Intuição",
        "Pericia_2": "Profissão (psicólogo)",
        "Habilidade": "Terapia: Pode utilizar Profissão (psicólogo) no lugar de Diplomacia. Uma vez por rodada, quando você ou um aliado em alcance curto falha em um teste de resistência contra um efeito que causa dano mental, pode gastar 2 PE e fazer um teste de Profissão (psicólogo), utilizando o resultado no lugar do teste de resistência falho."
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
        "Descrição": "Você investiga acontecimentos, entrevista pessoas e analisa informações em busca de histórias e verdades escondidas.",
        "Pericia_1": "Atualidades",
        "Pericia_2": "Investigação",
        "Habilidade": "Encontrar a Verdade: Pode usar Investigação no lugar de Diplomacia em testes para persuadir e mudar atitudes. Além disso, quando faz um teste de Investigação, pode gastar 2 PE para receber +3."
    },
    {
        "codigo": 46,
        "Nome": "Revoltado",
        "Descrição": "Alguma experiência marcante durante sua juventude despertou sua rebeldia e independência. Você aprendeu a depender de si mesmo e agora luta para impedir que outras pessoas passem por situações semelhantes.",
        "Pericia_1": "Furtividade",
        "Pericia_2": "Vontade",
        "Habilidade": "Antes Só: Recebe +1 na Defesa, em testes de perícia e no limite de PE por turno enquanto não houver aliados em alcance curto."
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

#Habilidades de Classes
habilidadesCombatente = [
    {
        "codigo": 0, 
        "Nome": "Ataque Especial", 
        "Descrição": """Quando faz um ataque, você pode gastar 2 PE para 
                    receber +5 no teste de ataque ou na rolagem de dano.
                    Conforme avança de NEX, você pode gastar +1 PE
                    para receber mais bônus de +5 (veja a Tabela 1.3).
                    Você pode aplicar cada bônus de +5 em ataque ou
                    dano. Por exemplo, em NEX 55%, você pode gastar
                    4 PE para receber +5 no teste de ataque e +10 na
                    rolagem de dano."""
    },
    {
        "codigo": 1, 
        "Nome": "Habilidade de Trilha", 
        "Descrição": """Em NEX 10% você escolhe uma das trilhas de combatente e recebe o primeiro
                    poder da trilha escolhida. Você recebe um novo poder da trilha escolhida em NEX 40%, 65% e 99%. Veja a
                    descrição das trilhas nas páginas 26 e 27."""
    },
    {
        "codigo": 2, 
        "Nome": "Poder de Combatente", 
        "Descrição": """Em NEX 15%, você recebe um poder de combatente à sua escolha. Você recebe um
                    novo poder de combatente em NEX 30% e a cada 15% de NEX subsequentes, conforme indicado na tabela.
                    Veja a lista de poderes a seguir."""
    },
    {
        "codigo": 3, 
        "Nome": "Aumento de Atributo", 
        "Descrição": """Em NEX 20%, e novamente
                    em NEX 50%, 80% e 95%, aumente um atributo a sua
                    escolha em +1. Você não pode aumentar um atributo
                    além de 5 desta forma."""
    },
    {
        "codigo": 4, 
        "Nome": "Grau de Treinamento", 
        "Descrição": """Em NEX 35%, e novamente
                    em NEX 70%, escolha um número de perícias treinadas igual a 2 + Int. Seu grau de treinamento nessas
                    perícias aumenta em um (de treinado para veterano
                    ou de veterano para expert)."""
    },
    {
        "codigo": 5, 
        "Nome": "Versatilidade", 
        "Descrição": """Em NEX 50%, escolha entre receber
                    um poder de combatente ou o primeiro poder de uma
                    trilha de combatente que não a sua."""
    }
];

habilidadesEspecialista = [
    {
        "codigo": 0, 
        "Nome": "Eclético", 
        "Descrição": """Quando faz um teste de uma
                    perícia, você pode gastar 2 PE para receber
                    os benefícios de ser treinado nesta perícia."""
    },
    {
        "codigo": 1, 
        "Nome": "Perito", 
        "Descrição": """Escolha duas perícias nas quais você é treinado (exceto Luta e Pontaria). Quando faz um teste
                        de uma dessas perícias, você pode gastar 2 PE para
                        somar +1d6 no resultado do teste. Conforme avança
                        de NEX, você pode gastar +1 PE para aumentar o dado
                        de bônus (veja a Tabela 1.4). Por exemplo, em NEX
                        55%, pode gastar 4 PE para receber +1d10 no teste."""
    },
    {
        "codigo": 2, 
        "Nome": "Habilidade de Trilha", 
        "Descrição": """Em NEX 10% você escolhe
                    uma das trilhas de especialista disponíveis e recebe o
                    primeiro poder da trilha escolhida. Você recebe um
                    novo poder da trilha escolhida respectivamente em
                    NEX 40%, 65% e 99%. Veja a descrição das trilhas nas
                    páginas 30 e 31."""
    },
    {
        "codigo": 3, 
        "Nome": "Poder de Especialista", 
        "Descrição": """ Em NEX 15%, você recebe
                    um poder de especialista à sua escolha. Você recebe
                    um novo poder de especialista em NEX 30% e a cada
                    15% de NEX subsequentes, conforme indicado na
                    tabela. Veja a lista de poderes a seguir."""
    },
    {
        "codigo": 4, 
        "Nome": "Aumento de Atributo", 
        "Descrição": """Em NEX 20%, e novamente
                    em NEX 50%, 80% e 95%, aumente um atributo a sua
                    escolha em +1. Você não pode aumentar um atributo
                    além de 5 desta forma."""
    },
    {
        "codigo": 5, 
        "Nome": "Grau de Treinamento", 
        "Descrição": """Em NEX 35%, e novamente
                    em NEX 70%, escolha um número de perícias treinadas igual a 5 + Int. Seu grau de treinamento nessas
                    perícias aumenta em um (de treinado para veterano
                    ou de veterano para expert)."""
    },
    {
        "codigo": 6, 
        "Nome": "Engenhosidade", 
        "Descrição": """Em NEX 40%, quando usa sua
                    habilidade Eclético, você pode gastar 2 PE adicionais
                    para receber os benefícios de ser veterano na perícia.
                    Em NEX 75%, pode gastar 4 PE adicionais para receber
                    os benefícios de ser expert na perícia."""
    },
    {
        "codigo": 7, 
        "Nome": "Versatilidade", 
        "Descrição": """Em NEX 50%, escolha entre receber
                    um poder de especialista ou o primeiro poder de uma
                    trilha de especialista que não a sua."""
    }
];

habilidadesOcultista = [
    {
        "codigo": 0, 
        "Nome": "Escolhido pelo Outro Lado", 
        "Descrição": """Você teve uma
                    experiência paranormal e foi marcado pelo Outro
                    Lado, absorvendo o conhecimento e poder necessários
                    para realizar rituais. Você pode lançar rituais de 1º
                    círculo. À medida que aumenta seu NEX, pode lançar
                    rituais de círculos maiores (2º círculo em NEX 25%, 
                    3º círculo em NEX 55% e 4º círculo em NEX 85%).
                    Você começa com três rituais de 1º círculo. Sempre
                    que avança de NEX, aprende um ritual de qualquer
                    círculo que possa lançar. Esses rituais não contam no
                    seu limite de rituais conhecidos. Veja o Capítulo 5
                    para as regras de rituais."""
    },
    {
        "codigo": 1, 
        "Nome": "Habilidade de Trilha", 
        "Descrição": """Em NEX 10% você escolhe
                    uma das trilhas de ocultista disponíveis e recebe o
                    primeiro poder da trilha escolhida. Você recebe um
                    novo poder da trilha escolhida respectivamente em
                    NEX 40%, 65% e 99%. Veja a descrição das trilhas nas
                    páginas 34 e 35."""
    },
    {
        "codigo": 2, 
        "Nome": "Poder de Ocultista", 
        "Descrição": """Em NEX 15%, você recebe
                    um poder de ocultista à sua escolha. Você recebe
                    um novo poder de ocultista em NEX 30% e a cada
                    15% de NEX subsequentes, conforme indicado na
                    tabela. Veja a lista de poderes a seguir."""
    },
    {
        "codigo": 3, 
        "Nome": "Aumento de Atributo", 
        "Descrição": """Em NEX 20%, e novamente
                    em NEX 50%, 80% e 95%, aumente um atributo a sua
                    escolha em +1. Você não pode aumentar um atributo
                    além de 5 desta forma."""
    },
    {
        "codigo": 4, 
        "Nome": "Grau de Treinamento", 
        "Descrição": """Em NEX 35%, e novamente
                        em NEX 70%, escolha um número de perícias treinadas igual a 3 + Int. 
                        Seu grau de treinamento nessas
                        perícias aumenta em um (de treinado para veterano
                        ou de veterano para expert)."""
    },
    {
        "codigo": 5, 
        "Nome": "Versatilidade", 
        "Descrição": """Em NEX 50%, escolha entre receber
                        um poder de ocultista ou o primeiro poder de uma
                        trilha de ocultista que não a sua."""
    }
];

#Poderes de Classes e Gerais
PoderesCombatente = [
    {
        "Codigo": "0",
        "Nome": "Armamento Pesado",
        "Descrição": "Você recebe proficiência com armas pesadas. Pré-requisito: For 2."
    },
    {
        "Codigo": "1",
        "Nome": "Artista Marcial",
        "Descrição": "Seus ataques desarmados causam 1d6 pontos de dano, podem causar dano letal e contam como armas ágeis. Em NEX 35%, o dano aumenta para 1d8 e, em NEX 70%, para 1d10."
    },
    {
        "Codigo": "2",
        "Nome": "Ataque de Oportunidade",
        "Descrição": "Sempre que um ser sair voluntariamente de um espaço adjacente ao seu, você pode gastar uma reação e 1 PE para fazer um ataque corpo a corpo contra ele."
    },
    {
        "Codigo": "3",
        "Nome": "Combater com Duas Armas",
        "Descrição": "Se estiver usando duas armas (e pelo menos uma for leve) e fizer a ação agredir, você pode fazer dois ataques, um com cada arma. Se fizer isso, sofre –O em todos os testes de ataque até o seu próximo turno. Pré-requisitos: Agi 3, treinado em Luta ou Pontaria."
    },
    {
        "Codigo": "4",
        "Nome": "Combate Defensivo",
        "Descrição": "Quando usa a ação agredir, você pode combater defensivamente. Se fizer isso, até seu próximo turno, sofre –O em todos os testes de ataque, mas recebe +5 na Defesa. Pré-requisito: Int 2."
    },
    {
        "Codigo": "5",
        "Nome": "Golpe Demolidor",
        "Descrição": "Quando usa a manobra quebrar ou ataca um objeto, você pode gastar 1 PE para causar dois dados de dano extra do mesmo tipo de sua arma. Pré-requisitos: For 2, treinado em Luta."
    },
    {
        "Codigo": "6",
        "Nome": "Golpe Pesado",
        "Descrição": "O dano de suas armas corpo a corpo aumenta em mais um dado do mesmo tipo."
    },
    {
        "Codigo": "7",
        "Nome": "Incansável",
        "Descrição": "Uma vez por cena, você pode gastar 2 PE para fazer uma ação de investigação adicional, mas deve usar Força ou Agilidade como atributo-base do teste."
    },
    {
        "Codigo": "8",
        "Nome": "Presteza Atlética",
        "Descrição": "Quando faz um teste de facilitar a investigação, você pode gastar 1 PE para usar Força ou Agilidade no lugar do atributo-base da perícia. Se passar no teste, o próximo aliado que usar seu bônus também recebe +O no teste."
    },
    {
        "Codigo": "9",
        "Nome": "Proteção Pesada",
        "Descrição": "Você recebe proficiência com Proteções Pesadas. Pré-requisito: NEX 30%."
    },
    {
        "Codigo": "10",
        "Nome": "Reflexos Defensivos",
        "Descrição": "Você recebe +2 em Defesa e em testes de resistência. Pré-requisitos: Agi 2."
    },
    {
        "Codigo": "11",
        "Nome": "Saque Rápido",
        "Descrição": "Você pode sacar ou guardar itens como uma ação livre (em vez de ação de movimento). Além disso, caso esteja usando a regra opcional de contagem de munição, uma vez por rodada pode recarregar uma arma de disparo como uma ação livre. Pré-requisito: treinado em Iniciativa."
    },
    {
        "Codigo": "12",
        "Nome": "Segurar o Gatilho",
        "Descrição": "Sempre que acerta um ataque com uma arma de fogo, pode fazer outro ataque com a mesma arma contra o mesmo alvo, pagando 2 PE por cada ataque já realizado no turno. Ou seja, pode fazer o primeiro ataque extra gastando 2 PE e, se acertar, pode fazer um segundo ataque extra gastando mais 4 PE e assim por diante, até errar um ataque ou atingir o limite de seus PE por rodada. Pré-requisito: NEX 60%."
    },
    {
        "Codigo": "13",
        "Nome": "Sentido Tático",
        "Descrição": "Você pode gastar uma ação de movimento e 2 PE para analisar o ambiente. Se fizer isso, recebe um bônus em Defesa e em testes de resistência igual ao seu Intelecto até o final da cena. Pré-requisitos: Int 2, treinado em Percepção e Tática."
    },
    {
        "Codigo": "14",
        "Nome": "Tanque de Guerra",
        "Descrição": "Se estiver usando uma proteção pesada, a Defesa e a resistência a dano que ela fornece aumentam em +2. Pré-requisito: Proteção Pesada."
    },
    {
        "Codigo": "15",
        "Nome": "Tiro Certeiro",
        "Descrição": "Se estiver usando uma arma de disparo, você soma sua Agilidade nas rolagens de dano e ignora a penalidade contra alvos envolvidos em combate corpo a corpo (mesmo se não usar a ação mirar). Pré-requisito: treinado em Pontaria."
    },
    {
        "Codigo": "16",
        "Nome": "Tiro de Cobertura",
        "Descrição": "Você pode gastar uma ação padrão e 1 PE para disparar uma arma de fogo na direção de um personagem no alcance da arma para forçá-lo a se proteger. Faça um teste de Pontaria contra a Vontade do alvo. Se vencer, até o início do seu próximo turno o alvo não pode sair do lugar onde está e sofre –5 em testes de ataque. A critério do mestre, o alvo recebe +5 no teste de Vontade se estiver em um lugar extremamente perigoso, como uma casa em chamas ou um barco afundando. Este é um efeito de medo."
    },
    {
        "Codigo": "17",
        "Nome": "Transcender",
        "Descrição": "Escolha um poder paranormal. Você recebe o poder escolhido, mas não ganha Sanidade neste aumento de NEX. Você pode escolher este poder várias vezes."
    },
    {
        "Codigo": "18",
        "Nome": "Treinamento em Perícia",
        "Descrição": "Escolha duas perícias. Você se torna treinado nessas perícias. A partir de NEX 35%, pode escolher perícias nas quais já é treinado para se tornar veterano. A partir de NEX 70%, pode escolher perícias nas quais já é veterano para se tornar expert. Você pode escolher este poder várias vezes."
    }
];

PoderesEspecialista = [
    {
        "Codigo": "0",
        "Nome": "Artista Marcial",
        "Descrição": "Seus ataques desarmados causam 1d6 pontos de dano, podem causar dano letal e contam como armas ágeis. Em NEX 35%, o dano aumenta para 1d8 e, em NEX 70%, para 1d10."
    },
    {
        "Codigo": "1",
        "Nome": "Balística Avançada",
        "Descrição": "Você recebe proficiência com armas táticas de fogo e +2 em rolagens de dano com essas armas."
    },
    {
        "Codigo": "2",
        "Nome": "Conhecimento Aplicado",
        "Descrição": "Quando faz um teste de perícia (exceto Luta e Pontaria), você pode gastar 2 PE para mudar o atributo-base da perícia para Int. Pré-requisito: Int 2."
    },
    {
        "Codigo": "3",
        "Nome": "Hacker",
        "Descrição": "Você recebe +5 em testes de Tecnologia para invadir sistemas e diminui o tempo necessário para hackear qualquer sistema para uma ação completa. Pré-requisito: treinado em Tecnologia."
    },
    {
        "Codigo": "4",
        "Nome": "Mãos Rápidas",
        "Descrição": "Ao fazer um teste de Crime, você pode pagar 1 PE para fazê-lo como uma ação livre. Pré-requisitos: Agi 3, treinado em Crime."
    },
    {
        "Codigo": "5",
        "Nome": "Mochila de Utilidades",
        "Descrição": "Um item a sua escolha (exceto armas) conta como uma categoria abaixo e ocupa 1 espaço a menos."
    },
    {
        "Codigo": "6",
        "Nome": "Movimento Tático",
        "Descrição": "Você pode gastar 1 PE para ignorar a penalidade em deslocamento por terreno difícil e por escalar até o final do turno. Pré-requisito: treinado em Atletismo."
    },
    {
        "Codigo": "7",
        "Nome": "Na Trilha Certa",
        "Descrição": "Sempre que tiver sucesso em um teste para procurar pistas, você pode gastar 1 PE para receber +O no próximo teste. Os custos e os bônus são cumulativos (se passar num segundo teste, pode pagar 2 PE para receber um total de +OO no próximo teste, e assim por diante)."
    },
    {
        "Codigo": "8",
        "Nome": "Nerd",
        "Descrição": "Você é um repositório de conhecimento útil (e inútil). Uma vez por cena, pode gastar 2 PE para fazer um teste de Atualidades (DT 20). Se passar, recebe uma informação útil para essa cena (se for uma investigação, uma dica para uma pista; se for um combate, uma fraqueza de um inimigo, e assim por diante). A fonte da informação pode ser desde um livro antigo que você leu na biblioteca até um episódio de sua série de ficção favorita."
    },
    {
        "Codigo": "9",
        "Nome": "Ninja Urbano",
        "Descrição": "Você recebe proficiência com armas táticas de ataque corpo a corpo e de disparo (exceto de fogo) +2 em rolagens de dano com essas armas."
    },
    {
        "Codigo": "10",
        "Nome": "Pensamento Ágil",
        "Descrição": "Uma vez por rodada, durante uma cena de investigação, você pode gastar 2 PE para fazer uma ação de procurar pistas adicional."
    },
    {
        "Codigo": "11",
        "Nome": "Perito em Explosivos",
        "Descrição": "Você soma seu Intelecto na DT para resistir aos seus explosivos e pode excluir dos efeitos da explosão um número de alvos igual ao seu valor de Intelecto."
    },
    {
        "Codigo": "12",
        "Nome": "Primeira Impressão",
        "Descrição": "Você recebe +OO no primeiro teste de Diplomacia, Enganação, Intimidação ou Intuição que fizer em uma cena."
    },
    {
        "Codigo": "13",
        "Nome": "Transcender",
        "Descrição": "Escolha um poder paranormal. Você recebe o poder escolhido, mas não ganha Sanidade neste aumento de NEX. Você pode escolher este poder várias vezes."
    },
    {
        "Codigo": "14",
        "Nome": "Treinamento em Perícia",
        "Descrição": "Escolha duas perícias. Você se torna treinado nessas perícias. A partir de NEX 35%, pode escolher perícias nas quais já é treinado para se tornar veterano. A partir de NEX 70%, pode escolher perícias nas quais já é veterano para se tornar expert. Você pode escolher este poder várias vezes."
    }
];

PoderesOcultista = [
    {
        "Codigo": "0",
        "Nome": "Camuflar Ocultismo",
        "Descrição": "Você pode gastar uma ação livre para esconder símbolos e sigilos que estejam desenhados ou gravados em objetos ou em sua pele, tornando-os invisíveis para outras pessoas além de você mesmo. Além disso, quando lança um ritual, pode gastar +2 PE para lançá-lo sem usar componentes ritualísticos e sem gesticular (o que permite conjurar um ritual com as mãos presas), usando apenas concentração. Outros seres só perceberão que você lançou um ritual se passarem num teste de Ocultismo (DT 25)."
    },
    {
        "Codigo": "1",
        "Nome": "Criar Selo",
        "Descrição": "Você sabe fabricar selos paranormais de rituais que conheça. Fabricar um selo gasta uma ação de interlúdio e um número de PE iguais ao custo de conjurar o ritual. Você pode ter um número máximo de selos criados a qualquer momento igual à sua Presença."
    },
    {
        "Codigo": "2",
        "Nome": "Envolto em Mistério",
        "Descrição": "Sua aparência e postura assombrosas o permitem manipular e assustar pessoas ignorantes ou supersticiosas. O mestre define o que exatamente você pode fazer e quem se encaixa nessa descrição. Como regra geral, você recebe +5 em Enganação e Intimidação contra pessoas não treinadas em Ocultismo."
    },
    {
        "Codigo": "3",
        "Nome": "Especialista em Elemento",
        "Descrição": "Escolha um elemento. A DT para resistir aos seus rituais desse elemento aumenta em +2."
    },
    {
        "Codigo": "4",
        "Nome": "Ferramentas Paranormais",
        "Descrição": "Você reduz a categoria de um item paranormal em I e pode ativar itens paranormais sem pagar seu custo em PE."
    },
    {
        "Codigo": "5",
        "Nome": "Fluxo de Poder",
        "Descrição": "Você pode manter dois efeitos sustentados de rituais ativos simultaneamente com apenas uma ação livre, pagando o custo de cada efeito separadamente. Pré-requisito: NEX 60%."
    },
    {
        "Codigo": "6",
        "Nome": "Guiado pelo Paranormal",
        "Descrição": "Uma vez por cena, você pode gastar 2 PE para fazer uma ação de investigação adicional."
    },
    {
        "Codigo": "7",
        "Nome": "Identificação Paranormal",
        "Descrição": "Você recebe +10 em testes de Ocultismo para identificar criaturas, objetos ou rituais."
    },
    {
        "Codigo": "8",
        "Nome": "Improvisar Componentes",
        "Descrição": "Uma vez por cena, você pode gastar uma ação completa para fazer um teste de Investigação (DT 15). Se passar, encontra objetos que podem servir como componentes ritualísticos de um elemento à sua escolha. O mestre define se é possível usar esse poder na cena atual."
    },
    {
        "Codigo": "9",
        "Nome": "Intuição Paranormal",
        "Descrição": "Sempre que usa a ação facilitar investigação, você soma seu Intelecto ou Presença no teste (à sua escolha)."
    },
    {
        "Codigo": "10",
        "Nome": "Mestre em Elemento",
        "Descrição": "Escolha um elemento. O custo para lançar rituais desse elemento diminui em –1 PE. Pré-requisitos: Especialista em Elemento no elemento escolhido, NEX 45%."
    },
    {
        "Codigo": "11",
        "Nome": "Ritual Potente",
        "Descrição": "Você soma seu Intelecto nas rolagens de dano ou nos efeitos de cura de seus rituais. Pré-requisito: Int 2."
    },
    {
        "Codigo": "12",
        "Nome": "Ritual Predileto",
        "Descrição": "Escolha um ritual que você conhece. Você reduz em –1 PE o custo do ritual. Essa redução se acumula com reduções fornecidas por outras fontes."
    },
    {
        "Codigo": "13",
        "Nome": "Tatuagem Ritualística",
        "Descrição": "Símbolos marcados em sua pele reduzem em –1 PE o custo de rituais de alcance pessoal que têm você como alvo."
    },
    {
        "Codigo": "14",
        "Nome": "Transcender",
        "Descrição": "Escolha um poder paranormal. Você recebe o poder escolhido, mas não ganha Sanidade neste aumento de NEX. Você pode escolher este poder várias vezes."
    },
    {
        "Codigo": "15",
        "Nome": "Treinamento em Perícia",
        "Descrição": "Escolha duas perícias. Você se torna treinado nessas perícias. A partir de NEX 35%, pode escolher perícias nas quais já é treinado para se tornar veterano. A partir de NEX 70%, pode escolher perícias nas quais já é veterano para se tornar expert. Você pode escolher este poder várias vezes."
    }
];



#Seleção de Origens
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
        print(textwrap.fill(f"Descrição: {origemEscolhida['Descrição']}", width=50))

        print("")
        print("Perícias:")
        for i in range(1, 3):
            pericia = origemEscolhida[f"Pericia_{i}"]

            if pericia != "":
                print(f"- {pericia}")

        print("\nHabilidade:")
        print(textwrap.fill(origemEscolhida["Habilidade"], width= 50))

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
     pontosEsforço = 2 + atributosTotais[3]
     pontosSanidade = 12;

if classe == 2:
     pontosVida = 16 + atributosTotais[4]
     pontosEsforço = 3 + atributosTotais[3]
     pontosSanidade = 16;

if classe == 3:
     pontosVida = 12 + atributosTotais[4]
     pontosEsforço = 4 + atributosTotais[3]
     pontosSanidade = 20;

print("");
print("Pontos de vida: ", pontosVida, "|", "Pontos de Esforço: ", pontosEsforço, "|", "Pontos de Sanidade: ", pontosSanidade);

#Determinação de nível (NEX) de personagem
print("");
print("NEX = Nível de Exposição Paranormal");
print("Nível de personagem Exemplo: Nível 0 = NEX 0%, Nível 1 = NEX 5%, Nível 2 = NEX 10%");
print("");

while True:
    nivelPersonagem = int(input("Digite o nível do seu personagem: "));

    if (type(nivelPersonagem) == int) and nivelPersonagem > 0:
        print("Nível aceito.")
        print("")
        nexPersonagem = nivelPersonagem * 5
        break;

    else:
        continue;

if classe == 1:
     pontosVida = pontosVida + ((4 + atributosTotais[4]) * (nivelPersonagem - 1))
     pontosEsforço = pontosEsforço + ((2 + atributosTotais[3]) * (nivelPersonagem - 1))
     pontosSanidade = pontosSanidade + (3 * (nivelPersonagem - 1));

if classe == 2:
     pontosVida = pontosVida + ((3 + atributosTotais[4]) * (nivelPersonagem - 1))
     pontosEsforço = pontosEsforço + ((3 + atributosTotais[3]) * (nivelPersonagem - 1))
     pontosSanidade = pontosSanidade + (4 * (nivelPersonagem - 1));

if classe == 3:
     pontosVida = pontosVida + ((2 + atributosTotais[4]) * (nivelPersonagem - 1))
     pontosEsforço = pontosEsforço + ((4 + atributosTotais[3]) * (nivelPersonagem - 1))
     pontosSanidade = pontosSanidade + (5 * (nivelPersonagem - 1));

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