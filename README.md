# Projeto de Análise de Vendas 📊

Este repositório contém um pequeno conjunto de ferramentas em Python para gerar
um dataset fictício de vendas, processar informações, calcular métricas básicas e
gerar gráficos descritivos.

O objetivo principal é demonstrar um fluxo completo de análise de dados em um
projeto estruturado, com boas práticas de organização, testes e automação.

---

## Estrutura de diretórios

```
main.py                # script de linha de comando
pyproject.toml         # metadados para empacotamento
requirements.txt       # dependências de execução
requirements-dev.txt   # dependências de desenvolvimento (testes, lint)
.gitignore
src/
    analise_vendas/   # pacote python com todas as funções
        __init__.py
        gerar_dados.py
        processamento.py
        analises.py
        visualizacoes.py
tests/                 # testes pytest
outputs/               # gráficos gerados (desprezados no git)
```

---

## Instalação

Recomenda-se sempre trabalhar em um ambiente virtual isolado:

```powershell
cd c:\Users\Cau\Desktop\projeto-analise-vendas
python -m venv venv       # criar (se ainda não existe)
.\venv\Scripts\activate # ativar
pip install --upgrade pip
pip install -r requirements.txt
pip install -r requirements-dev.txt
# instalar o pacote localmente em modo "editable"
pip install -e .
```

O `-e .` permite importar `analise_vendas` diretamente a partir do diretório
`src`.

---

## Uso

Executar o programa principal gera gráficos na pasta `outputs/`:

```powershell
python main.py --num 1000    # gera 1000 registros
```

O script também aceita `-n/--num` para alterar a quantidade de registros.

---

## Desenvolvimento e testes

Após instalar as dependências de desenvolvimento, execute:

```powershell
pytest
```

Para formatar e verificar o código:

```powershell
black src tests
flake8 src tests
mypy src tests
```

### Integração contínua

Um workflow do GitHub Actions (`.github/workflows/python-app.yml`) já está
configurado para rodar testes em cada push/PR.

---

## Contribuições

Sinta-se livre para abrir issues ou pull requests. Sugestões de melhorias são
bem-vindas!

---

## Licença

Este projeto está licenciado sob a licença MIT. Veja o arquivo `LICENSE` para
mais detalhes.
