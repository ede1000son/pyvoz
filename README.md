# PyVoz

[![Licença: MIT](https://img.shields.io/badge/Licen%C3%A7a-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg)

Um assistente de voz modular e extensível, desenvolvido em Python, pronto para ser personalizado.

## 📖 Sobre o Projeto

**PyVoz** é um assistente de voz construído com foco em um código limpo, modular e de fácil expansão. Utilizando princípios de programação orientada a objetos, o projeto separa as responsabilidades em diferentes serviços (voz, web, música), tornando simples a adição de novas funcionalidades.

Este projeto serve como um excelente ponto de partida para quem deseja criar seu próprio assistente virtual, oferecendo uma arquitetura robusta e pronta para produção.

### ✨ Funcionalidades

* **🎙️ Reconhecimento e Síntese de Voz:** Ouve comandos em português e responde com uma voz clara.
* **🌐 Pesquisas Online:** Realiza pesquisas na Wikipedia e no YouTube.
* **🎵 Player de Música:** Toca e para arquivos de música de um diretório local.
* **⏰ Informações Úteis:** Informa as horas e conta piadas.
* **🗺️ Busca Local:** Procura por farmácias próximas no Google Maps.
* **🔧 Configurável:** Gerencia configurações como idiomas e diretórios através de um único arquivo.
* **🛡️ Tratamento de Erros:** Implementa um sistema robusto de logs e tratamento de exceções.

### 🛠️ Tecnologias Utilizadas

* [Python 3.9+](https://www.python.org/)
* [SpeechRecognition](https://pypi.org/project/SpeechRecognition/): Para o reconhecimento de voz.
* [gTTS](https://pypi.org/project/gTTS/): Para a síntese de voz (Text-to-Speech).
* [Pygame](https://www.pygame.org/): Para a reprodução de áudio.
* [Pydantic](https://pydantic-docs.helpmanual.io/): Para o gerenciamento de configurações.
* [Wikipedia](https://pypi.org/project/wikipedia/): Para buscas na enciclopédia.

## 🚀 Começando

Siga estas instruções para obter uma cópia local do projeto e executá-la.

### Pré-requisitos

* Python 3.9 ou superior.
* Gerenciador de pacotes `pip`.
* Dependências de sistema para o `PyAudio` (usado pelo SpeechRecognition) e `pygame`.

    * **Em sistemas Debian/Ubuntu:**
        ```sh
        sudo apt-get update
        sudo apt-get install portaudio19-dev python3-pyaudio libsdl2-mixer-2.0-0
        ```
        
    * **Em sistemas macOS (usando Homebrew):**

        ```sh
        brew install portaudio sdl2 sdl2_mixer
        ```

    * **No Windows:** As dependências de áudio geralmente são instaladas junto com os pacotes Python.

### Instalação

1. **Clone o repositório:**

    ```sh
    git clone [https://github.com/seu-usuario/PyVoz.git](https://github.com/seu-usuario/PyVoz.git)
    cd PyVoz
    ```

2. **Crie e ative um ambiente virtual (recomendado):**

    ```sh
    python -m venv venv
    ```

    * No Windows: `venv\Scripts\activate`
    * No Linux/macOS: `source venv/bin/activate`

3. **Instale as dependências:**

    ```sh
    pip install -r requirements.txt
    ```

4. **Configure o diretório de músicas:**

    * Crie uma pasta chamada `music` na raiz do projeto.
    * Adicione seus arquivos de áudio (`.mp3`, `.wav`, etc.) dentro dela.

### Execução

Para iniciar o assistente, basta executar o `main.py`:

```sh
python main.py
```

### 💬 Uso

Após a mensagem de boas-vindas, você pode dizer comandos como:

- "Conte uma piada"
- "Que horas são?"
- "Pesquisar sobre o Brasil"
- "Procure no YouTube por rock clássico"
- "Tocar música"
- "Parar música"
- "Encontrar farmácia mais próxima"
- "Sair" ou "Desligar"

### 🏗️ Estrutura do Projeto

O projeto é organizado da seguinte forma para garantir a separação de responsabilidades:
```

PyVoz/
├── main.py            # Ponto de entrada da aplicação
├── assistant.py       # Classe principal que orquestra o assistente
├── services.py        # Módulos para serviços externos (voz, web, música)
├── config.py          # Gerenciamento de configurações com Pydantic
├── exceptions.py      # Definição de exceções personalizadas
└── requirements.txt   # Dependências do Projeto
```

### 🤝 Contribuição

Contribuições são o que tornam a comunidade de código aberto um lugar incrível para aprender, inspirar e criar. Qualquer contribuição que você fizer será muito bem-vinda.

1. Faça um Fork do projeto.
2. Crie sua Feature Branch (git checkout -b feature/3. FuncionalidadeIncrivel).
3. Faça o Commit de suas mudanças (git commit -m 'Adiciona FuncionalidadeIncrivel').
4. Faça o Push para a Branch (git push origin feature/FuncionalidadeIncrivel).
5. Abra um Pull Request.

### 📜 Licença

Distribuído sob a licença MIT.