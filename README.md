# 🤖 Automação de Cadastro de Produtos com Python

Este projeto é uma ferramenta funcional desenvolvida em Python para automatizar o processo repetitivo de cadastro de produtos em um sistema web. A aplicação lê uma base de dados externa e simula o comportamento humano (teclado e mouse) para inserir as informações linha por linha de forma rápida e padronizada.

O código foi estruturado com foco na clareza da lógica de programação e na sintaxe, demonstrando como transformar um processo manual em uma ferramenta automatizada eficiente.

---

## 🎯 Objetivo do Projeto

O objetivo principal é eliminar o trabalho manual de *data entry* (entrada de dados). O script acessa um sistema web, realiza o login e cadastra múltiplos produtos a partir de um arquivo CSV, lidando com a navegação entre os campos e preenchimento de dados de forma autônoma.

---

## 🚀 Funcionalidades

*   **Login Automatizado:** Abertura do navegador e preenchimento automático de credenciais de acesso.
*   **Leitura de Banco de Dados:** Integração com a biblioteca Pandas para importar e ler arquivos `.csv`.
*   **RPA (Robotic Process Automation):** Controle automático do mouse e teclado para navegação no formulário via teclas de atalho (Tab, Enter).
*   **Tratamento de Dados:** Lógica condicional para identificar e ignorar campos vazios (valores `NaN`) na base de dados durante o preenchimento.
*   **Mapeamento de Coordenadas:** Inclui um bloco de código auxiliar para identificar as posições (X, Y) do mouse na tela.

---

## 🛠️ Tecnologias e Bibliotecas Utilizadas

*   **Python:** Linguagem base do projeto.
*   **PyAutoGUI:** Biblioteca utilizada para controlar o mouse e o teclado, simulando as ações do usuário.
*   **Pandas:** Biblioteca utilizada para manipulação e análise de dados (leitura da base de produtos).
*   **Time:** Módulo nativo do Python usado para aplicar pausas (`sleep`) e garantir que o navegador tenha tempo de carregar as páginas.

---

## ⚙️ Como Executar o Projeto

### Pré-requisitos
Certifique-se de ter o Python instalado em sua máquina. É necessário instalar as bibliotecas externas utilizadas no código.

1. Abra o terminal e instale as dependências:
   ```bash
   pip install pyautogui pandas
