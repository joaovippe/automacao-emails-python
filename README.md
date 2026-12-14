# 📧 Automação de E-mails com Python

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Outlook](https://img.shields.io/badge/Outlook-0078D4?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Concluído-success?style=for-the-badge)

## 📌 Sobre o projeto

Projeto desenvolvido em Python com o objetivo de automatizar o envio de e-mails pelo Microsoft Outlook, simulando interações humanas com o mouse e o teclado.

A automação busca reduzir atividades manuais e repetitivas, demonstrando como a tecnologia pode contribuir para a eficiência dos processos operacionais.

## 🎯 Objetivos

- Automatizar tarefas repetitivas.
- Reduzir intervenções manuais.
- Desenvolver conhecimentos em automação de processos.
- Aplicar boas práticas de programação e versionamento.
- Proteger informações pessoais utilizando variáveis de ambiente.

## 🛠️ Tecnologias utilizadas

- Python
- PyAutoGUI
- Python-dotenv
- Time
- OS
- Microsoft Outlook
- Git e GitHub
- Visual Studio Code

## ⚙️ Funcionamento da automação

1. Abertura automática do Outlook.
2. Criação de um novo e-mail.
3. Carregamento do destinatário pelo arquivo .env.
4. Preenchimento do destinatário.
5. Preenchimento do assunto.
6. Preenchimento do corpo da mensagem.
7. Envio automático do e-mail.

## 📂 Estrutura do projeto

```text
automacao-email/
├── .env
├── .gitignore
├── .venv/
├── enviar_email.py
├── requirements.txt
└── README.md
```

Os arquivos .env e .venv são locais e não são disponibilizados no repositório.

## 🚀 Como executar

### 1. Criar o ambiente virtual

```bash
python -m venv .venv
```

### 2. Ativar o ambiente virtual no Windows

```cmd
.venv\Scripts\activate.bat
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar o arquivo .env

Crie um arquivo chamado .env na raiz do projeto:

```env
EMAIL_DESTINATARIO=exemplo@email.com
```

### 5. Executar a automação

```bash
python enviar_email.py
```

Antes da execução, ajuste as coordenadas do mouse conforme a resolução da sua tela e confirme o destinatário. O script pode realizar um envio real.

## ⚠️ Requisitos e limitações

- Sistema operacional Windows.
- Outlook clássico instalado e autenticado.
- Computador ligado e com a sessão desbloqueada.
- Coordenadas ajustadas conforme a interface.
- Não utilizar o mouse ou teclado durante a execução.
- Respeitar as políticas de segurança da organização.

## 🔒 Segurança

O endereço do destinatário é armazenado em uma variável de ambiente, evitando sua exposição direta no código-fonte.

O arquivo .gitignore impede que o arquivo .env seja incluído no versionamento.

## 📈 Melhorias futuras

- Envio de arquivos em anexo.
- Envio para múltiplos destinatários.
- Integração com planilhas Excel.
- Agendamento automático de envios.
- Reconhecimento de elementos da interface.
- Tratamento de erros e registro de execuções.
- Envio automático de relatórios operacionais.

## 👨‍💻 Autor

<table>
  <tr>
    <td align="center" valign="middle" width="140">
      <img src="assets/perfil.png" width="110" alt="Foto do autor" style="position: relative; top: 5px;">
    </td>
    <td valign="middle">
 <strong style="position: relative; top: -px;">
  <big>João Vitor Pereira</big>
</strong>
<br>
Estudante de Sistemas de Informação, com interesse em análise de dados, automação de processos e inteligência de dados.
      <div style="height: 6px;"></div>
     <a href="https://www.linkedin.com/in/joaoviper/"><img src="https://img.shields.io/static/v1?label=&message=LinkedIn&color=0077B5&style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
      &nbsp;
      <a href="https://www.instagram.com/joao.vippe/">
        <img src="https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white">
      </a>
    </td>
  </tr>
</table>
