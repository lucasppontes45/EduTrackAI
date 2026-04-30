import sys
import json

def calculate_progress(tasks):
    """
    Calcula o progresso das tarefas.

    Args:
        tasks (list): Uma lista de dicionários de tarefas. Cada tarefa deve ter uma chave 'status'.

    Returns:
        dict: Um dicionário contendo total_tasks, completed_tasks e progress_percentage.
    """
    total_tasks = len(tasks)
    if not total_tasks:
        return {
            "total_tasks": 0,
            "completed_tasks": 0,
            "progress_percentage": 0
        }

    # O status "Concluído" é usado para identificar uma tarefa finalizada.
    completed_tasks = sum(1 for task in tasks if task.get('status') == 'Concluído')
    
    progress_percentage = (completed_tasks / total_tasks) * 100

    return {
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "progress_percentage": round(progress_percentage, 2)
    }

if __name__ == "__main__":
    try:
        input_data = sys.stdin.read()
        tasks_data = json.loads(input_data)
        result = calculate_progress(tasks_data)
        print(json.dumps(result, indent=2))
    except (json.JSONDecodeError, TypeError):
        # Retorna 0 se a entrada for inválida ou vazia, conforme o spec.
        result = calculate_progress([])
        print(json.dumps(result, indent=2))