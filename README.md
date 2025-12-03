# Crafter2

Um framework realmente básico para criação de jogos em pygame. Esse é um sucessor do meu projeto crafter criado para testar mapas isométricos em 2017
https://github.com/kaabsimas/crafter

## 📋 Sobre

Crafter2 é um framework minimalista desenvolvido para facilitar a criação de jogos usando pygame. O projeto fornece estruturas básicas, como árvores e máquinas de estado que podem ser utilizadas como base para o desenvolvimento de jogos.

## 🚀 Instalação

### Pré-requisitos

- Python >= 3.10
- Poetry (para gerenciamento de dependências)

### Instalação das Dependências

```bash
# Instalar dependências do projeto
poetry install

# Ou apenas as dependências de produção
poetry install --no-dev
```

## 📦 Estrutura do Projeto

```
crafter2/
├── crafter/              # Módulo principal
│   └── base/
│       └── Tree/         # Estruturas de árvore
│           ├── Node.py   # Classe Node
│           └── Tree.py   # Classe Tree
├── tests/                # Testes unitários
├── docs/                 # Documentação
└── pyproject.toml        # Configuração do projeto
```

## 💻 Uso Básico

### Exemplo com Node

```python
from crafter.base.Tree.Node import Node

# Criar nós
root = Node()
child1 = Node()
child2 = Node()

# Adicionar filhos
root.add_child("child1", child1)
root.add_child("child2", child2)

# Verificar propriedades
print(root.is_root())    # True
print(child1.is_root())  # False
print(child1.is_leaf())  # True
```

### Exemplo com Tree

```python
from crafter.base.Tree.Tree import Tree

tree = Tree()
# Configure a raiz da árvore conforme necessário
```

## 🧪 Testes

O projeto utiliza pytest para testes. Para executar os testes:

```bash
# Executar todos os testes
poetry run pytest

# Executar com cobertura
poetry run pytest --cov=crafter

# Ou usar o script de teste
python test.py
```

## 📚 Documentação

A documentação do projeto está disponível em `docs/` e pode ser visualizada usando MkDocs:

```bash
# Instalar dependências de documentação
poetry install --with doc

# Servir a documentação localmente
poetry run mkdocs serve
```

## 🛠️ Desenvolvimento

### Dependências de Desenvolvimento

- `pytest` - Framework de testes
- `pytest-cov` - Cobertura de código
- `mkdocs-material` - Documentação
- `mkdocstrings` - Geração de documentação

### Executando Testes

```bash
poetry run pytest
```

## 📝 Licença

Este projeto está em desenvolvimento ativo.

## 👤 Autor

**kaabsimas**
- Email: albert_usm@hotmail.com

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests.

---

**Versão:** 0.1.0

