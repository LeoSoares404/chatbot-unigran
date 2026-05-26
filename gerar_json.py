import json

dados = {
  "intencoes": [
    # ─── EAD ───────────────────────────────────────────────
    {
      "tag": "o_que_e_ead",
      "padroes": ["O que é o EAD da UNIGRAN", "Como funciona a graduação a distância", "A UNIGRAN oferece cursos online", "modalidade EAD da UNIGRAN"],
      "respostas": ["A UNIGRAN oferece cursos de Graduação EAD totalmente online com flexibilidade de horário e local. As aulas são na Plataforma do Aluno, com videoaulas, materiais digitais e interação com professores. O modelo foca em uma disciplina por mês. São mais de 37 graduações 100% a distância. Acesse: https://www.unigran.br/cursos/ead-graduacao"]
    },
    {
      "tag": "cursos_ead",
      "padroes": ["Quais cursos de graduação EAD a UNIGRAN oferece", "Que graduações posso fazer a distância", "A UNIGRAN tem Administração EAD", "cursos mais procurados no EAD", "A UNIGRAN tem Pedagogia ou Direito no EAD", "lista de cursos ead", "todos os cursos online", "quais cursos ead tem"],
      "respostas": ["A UNIGRAN EAD oferece mais de 37 graduações a distância: Administração, Administração 360º, Agronegócio, Agropecuária, Análise e Desenvolvimento de Sistemas, Análise e Desenvolvimento de Sistemas 360º, Ciências Contábeis, Ciências Contábeis 360º, Ciências Econômicas, Comércio Exterior, Design de Interiores, Design de Interiores 360º, Engenharia de Software, Engenharia de Software 360º, Letras, Negócios Imobiliários, Pedagogia, Processos Gerenciais, Produção Publicitária, Serviço Social e Teologia. Acesse: https://www.unigran.br/cursos/ead-graduacao"]
    },
    {
      "tag": "modelo_360_ead",
      "padroes": ["o que é curso 360", "modelo 360", "diferença do 360", "curso regular ou 360"],
      "respostas": ["Os cursos com metodologia 360º são formatos inovadores voltados para aprendizagem mais imersiva e dinâmica, conectada diretamente com as competências exigidas pelo mercado de trabalho atual, otimizando o tempo do estudante."]
    },
    {
      "tag": "diploma_ead_validade",
      "padroes": ["O diploma do EAD da UNIGRAN é reconhecido", "certificado do curso a distância tem validade", "Diploma EAD vale para concurso público", "diploma EAD é igual ao presencial"],
      "respostas": ["Sim! O diploma da UNIGRAN EAD possui a mesma validade que o presencial. Os cursos são reconhecidos pelo MEC e o diploma é idêntico ao presencial, sem indicação da modalidade. Vale para concursos públicos, registro em conselhos profissionais e demais finalidades. A UNIGRAN possui nota 4 no IGC do MEC."]
    },
    {
      "tag": "plataforma_ead",
      "padroes": ["Como acesso as aulas do EAD", "Onde fica a plataforma online da UNIGRAN EAD", "Como funciona a plataforma de ensino", "O aluno tem acesso a videoaulas", "Como entro no ambiente virtual"],
      "respostas": ["Ao se matricular, o aluno recebe acesso à Plataforma do Aluno em https://plataformaead.unigran.br. Por ela, é possível assistir videoaulas, acessar materiais, guias de aprendizagem e interagir com professores. Pode ser acessada de qualquer dispositivo com internet, a qualquer hora e lugar."]
    },
    {
      "tag": "polos_ead",
      "padroes": ["A UNIGRAN EAD tem polos presenciais", "Preciso ir a algum polo para o EAD", "Onde ficam os polos da UNIGRAN EAD", "A UNIGRAN tem polo em Campo Grande", "Quantos polos a UNIGRAN EAD tem"],
      "respostas": ["Sim, a UNIGRAN EAD possui mais de 150 polos em todo o Brasil. Em Campo Grande há duas unidades: Unidade Centro (Rua Abrão J. Rahe, 325) e Unidade Guaicurus (Rua Marquês de Olinda, 1069). A UNIGRAN também está presente em Alemanha, Bélgica, Espanha, Holanda, Inglaterra, Irlanda, Itália, Portugal, Suíça, EUA e Japão."]
    },
    {
      "tag": "inscricao_ead",
      "padroes": ["Como me inscrever no vestibular EAD", "Como faço para entrar no EAD", "Qual o processo seletivo para o EAD", "Onde me matriculo no EAD", "A UNIGRAN aceita nota do ENEM para o EAD", "como entrar ead", "formas de ingresso ead", "vestibular ead"],
      "respostas": ["Para ingressar no EAD da UNIGRAN, você pode: 1) Vestibular online pelo site oficial; 2) Nota do ENEM (matrícula direta sem vestibular); 3) Portador de Diploma (dispensado da prova); 4) Transferência de outra instituição. Acesse: https://www.unigran.br/ead/vestibular/inscricao"]
    },
    {
      "tag": "modelo_pedagogico_ead",
      "padroes": ["Como é a metodologia de ensino do EAD", "A UNIGRAN EAD usa o método de uma disciplina por mês", "Como são organizadas as disciplinas no EAD", "Qual é o diferencial do método EAD"],
      "respostas": ["A UNIGRAN EAD adota o modelo de uma disciplina por mês, permitindo foco total em um conteúdo por vez. As aulas são online com videoaulas, materiais digitais, guias de estudo e ferramentas de IA. O aluno tem total flexibilidade e conta com professores mestres e doutores para tirar dúvidas."]
    },
    # ─── CURSOS PRESENCIAIS ────────────────────────────────
    {
      "tag": "cursos_presenciais",
      "padroes": ["Quais cursos presenciais a UNIGRAN oferece", "lista de cursos presenciais", "graduação presencial", "o que tem para estudar presencial", "todos os cursos presenciais", "quais faculdades tem"],
      "respostas": ["A UNIGRAN Capital oferece os seguintes cursos presenciais: Administração, Agronegócio, Arquitetura e Urbanismo, Biomedicina, Ciências Contábeis, Design de Interiores, Direito, Educação Física (Bacharelado e Licenciatura), Enfermagem, Engenharia de Software, Estética e Cosmética, Fisioterapia, Psicologia e Radiologia."]
    },
    {
      "tag": "cursos_saude_presencial",
      "padroes": ["cursos de saúde presenciais", "área da saúde presencial", "quais tem na saúde"],
      "respostas": ["Na área da Saúde, a UNIGRAN Capital oferece presencialmente: Biomedicina, Educação Física (Bacharelado), Enfermagem, Estética e Cosmética, Fisioterapia, Psicologia e Radiologia."]
    },
    {
      "tag": "cursos_exatas_presencial",
      "padroes": ["cursos de exatas presenciais", "engenharia presencial", "arquitetura presencial", "tecnologia presencial", "engenharia de software presencial"],
      "respostas": ["Nas áreas de Exatas, Engenharia e Tecnologia, a UNIGRAN Capital oferece presencialmente: Arquitetura e Urbanismo e Engenharia de Software."]
    },
    {
      "tag": "curso_direito",
      "padroes": ["curso de direito", "direito presencial", "quero ser advogado", "advocacia"],
      "respostas": ["Sim! O curso de Direito (Bacharelado) é oferecido presencialmente na UNIGRAN Capital em Campo Grande."]
    },
    # ─── PÓS-GRADUAÇÃO ─────────────────────────────────────
    {
      "tag": "pos_graduacao",
      "padroes": ["quais pós-graduações", "lista de pós", "pós presencial", "especialização presencial", "cursos de pós-graduação"],
      "respostas": ["A UNIGRAN Capital oferece pós-graduações presenciais nas áreas de Saúde (Análises Clínicas, Fisioterapia, Hematologia, Microbiologia, Nutrição Esportiva), Direito (Penal, Processual Civil e Público), Comunicação e Gestão (Speakers e Liderança 4.0) e Engenharia (MBA Rotas Bioceânicas)."]
    },
    {
      "tag": "pos_saude",
      "padroes": ["pós na área da saúde", "especialização saúde", "pós saúde"],
      "respostas": ["Na área da Saúde, os cursos de pós-graduação presenciais são: Análises Clínicas e Toxicologia, Biomecânica e Fisiologia Aplicada ao Treinamento, Fisioterapia Traumato-Ortopédica, Hematologia e Hemoterapia, Microbiologia Avançada e Nutrição Esportiva."]
    },
    {
      "tag": "pos_direito",
      "padroes": ["pós em direito", "especialização direito", "pós direito"],
      "respostas": ["Para a área de Direito, a UNIGRAN Capital oferece três especializações presenciais: Direito Penal e Processo Penal, Direito Processual Civil e Direito Público."]
    },
    # ─── INSTITUCIONAL ─────────────────────────────────────
    {
      "tag": "historia_unigran",
      "padroes": ["Qual é a história da UNIGRAN", "Quando a UNIGRAN foi fundada", "Como surgiu a UNIGRAN Capital", "De onde veio a UNIGRAN", "quem é a unigran", "sobre a faculdade"],
      "respostas": ["A UNIGRAN Capital instalou-se em Campo Grande em abril de 2008, trazendo a tradição de mais de 40 anos da UNIGRAN Educacional de Dourados (MS). Em 2018 conquistou o Conceito Institucional máximo (CI 5) do MEC, sendo a única IES de Campo Grande a atingi-lo. Em 2019 foi credenciada como Centro Universitário pelo MEC."]
    },
    {
      "tag": "missao_valores",
      "padroes": ["Qual é a missão da UNIGRAN", "Quais são os valores da UNIGRAN", "O que a UNIGRAN busca", "Qual é o propósito da UNIGRAN"],
      "respostas": ["A missão da UNIGRAN Capital é promover educação superior de excelência de forma criativa, inovadora, empreendedora e sustentável, sob os princípios da democracia, ética e justiça social. Seu propósito é a Formação para a Vida, abrangendo o desenvolvimento humano integral."]
    },
    {
      "tag": "qualidade_mec",
      "padroes": ["Qual é a nota da UNIGRAN no MEC", "A UNIGRAN tem boa avaliação", "índices de qualidade da UNIGRAN", "IGC da UNIGRAN", "nota mec", "diferenciais", "vantagens de estudar"],
      "respostas": ["A UNIGRAN Capital possui nota 4 no IGC do MEC desde 2014, sendo a 1ª entre todas as IES públicas e privadas do MS e 4ª no Centro-Oeste. Em 2018 conquistou CI 5 (nota máxima). Em 2025, foi reconhecida pelo oitavo ano consecutivo como a melhor instituição particular do MS. Conta com laboratórios modernos, óculos de realidade virtual, impressora 3D e é parceira oficial do Google."]
    },
    {
      "tag": "estrutura_campus",
      "padroes": ["Como é a estrutura da UNIGRAN", "A UNIGRAN tem laboratórios", "Onde fica a UNIGRAN Capital", "A UNIGRAN tem clínicas", "endereço", "onde fica", "localização"],
      "respostas": ["A UNIGRAN Capital está na Rua Abraão Júlio Rahe, 325, Bairro Centro/Monte Castelo, Campo Grande/MS. Conta com biblioteca, academia-escola, clínicas-escola de atendimento à comunidade, laboratórios por área, laboratórios de informática, escritório modelo de Design de Interiores e laboratório de análises clínicas aberto à população."]
    },
    {
      "tag": "contato",
      "padroes": ["telefone", "contato", "whatsapp", "falar com atendente", "número", "email", "ouvidoria"],
      "respostas": ["Você pode entrar em contato com a UNIGRAN Capital pelo telefone (67) 3389-3389 ou acessar o site https://www.unigran.br. Endereço: Rua Abrão Júlio Rahe, 325, Bairro Centro/Monte Castelo, Campo Grande/MS, CEP 79.010-010."]
    },
    {
      "tag": "responsabilidade_social",
      "padroes": ["A UNIGRAN tem ações sociais", "A UNIGRAN oferece serviços gratuitos", "projetos sociais da UNIGRAN", "UNIGRAN contribui com a sociedade"],
      "respostas": ["Sim! A UNIGRAN Capital possui o Selo de Responsabilidade Social da ABMES e oferece serviços à comunidade como clínicas-escola de Psicologia, Fisioterapia, Nutrição e laboratório de análises clínicas aberto ao público, além de projetos de extensão e pesquisa científica."]
    },
    # ─── INTERNACIONALIZAÇÃO ───────────────────────────────
    {
      "tag": "internacionalizacao",
      "padroes": ["O que é o programa de internacionalização", "A UNIGRAN tem intercâmbio", "Como funciona a internacionalização na UNIGRAN", "O que a UNIGRAN oferece em intercâmbio"],
      "respostas": ["A UNIGRAN Campo Grande possui programa de internacionalização com convênios com universidades estrangeiras na Argentina, Chile, Espanha e Chipre. O programa abrange intercâmbio de alunos, professores e pesquisadores. Acesse: https://www.unigran.br/campogrande/internacionalizacao/apresentacao"]
    },
    {
      "tag": "universidades_parceiras",
      "padroes": ["Com quais universidades do exterior a UNIGRAN tem convênio", "universidades internacionais parceiras", "A UNIGRAN tem parceria na Europa", "Em quais países a UNIGRAN tem acordos"],
      "respostas": ["A UNIGRAN tem convênios com: Universidade Católica de Santiago del Estero (Argentina), Universidade Arturo Prat (Chile), Universidade Nebrija de Madri (Espanha), Universidade de Sevilha (Espanha) e Universidade de Nicosia (Chipre). Também participa do Programa ABMES Internacional."]
    },
    {
      "tag": "intercambio_alunos",
      "padroes": ["Posso fazer intercâmbio sendo aluno da UNIGRAN", "A UNIGRAN oferece mobilidade internacional", "Como funciona o intercâmbio para o exterior", "Aluno da UNIGRAN pode estudar em outro país"],
      "respostas": ["Sim! A UNIGRAN oferece mobilidade acadêmica internacional por meio dos convênios com universidades na Argentina, Chile, Espanha e Chipre. Para saber quais programas estão disponíveis e como se candidatar, acesse: https://www.unigran.br/campogrande/internacionalizacao/apresentacao"]
    },
    {
      "tag": "alunos_estrangeiros",
      "padroes": ["A UNIGRAN aceita alunos estrangeiros", "Como um aluno do exterior pode estudar na UNIGRAN", "Estudantes internacionais podem se matricular"],
      "respostas": ["Sim! A UNIGRAN recebe estudantes estrangeiros e auxilia na revalidação de documentos do ensino médio, faz adequações pedagógicas e conta com professores preparados para atendimento em outros idiomas."]
    },
    # ─── CONVÊNIOS ─────────────────────────────────────────
    {
      "tag": "convenios_empresas",
      "padroes": ["O que são os convênios da UNIGRAN", "Como funcionam as parcerias", "A UNIGRAN tem convênios com empresas", "programa de convênios", "Quais empresas têm convênio", "empresas parceiras", "lista de empresas conveniadas"],
      "respostas": ["A UNIGRAN possui mais de 1600 empresas parceiras no programa UNIGRAN para Empresas. Entre elas: Atacadão, BRF, Bunge, JBS, Sicredi, Coamo, entre outras. Funcionários e seus dependentes de primeiro grau têm descontos nas mensalidades de graduação e pós-graduação (presencial, semipresencial e EAD)."]
    },
    {
      "tag": "beneficios_convenio",
      "padroes": ["Quais são os benefícios do convênio", "Que vantagens tenho sendo de empresa conveniada", "Funcionário de empresa parceira tem desconto", "Quais descontos os conveniados recebem"],
      "respostas": ["Funcionários de empresas conveniadas têm descontos nas mensalidades de graduação e pós-graduação (exceto Odontologia e Gastronomia presencial). O benefício se estende a dependentes de primeiro grau e cônjuges. O desconto é mantido durante todo o curso, renovado a cada matrícula semestral."]
    },
    {
      "tag": "como_aderir_convenio",
      "padroes": ["Como minha empresa pode fazer convênio com a UNIGRAN", "Quero firmar parceria com a UNIGRAN", "Como cadastrar minha empresa como conveniada", "Como aderir ao programa de convênios"],
      "respostas": ["Para firmar convênio com a UNIGRAN, entre em contato pelo telefone (67) 3389-3389 ou acesse https://www.unigran.br/campogrande/convenios. A participação é gratuita para a empresa e está disponível para empresas, sindicatos e associações."]
    },
    {
      "tag": "pibic",
      "padroes": ["O que significa PIBIC", "O que é o PIBIC da UNIGRAN", "bolsa de iniciação científica", "pesquisa científica na UNIGRAN"],
      "respostas": ["PIBIC significa Programa Institucional de Bolsas de Iniciação Científica. Oferece oportunidades para estudantes participarem de projetos de pesquisa científica na UNIGRAN."]
    },
    {
      "tag": "balcao_empregos",
      "padroes": ["Qual é a finalidade da banca de empregos", "Balcão de Emprego da UNIGRAN", "estágio", "vagas de emprego UNIGRAN", "como conseguir emprego pela UNIGRAN"],
      "respostas": ["O Balcão de Empregos da UNIGRAN facilita o ingresso dos alunos no mercado de trabalho e auxilia empresas no recrutamento de pessoal qualificado. A Central de Estágios conecta alunos a empresas parceiras."]
    },
    {
      "tag": "desconto_bolsa",
      "padroes": ["desconto", "bolsa de estudo", "promoção", "vestibular com desconto", "como conseguir bolsa"],
      "respostas": ["A UNIGRAN realiza campanhas com condições especiais como descontos na matrícula de graduação presencial, semipresencial e EAD. Também aceita PROUNI e FIES. Entre em contato pelo (67) 3389-3389 para saber as ofertas atuais."]
    },
    {
      "tag": "saudacao",
      "padroes": ["oi", "olá", "bom dia", "boa tarde", "boa noite", "hey", "ola"],
      "respostas": ["Olá! Bem-vindo ao assistente virtual da UNIGRAN! Como posso te ajudar?", "Oi! Sou o chatbot da UNIGRAN Capital. Em que posso ajudar?"]
    },
    {
      "tag": "despedida",
      "padroes": ["tchau", "até logo", "obrigado", "valeu", "até mais", "fui"],
      "respostas": ["Foi um prazer ajudar! Bons estudos na UNIGRAN! 🎓", "Qualquer dúvida é só chamar. Até mais! 👋"]
    }
  ]
}

with open("data/conhecimento.json", "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=2)

print(f"✅ JSON gerado com sucesso! {len(dados['intencoes'])} intenções criadas.")