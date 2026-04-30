# progress-calculation Specification

## Purpose

Este documento define os requisitos para o script `calculate_progress.py`, responsável por calcular a porcentagem de progresso com base em uma lista de tarefas acadêmicas.

## Requirements

### Requirement: Calcular a porcentagem de progresso
O sistema MUST fornecer um script que calcula a porcentagem de tarefas concluídas.

#### Scenario: Calcular progresso para uma lista de tarefas
- **GIVEN** uma lista de tarefas onde cada tarefa possui um campo `status`
- **WHEN** o script `scripts/calculate_progress.py` for executado com esses dados
- **THEN** o script MUST calcular o número total de tarefas, o número de tarefas com status "Concluído" e a porcentagem de progresso
- **AND** o script MUST retornar um objeto JSON contendo `total_tasks`, `completed_tasks` e `progress_percentage`.

#### Scenario: Lidar com lista de tarefas vazia
- **GIVEN** uma lista de tarefas vazia
- **WHEN** o script `scripts/calculate_progress.py` for executado
- **THEN** o script MUST retornar um objeto JSON com `total_tasks`, `completed_tasks` e `progress_percentage` todos definidos como 0 para evitar erros de divisão por zero.