# Cybersecurity — Malware Research & Educational Lab

\<p align="left">   \<img src="[https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" alt="Python" />   \<img src="[https://img.shields.io/badge/Cryptography-Fernet-2E8B57?style=for-the-badge](https://img.shields.io/badge/Cryptography-Fernet-2E8B57?style=for-the-badge)" alt="Cryptography" />   \<img src="[https://img.shields.io/badge/Email-SMTP-4B5563?style=for-the-badge&logo=gmail&logoColor=white](https://img.shields.io/badge/Email-SMTP-4B5563?style=for-the-badge\&logo=gmail\&logoColor=white)" alt="SMTP" /> \</p>

\<p align="left">   \<img src="[https://img.shields.io/badge/Research-Ransomware-8B5CF6?style=flat-square](https://img.shields.io/badge/Research-Ransomware-8B5CF6?style=flat-square)" alt="Ransomware Research" />   \<img src="[https://img.shields.io/badge/Research-Keylogger-DC6B35?style=flat-square](https://img.shields.io/badge/Research-Keylogger-DC6B35?style=flat-square)" alt="Keylogger Research" />   \<img src="[https://img.shields.io/badge/Purpose-Educational-2563EB?style=flat-square](https://img.shields.io/badge/Purpose-Educational-2563EB?style=flat-square)" alt="Educational Purpose" />   \<img src="[https://img.shields.io/badge/Status-Academic_Project-64748B?style=flat-square](https://img.shields.io/badge/Status-Academic_Project-64748B?style=flat-square)" alt="Academic Project" /> \</p>

\<p align="left">   \<img src="[https://img.shields.io/badge/Focus-Cybersecurity-111827?style=flat-square](https://img.shields.io/badge/Focus-Cybersecurity-111827?style=flat-square)" alt="Cybersecurity" />   \<img src="[https://img.shields.io/badge/Environment-Controlled_Lab-0F766E?style=flat-square](https://img.shields.io/badge/Environment-Controlled_Lab-0F766E?style=flat-square)" alt="Controlled Lab" /> \</p>


## Overview

Este repositório reúne projetos experimentais desenvolvidos em Python, com finalidade exclusivamente educacional, voltados ao estudo de conceitos relacionados a ameaças digitais e Segurança da Informação.

O laboratório contempla duas categorias de ameaças:

- **Ransomware:** estudo dos conceitos de criptografia de arquivos, geração e armazenamento de chaves criptográficas.
- **Keylogger:** estudo dos conceitos de monitoramento de entradas do teclado e transmissão de registros por e-mail.

O objetivo é compreender os mecanismos técnicos envolvidos nessas ameaças, seus possíveis impactos e a importância de desenvolver estratégias de prevenção, identificação e proteção de informações.

## Research Objectives

- Estudar os fundamentos da criptografia simétrica.
- Compreender a utilização da biblioteca Cryptography.
- Analisar o funcionamento do algoritmo Fernet.
- Conhecer mecanismos de geração e armazenamento de chaves.
- Compreender o funcionamento conceitual de Keyloggers.
- Estudar os riscos associados ao monitoramento de entradas.
- Conhecer conceitos de comunicação por e-mail utilizando SMTP.
- Desenvolver conhecimentos relacionados à prevenção e detecção de ameaças digitais.

## Projects

### 1. Ransomware Research

Estudo experimental sobre mecanismos de criptografia de arquivos e conceitos associados a ameaças do tipo Ransomware.

**Principais conceitos abordados:**

- Criptografia simétrica.
- Geração e armazenamento de chaves criptográficas.
- Utilização da biblioteca Cryptography.
- Implementação do algoritmo Fernet.
- Integridade e autenticação de dados.
- Impactos relacionados à disponibilidade de informações.

### 2. Keylogger Research

Estudo experimental sobre mecanismos de monitoramento de entradas do teclado e comunicação por e-mail.

**Principais conceitos abordados:**

- Funcionamento conceitual de Keyloggers.
- Monitoramento de entradas em ambientes controlados.
- Riscos relacionados à captura de informações digitadas.
- Comunicação utilizando protocolos de e-mail.
- Conceitos de SMTP.
- Riscos de exposição e transmissão de informações sensíveis.
- Prevenção e identificação de monitoramento não autorizado.

## Technologies

| Tecnologia   | Finalidade                                           |
| ------------ | ---------------------------------------------------- |
| Python       | Linguagem de programação principal                   |
| Cryptography | Biblioteca para operações criptográficas             |
| Fernet       | Implementação de criptografia simétrica autenticada  |
| OS           | Manipulação e identificação de arquivos e diretórios |
| SMTP         | Estudo da comunicação por e-mail                     |
| Email        | Conceitos relacionados ao envio de mensagens         |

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
├── secret.key
│
└── [Keylogger]
    └── Arquivos do projeto
```

*Observação: a estrutura do Keylogger deverá ser atualizada conforme os arquivos correspondentes forem adicionados ao repositório.*

## Cryptographic Concepts

O projeto utiliza a biblioteca `cryptography`, especificamente o módulo Fernet, para abordar conceitos como:

- Geração de chaves criptográficas.
- Criptografia simétrica.
- Proteção e armazenamento de chaves.
- Integridade e autenticação dos dados.
- Recuperação de informações mediante utilização da chave correspondente.

## Security Notice

**Este repositório possui finalidade exclusivamente educacional, experimental e acadêmica.**

As implementações abordam conceitos relacionados a ameaças digitais que podem comprometer a integridade, a disponibilidade e a confidencialidade das informações.

Algumas operações demonstradas podem modificar arquivos ou envolver o tratamento de informações digitadas.

Por esse motivo:

- Não utilize os projetos em computadores de terceiros.
- Não utilize informações pessoais ou credenciais reais.
- Não realize monitoramento sem autorização expressa.
- Não utilize os componentes em ambientes de produção.
- Realize estudos exclusivamente em ambientes isolados e controlados.
- Utilize somente dados fictícios para fins demonstrativos.

O objetivo é compreender os riscos dessas tecnologias e contribuir para a formação em Segurança da Informação, não promover atividades maliciosas.

## Ethical Disclaimer

O autor não incentiva, apoia ou assume responsabilidade por utilizações indevidas do material disponibilizado neste repositório.

O desenvolvimento e o estudo dos componentes apresentados devem respeitar a privacidade, a legislação aplicável e os princípios éticos da Segurança da Informação.

Este material não deve ser interpretado como uma ferramenta destinada à utilização operacional contra terceiros.

## Author

Projeto desenvolvido como parte dos estudos na área de **Cybersecurity, Python e Segurança da Informação**.

---

\<p align="center">
&#x20; Cybersecurity Research | Malware Analysis | Python
\</p>
