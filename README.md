# Ransomware — Educational Research

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![Cryptography](https://img.shields.io/badge/Cryptography-Fernet-2E8B57?style=flat-square)
![Purpose](https://img.shields.io/badge/Purpose-Educational-blue?style=flat-square)
![Status](https://img.shields.io/badge/Status-Academic%20Project-lightgrey?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

## Overview

Este repositório apresenta um projeto experimental desenvolvido em Python para fins exclusivamente educacionais, com foco no estudo dos conceitos de criptografia de arquivos e no funcionamento de ameaças classificadas como Ransomware.

O projeto explora conceitos relacionados à criptografia simétrica, geração e armazenamento de chaves criptográficas e recuperação de arquivos.

Seu desenvolvimento tem como finalidade contribuir para o aprendizado de conceitos fundamentais de Segurança da Informação, permitindo compreender mecanismos utilizados em determinadas ameaças cibernéticas.

## Objectives

- Estudar os fundamentos da criptografia simétrica.
- Compreender a utilização da biblioteca Cryptography.
- Analisar o funcionamento do algoritmo Fernet.
- Conhecer os mecanismos de geração e armazenamento de chaves.
- Compreender os impactos de ataques do tipo Ransomware.
- Desenvolver conhecimentos relacionados à prevenção e proteção de dados.

## Technologies

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem de programação principal |
| Cryptography | Biblioteca para operações criptográficas |
| Fernet | Implementação de criptografia simétrica autenticada |
| OS | Manipulação e identificação de arquivos e diretórios |

## Project Structure

```text
Malware/
│
├── .github/
│   └── modernize/
│       └── .runtime/
│           └── agent-hooks/
│
├── .vscode/
│   └── settings.json
│
├── test_file/
│   ├── dados_confidenciais.txt
│   └── senhas.txt
│
├── ransoware.py
├── descriptografar.py
└── secret.key
```

### Main Components

- **ransoware.py:** Arquivo principal que contém a implementação dos conceitos de geração de chaves, criptografia de arquivos e criação de uma mensagem demonstrativa de resgate.
- **descriptografar.py:** Arquivo destinado ao estudo da etapa de recuperação de dados. Atualmente, encontra-se sem implementação.
- **secret.key:** Arquivo relacionado ao armazenamento da chave criptográfica.
- **test_file/:** Diretório com arquivos de texto utilizados como referências para o ambiente de estudo.
- **.vscode/:** Configurações relacionadas ao ambiente de desenvolvimento.
- **.github/:** Arquivos auxiliares de configuração e ferramentas do ambiente de desenvolvimento.

## Cryptographic Concepts

O projeto utiliza a biblioteca `cryptography`, especificamente o módulo Fernet, para abordar conceitos como:

- Geração de chaves criptográficas.
- Criptografia simétrica.
- Proteção e armazenamento de chaves.
- Integridade e autenticação dos dados.
- Recuperação de informações mediante utilização da chave correspondente.

## Security Notice

**Este projeto é exclusivamente educacional e demonstrativo.**

Não foi desenvolvido para utilização maliciosa, comprometimento de sistemas, extorsão ou qualquer atividade não autorizada.

A implementação contém operações capazes de criptografar e sobrescrever arquivos, podendo ocasionar perda de acesso permanente aos dados.

Por esse motivo, o projeto deve ser considerado apenas como material de estudo.

Não utilize o código em sistemas de produção, computadores de terceiros ou ambientes que contenham informações importantes.

## Disclaimer

Este repositório não representa uma ferramenta de segurança ou um produto destinado à utilização operacional.

O autor não incentiva, apoia ou assume responsabilidade por utilizações indevidas do material disponibilizado.

Todo o conteúdo possui finalidade acadêmica, experimental e de conscientização sobre ameaças digitais.

## Author

Projeto desenvolvido como parte dos estudos na área de **Cybersecurity e Segurança da Informação**.

---

<p align="center">
  Educational Research | Information Security | Python
</p>
