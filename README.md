# Modelo de Watts–Strogatz em Python

Este repositório apresenta uma implementação simples do **modelo de redes small-world de Watts–Strogatz** utilizando Python. O objetivo é demonstrar, de forma prática, a geração de grafos com propriedades típicas de redes complexas, além de calcular métricas estruturais e visualizar a rede gerada.

## 📌 Descrição

O modelo de Watts–Strogatz é utilizado para gerar redes que apresentam simultaneamente:

* **Alta clusterização**
* **Curta distância média entre nós**

Essas características aparecem em diversas redes reais, como redes sociais, redes neurais e infraestruturas de comunicação.

O script implementado neste repositório:

1. Gera um grafo aleatório baseado no modelo de Watts-Strogatz.
2. Calcula métricas estruturais da rede.
3. Exibe os resultados no terminal (CLI).
4. Mostra uma visualização gráfica da rede.

---

## 📂 Estrutura do repositório

```
mws/
│
├── watts_strogatz.py
└── README.md
```

---

## ⚙️ Requisitos

O código utiliza as seguintes bibliotecas Python:

* networkx
* matplotlib

Instale as dependências com:

```bash
pip install networkx matplotlib
```

---

## ▶️ Como executar

Execute o script Python:

```bash
python watts_strogatz.py
```

---

## 🔧 Parâmetros do modelo

No código são definidos três parâmetros principais:

```python
n = 30      # número de nós
k = 4       # cada nó conectado aos k vizinhos mais próximos
p = 0.2     # probabilidade de reconexão (rewiring)
```

### Significado dos parâmetros

| Parâmetro | Descrição                              |
| --------- | -------------------------------------- |
| n         | número total de vértices da rede       |
| k         | número de vizinhos iniciais de cada nó |
| p         | probabilidade de reconectar uma aresta |

Valores de **p** controlam a transição entre:

* rede regular (p ≈ 0)
* rede small-world
* rede aleatória (p ≈ 1)

---

## 📊 Métricas calculadas

O programa calcula automaticamente:

* Número de nós
* Número de arestas
* Grau médio
* Coeficiente médio de clusterização
* Comprimento médio do caminho
* Grau de cada nó

Exemplo de saída no terminal:

```
=== ANÁLISE DA REDE WATTS-STROGATZ ===
Número de nós: 30
Número de arestas: 60
Grau médio: 4.00
Coeficiente médio de clusterização: 0.3856
Comprimento médio do caminho: 3.0598

Distribuição de graus:
Nó 0: grau 3
Nó 1: grau 6
...
```

---

## 📈 Visualização

O script também gera uma visualização da rede utilizando o layout de forças do NetworkX (`spring_layout`).

Exemplo de gráfico gerado:

* nós representados em azul
* arestas representadas em cinza
* identificação de cada vértice

Essa visualização facilita a análise da topologia da rede.

---

## 🎓 Aplicações

O experimento pode ser utilizado em estudos relacionados a:

* Redes Complexas
* Teoria dos Grafos
* Ciência de Dados
* Redes de Comunicação
* Sistemas Distribuídos
* Modelagem de Redes Sociais

---

## 👨‍💻 Autor

Prof. Vitor Amadeu

---

## 📜 Licença

Este projeto é disponibilizado para fins educacionais e de pesquisa.
