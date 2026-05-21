# Proposta: Endpoint de Busca Avançada para Disciplinas (feature-subjects-search)

## Why

Para fornecer aos usuários uma maneira eficiente de encontrar disciplinas específicas, seja buscando por nome ou identificando rapidamente quais disciplinas têm tarefas que exigem atenção imediata (atrasadas). Isso melhora a capacidade de organização e priorização do aluno.

## What Changes

- **Criação de Endpoint de API:** Um novo endpoint, `GET /subjects/search`, será criado para permitir a busca e filtragem de disciplinas.
- **Lógica de Filtragem:** O endpoint suportará filtragem por `name` (busca textual) e `has_overdue_tasks` (booleano).
- **Integração com Python:** A lógica para determinar se uma disciplina tem tarefas atrasadas será implementada em um script Python, que será invocado pela API para garantir um processamento eficiente.

## Impact

O backend oferecerá uma capacidade de busca poderosa que o frontend poderá utilizar para implementar funcionalidades como uma barra de pesquisa ou filtros de "Ação Requerida". A integração com Python permite uma lógica de verificação mais complexa do que uma simples consulta ao banco de dados.