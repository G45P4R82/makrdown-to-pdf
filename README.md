# Markdown to PDF Converter

Um aplicativo web simples e eficiente para escrever Markdown e converter para PDF instantaneamente.

## 🚀 Funcionalidades

- **Editor Markdown**: Interface limpa para escrever seu conteúdo.
- **Live Preview**: Visualização em tempo real do Markdown renderizado.
- **Conversão PDF**: Geração de PDF com um clique, mantendo a formatação.
- **Design Responsivo**: Interface moderna construída com Bulma CSS.
- **Docker Ready**: Pronto para deploy com Docker e Gunicorn.

## 🏗️ Arquitetura

O projeto segue uma arquitetura MVC simplificada utilizando Flask:

- **Backend (Flask)**: Gerencia as rotas e a lógica de conversão.
    - `app.py`: Ponto de entrada da aplicação. Define as rotas `/` (view) e `/generate_pdf` (conversão).
    - **Conversão**: Utiliza `markdown` para converter MD para HTML e `xhtml2pdf` para converter HTML para PDF.
- **Frontend (HTML/JS/CSS)**:
    - **Templates**: Jinja2 é usado para renderizar o HTML (`base.html`, `index.html`).
    - **Estilização**: Bulma CSS via CDN para layout e componentes.
    - **Interatividade**: JavaScript puro com `marked.js` para o preview em tempo real.
- **Containerização**:
    - `Dockerfile`: Configurado com Python 3.12-slim e Gunicorn para produção.

## 🛠️ Instalação e Uso

### Localmente

1.  **Clone o repositório:**
    ```bash
    git clone <seu-repo>
    cd markdown-to-pdf
    ```

2.  **Crie um ambiente virtual e instale as dependências:**
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Linux/Mac
    source venv/bin/activate
    
    pip install -r requirements.txt
    ```

3.  **Execute a aplicação:**
    ```bash
    python app.py
    ```
    Acesse `http://localhost:5000`.

### Com Docker

1.  **Construa a imagem:**
    ```bash
    docker build -t markdown-pdf .
    ```

2.  **Execute o container:**
    ```bash
    docker run -p 8000:8000 markdown-pdf
    ```
    Acesse `http://localhost:8000`.

## 📦 Dependências Principais

- [Flask](https://flask.palletsprojects.com/) - Framework Web
- [Bulma](https://bulma.io/) - Framework CSS
- [xhtml2pdf](https://github.com/xhtml2pdf/xhtml2pdf) - Gerador de PDF
- [Marked.js](https://marked.js.org/) - Parser Markdown (Frontend)