# ⚖️ API de NLP Jurídico

API para **classificação automática de textos jurídicos** (denúncia, sentença, recurso, despacho), construída com FastAPI e scikit-learn.

---

## 🚀 Visão Geral

Este projeto implementa um pipeline completo de NLP:

* Pré-processamento de texto jurídico
* Vetorização com TF-IDF
* Treinamento de modelo de classificação
* Exposição via API REST

---

## 📁 Estrutura do Projeto

```bash
nlp-juridico-api/
│
├── data/
│   └── dataset.csv
│
├── src/
│   ├── preprocess.py
│   ├── train.py
│   ├── predict.py
│   │
│   └── api/
│       └── app.py
│
├── model.joblib
├── vectorizer.joblib
├── requirements.txt
└── README.md
```

---

## ⚙️ Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/nlp-juridico-api.git
cd nlp-juridico-api
```

---

### 2. Crie um ambiente virtual

```bash
python -m venv venv
```

Ative o ambiente:

* Linux/Mac:

```bash
source venv/bin/activate
```

* Windows:

```bash
venv\Scripts\activate
```

---

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

---

## 🧠 Treinamento do Modelo

```bash
python src/train.py
```

Isso irá gerar:

* `model.joblib`
* `vectorizer.joblib`

---

## 🌐 Executando a API

```bash
uvicorn src.api.app:app --reload
```

A API estará disponível em:

👉 [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## 📚 Documentação interativa

O FastAPI gera automaticamente:

* Swagger UI → [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* Redoc → [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## 🧪 Exemplo de uso

### Endpoint

```
POST /predict
```

### Request

```json
{
  "text": "Trata-se de sentença condenatória"
}
```

### Response

```json
{
  "classe": "sentenca"
}
```

---

## 🧹 Pré-processamento

O pipeline inclui:

* Lowercase
* Remoção de números
* Remoção de pontuação
* Normalização de espaços

---

## 🤖 Modelo

* Vetorização: TF-IDF
* Algoritmo: Regressão Logística
* Biblioteca: scikit-learn

---

## 📊 Classes suportadas

* denúncia
* sentença
* recurso
* despacho

---

## ⚠️ Limitações

* Dataset de exemplo (pequeno)
* Não trata textos muito longos
* Não utiliza modelos de linguagem avançados

---

## 🔥 Melhorias futuras

* Integração com Transformers
* Uso de BERT
* Deploy com Docker
* Autenticação na API
* Pipeline de ingestão de PDFs
* Monitoramento e logging

---

## 🧪 Testes (sugestão)

```bash
pytest
```

---

## 📄 Licença

Este projeto é de uso educacional.

---

## 👨‍💻 Autor

Desenvolvido para estudos em NLP aplicado ao contexto jurídico.