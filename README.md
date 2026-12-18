# PSA — Password Strength Analyzer

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-ESM-339933?logo=nodedotjs&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

Analisador de força de senhas com interface de terminal. O PSA verifica características da senha, calcula uma pontuação de força e apresenta estimativas teóricas de resistência a ataques de força bruta.

O projeto possui duas implementações independentes: **Python** e **Node.js**.

## Funcionalidades

- Entrada de senha sem exibir os caracteres digitados no terminal.
- Pontuação de força de **0 a 100**.
- Classificação em cinco níveis: muito fraca, fraca, média, forte e muito forte.
- Verificação de comprimento mínimo de 8 caracteres.
- Verificação de letras maiúsculas, minúsculas, números e caracteres especiais.
- Penalização para sequências com o mesmo caractere repetido três ou mais vezes.
- Estimativa de entropia e tamanho do conjunto de caracteres.
- Estimativa de tempo de quebra em três cenários: tentativa online com limitação de taxa, hash offline lento e hash offline rápido.
- Exibição dos pontos que podem ser melhorados na senha.
- Opção de analisar outra senha sem reiniciar o programa.

## Tecnologias

| Implementação | Tecnologias e bibliotecas |
|---|---|
| Python | Python 3, Rich |
| Node.js | Node.js com ES Modules, boxen, cli-table3 e picocolors |

## Estrutura do projeto

```text
PSA/
├── node/
│   ├── main.js
│   ├── package.json
│   ├── services/
│   │   └── analyzer.js
│   ├── ui/
│   │   └── cli.js
│   └── utils/
│       └── config.js
└── python/
    ├── main.py
    ├── services/
    │   ├── __init__.py
    │   └── analyzer.py
    ├── ui/
    │   ├── __init__.py
    │   └── cli.py
    └── utils/
        └── config.py
```

## Como executar

### Python

É necessário ter Python 3 instalado.

1. Entre na pasta da implementação:
   ```bash
   cd python
   ```
2. Instale a dependência:
   ```bash
   pip install rich
   ```
3. Execute:
   ```bash
   python main.py
   ```

### Node.js

É necessário ter Node.js instalado.

1. Entre na pasta da implementação:
   ```bash
   cd node
   ```
2. Instale as dependências:
   ```bash
   npm install
   ```
3. Execute:
   ```bash
   node main.js
   ```

## Critérios de avaliação

A pontuação considera:

| Critério | Pontuação |
|---|---:|
| Comprimento mínimo de 8 caracteres | 25 pontos |
| Comprimento de pelo menos 12 caracteres | +15 pontos |
| Comprimento de pelo menos 16 caracteres | +10 pontos |
| Letra maiúscula | 12 pontos |
| Letra minúscula | 12 pontos |
| Número | 13 pontos |
| Caractere especial | 13 pontos |

A repetição do mesmo caractere três ou mais vezes consecutivas gera uma penalização de 15 pontos. A pontuação final é limitada ao intervalo de 0 a 100. Senhas com menos de 8 caracteres ficam limitadas a 39 pontos.

### Níveis

| Pontuação | Classificação |
|---|---|
| 0–29 | Muito fraca |
| 30–49 | Fraca |
| 50–69 | Média |
| 70–84 | Forte |
| 85–100 | Muito forte |

## Estimativa de força bruta

O PSA calcula uma estimativa matemática baseada no comprimento da senha e no tamanho do conjunto de caracteres identificado. O resultado inclui entropia em bits e tempos estimados para três taxas de tentativas:

| Cenário | Taxa considerada |
|---|---:|
| Online (throttled) | 100 tentativas/s |
| Offline (slow hash) | 10.000 tentativas/s |
| Offline (fast hash) | 10.000.000.000 tentativas/s |

**Atenção:** esses tempos são estimativas teóricas, não previsões ou garantias. O cálculo pressupõe combinações uniformemente distribuídas e não identifica senhas comuns, padrões previsíveis, palavras de dicionário ou senhas já expostas em vazamentos. O desempenho real depende do algoritmo de hash, hardware, configuração e estratégia do atacante.

## Privacidade e limitações

- A senha é recebida localmente pelo terminal e não é exibida durante a digitação.
- O código apresentado não implementa envio ou armazenamento de senhas.
- O PSA é uma ferramenta educativa de avaliação básica; não substitui políticas de autenticação, gerenciadores de senhas ou verificações especializadas de senhas comprometidas.
- A classificação representa os critérios implementados no projeto, não uma auditoria completa da segurança da senha.

## Licença

Este projeto está licenciado sob a [MIT License](LICENSE).

---

Desenvolvido por **Guilherme Breve**.
