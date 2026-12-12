# Limpar Processos

Script em Python para limpar, padronizar e organizar registros de processos a partir de arquivos brutos (`CSV` ou `JSON`), gerando uma saída limpa pronta para conferência, análise ou importação em planilhas.

## Objetivo

Automatizar tarefas manuais repetitivas de tratamento de dados, como:
- Remover espaços extras e padronizar maiúsculas e minúsculas nos textos.
- Ignorar registros vazios ou duplicados.
- Exportar arquivos limpos e organizados para uso imediato.

## Como Funciona

O script lê um arquivo bruto na pasta `data/`, aplica as regras de limpeza e padronização em cada registro e salva o resultado organizado na pasta `output/` em `CSV` e `JSON`.

## Como Executar

1. Acesse a pasta do projeto no terminal:
   ```bash
   cd limpar-processos 
