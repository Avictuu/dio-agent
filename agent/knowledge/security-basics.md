# Fundamentos de Segurança

Este arquivo contém os conceitos básicos de segurança da informação que a skill `vulnerability-analysis` usa como referência ao explicar riscos para o estudante.

## Vulnerabilidade, ameaça e risco

Esses três termos são usados como sinônimos no dia a dia, mas têm significados técnicos diferentes:

- **Vulnerabilidade**: uma falha ou fraqueza em um sistema, código ou processo que pode ser explorada (ex: uma consulta SQL montada por concatenação de strings, sem validação da entrada do usuário).
- **Ameaça**: algo ou alguém com potencial de explorar uma vulnerabilidade (ex: um atacante tentando injetar SQL no formulário de login).
- **Risco**: a combinação entre a probabilidade de uma ameaça explorar uma vulnerabilidade e o impacto que isso causaria. Risco é o que efetivamente importa priorizar: uma vulnerabilidade grave num sistema sem acesso externo pode ser um risco baixo; uma vulnerabilidade simples num sistema exposto à internet pode ser um risco alto.

Resumindo: vulnerabilidade é a porta destrancada, ameaça é quem pode tentar abri-la, e risco é o quanto isso realmente importa, considerando o que tem do outro lado da porta.

## A tríade CID (Confidencialidade, Integridade, Disponibilidade)

Toda vulnerabilidade de segurança compromete pelo menos um desses três pilares:

- **Confidencialidade**: garantir que a informação só seja acessada por quem tem autorização. Uma SQL Injection que expõe senhas de outros usuários quebra a confidencialidade.
- **Integridade**: garantir que a informação não seja alterada de forma não autorizada. Um ataque que permite editar registros de outras pessoas quebra a integridade.
- **Disponibilidade**: garantir que o sistema e a informação estejam acessíveis quando necessário. Um ataque de negação de serviço (DoS) quebra a disponibilidade.

Ao analisar uma vulnerabilidade, é uma boa prática identificar qual (ou quais) desses três pilares ela compromete — isso ajuda a explicar o impacto real de forma concreta, em vez de só dizer "isso é perigoso".

## Boas práticas gerais (prevenção)

- **Nunca confie na entrada do usuário.** Toda entrada externa (formulário, URL, cabeçalho HTTP, arquivo enviado) deve ser validada e tratada como potencialmente maliciosa.
- **Use consultas parametrizadas** em vez de concatenar strings para montar comandos SQL — isso elimina a classe inteira de vulnerabilidades de SQL Injection.
- **Princípio do menor privilégio.** Cada usuário, processo ou serviço deve ter apenas o acesso mínimo necessário para fazer seu trabalho.
- **Nunca armazene senhas em texto puro.** Use funções de hash projetadas para senhas (como bcrypt ou Argon2), nunca hashes genéricos como MD5 ou SHA-256 sozinhos.
- **Mantenha dependências e sistemas atualizados.** Boa parte dos ataques reais explora vulnerabilidades já conhecidas e corrigidas, em sistemas desatualizados.
- **Defesa em profundidade.** Não dependa de uma única camada de proteção — combine validação de entrada, controle de acesso, criptografia e monitoramento.
- **Documente e teste.** Toda correção de segurança deve ser validada (não basta aplicar a mudança e assumir que funcionou — é preciso confirmar que a falha foi de fato mitigada).

## Referências usadas nesta especialização

- [MITRE ATT&CK](https://attack.mitre.org/): catálogo de técnicas e táticas reais usadas por atacantes.
- [CWE (Common Weakness Enumeration)](https://cwe.mitre.org/): catálogo de categorias de falhas de software (ex: CWE-89 para SQL Injection).
- [OWASP Top 10](https://owasp.org/www-project-top-ten/): lista dos riscos mais críticos em aplicações web, mantida pela comunidade OWASP.
